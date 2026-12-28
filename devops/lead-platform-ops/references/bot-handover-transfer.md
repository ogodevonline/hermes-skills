# Передача бизнеса (боты + тенант) новому владельцу

Случай Lima Braids, 27.09.2026. Покрывает: где лежит правда о владельце, ручной
переезд через psql, BotFather-трансфер, и штатную реализацию #305/#306.

## Где что лежит
- Control-БД `booking` (контейнер `lead-platform-db-1`, юзер `booking`):
  `tenant_endpoints` — реестр slug → dsn, worker/client_bot_username,
  is_ephemeral/is_demo. Источник истины «чей бот поллится».
- База бизнеса `lp_demo_<slug>` (single-tenant): `tenants`
  (`worker/client_bot_token`, `settings` JSONB: `owner_chat_id`, `owner_name`,
  `bot_texts.greeting`, `lang`, `hours`), `users` (OWNER),
  `chat_bot_bindings` (chat_id → tenant_id).
- Фактический поллинг: `dk.sh docker logs lead-platform-bots-1 | grep -E 'Run polling|поднят бот'`
  → «registry_<slug>_worker/_client».
- ⚠️ `psql -c "\dt"` / `"\d table"` через `dk.sh docker exec` НЕ проходят —
  мета-команда ломается в синтаксис SQL. Схлопывай в
  `information_schema.columns` / `pg_database` через `-c`/`-tAc`.
- `owner_chat_id` хранится ЧИСЛОМ: проверить
  `jsonb_typeof(settings->'owner_chat_id')`; `jsonb_set(...,'{owner_chat_id}','<id>')`
  — без кавычек вокруг значения.

## Ручная смена владельца (быстрый путь, пока нет UI)
```sql
-- база lp_demo_<slug>:
UPDATE users SET telegram_id=<NEW_ID> WHERE id=1;                        -- OWNER-юзер
UPDATE tenants SET settings=jsonb_set(settings,'{owner_chat_id}','<NEW_ID>') WHERE id=1;
DELETE FROM chat_bot_bindings WHERE chat_id=<OLD_TEST_CHAT>;             -- отвязать чат Василия
```
Рабочий способ исполнения на vdska (inline `-c` ломает JSON-кавычки вроде `'["admin"]'`, а `< file` через dk.sh в контейнер не доходит):
```bash
D=~/.hermes/scripts/dk.sh
$D docker exec lead-platform-db-1 pg_dump -U booking -d lp_demo_<slug> > ~/backups/lp_demo_<slug>-pre-owner.sql
$D docker cp owner.sql lead-platform-db-1:/tmp/owner.sql
$D docker exec lead-platform-db-1 psql -U booking -d lp_demo_<slug> -v ON_ERROR_STOP=1 -f /tmp/owner.sql
```
В `owner.sql`: BEGIN; UPDATE users SET telegram_id=<NEW_ID>, worker_bot_started=false WHERE id=1 AND telegram_id=<OLD_ID>; INSERT старого владельца (Василия) как ADMIN (`roles='["admin"]'`, `role='ADMIN'`, NOT NULL-булевы + `created_at/updated_at=now()`); COMMIT; SELECT users для read-back. Если `owner_chat_id` в settings ещё пуст, не ставить: первый plain /start нового владельца в рабочем боте сам пишет его (`handlers/owner_chat.py::_record_owner`).

Хвосты старого id искать в: `users`, `leads`, `login_tokens`, `demo_visitors`,
`blocked_persons`, `chat_bot_bindings` (одним SELECT count по каждой).

## Подготовить кабинет к первому входу клиента («зашёл, а там уже всё готово»)
Владелец хочет, чтобы приглашённый врач/мастер видел заполненную систему, а не пустые поля. Всё в базе `lp_demo_<slug>`, одним SQL-файлом тем же способом (pg_dump-бэкап → `docker cp` → `psql -f`, read-back SELECT в конце):
- **Цены** (`positions.price`, целые сумы в валюте `currency`): условные по нижней границе рынка его города из проверяемого источника (агрегатор цен, прайс клиники на Яндекс Картах), в `description` пометка «цена от / ориентировочная»; источники назвать владельцу.
- **Инструкция ИИ следом за ценами:** `settings->agent_instructions->ai_admin` может запрещать называть цифры (пока цен не было) — править `jsonb_set(settings,'{agent_instructions,ai_admin}', to_jsonb(replace(...)))`, иначе помощник дальше молчит о ценах.
- **Фото:** `positions.photo_url`, `specialists.photo_url` + `bio`, `tenants.site->photos` принимают внешний URL. Рабочие бесплатные источники: Pexels `https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?auto=compress&cs=tinysrgb&w=800` (id из страницы pexels.com/photo/...-<id>/), StockSnap `cdn.stocksnap.io/img-thumbs/960w/<ID>.jpg` (curl только с `-A Mozilla/5.0`). Каждое скачать и проверить vision (контакт-лист). Фото специалиста — чужое лицо не выдавать за врача: брать снимок, где лицо скрыто (маска), до его собственного фото.
- Адрес/телефон не выдумывать; график, поставленный наугад, назвать в сопроводительном сообщении.
- Тестовые записи с выдуманными пациентами — только по ОК владельца. Имя пациента само говорит, что он ненастоящий: `Тестовый пациент N (можно удалить)`, и в сопроводительном сообщении строка «в расписании N тестовых, отмени или потренируйся». Рецепт: `users` CLIENT с ОТРИЦАТЕЛЬНЫМ `telegram_id` (-900001…; колонка NOT NULL, а код не шлёт уведомления/напоминания на `telegram_id <= 0`), `sms_notify=false`, без телефона; `appointments` (client_user_id, position_id, specialist_id, start_at, end_at = start + `positions.duration_minutes`, status `CONFIRMED`, source `admin`, tenant_id) на ближайшие рабочие дни в его графике, время литералом с поясом тенанта (`timestamptz '2026-12-28 10:00+05'`); read-back `start_at AT TIME ZONE '<tz>'`.
- Незнакомых клиентов в `users` (role CLIENT) показать владельцу до отправки ссылок.
- Мини-апп записи открывается только в Telegram (`/book/<slug>` в браузере = карточка «Записаться в Telegram»): результат глазами пациента просить проверить владельца с телефона.

## BotFather-трансфер самих ботов
1. Получатель ОБЯЗАНА сначала нажать /start обоим ботам — BotFather требует
   предыдущее взаимодействие; после /start чат сам привяжется (owner_chat_id).
2. @BotFather: `/mybots` → бот → **Transfer Ownership** → Choose recipient →
   @username → «Yes, I'm sure» → 2FA-пароль. Для обоих ботов.
3. **Токен при трансфере НЕ меняется** (подтверждено докой+кейсом) — поллинг
   продолжает работать, БД/деплой трогать не нужно.
4. Предупредить нового владельца: НЕ жать Revoke Token — это убивает Bot API.
   Если ревокнул — новый токен → `UPDATE tenants SET worker_bot_token/client_bot_token=...`
   в базе бизнеса + реестр, rescan подхватит ≤30с.
5. Неотвратимо назад: ответный трансфер — только от нового владельца.

## Штатная реализация (27.09, issues #305/#306 → GitHub, main)
- **#306 transfer-owner**: `POST /api/admin/team/{member_id}/transfer-owner`
  → `src/application/admin/owner_transfer.py` (отдельный модуль: team_service.py
  уже 161 строк — правило ≤150, не плодить). Прежний OWNER → ADMIN (staff-роли
  сохраняются, assign_roles через ROLE_RANK-зеркало), новый → OWNER+staff,
  settings `owner_chat_id/owner_name` переезжают, sync_specialist_card на обе
  стороны. `require_roles("owner")` ПУСКАЕТ super_admin — контракт deps.py.
  Отказы ValueError→400: себе / неактивному / клиенту вне команды / нет owner-строки.
  UI: кнопка «Передать владение» в TeamMemberEditDialog (пропсы canTransfer/onTransfer)
  + ConfirmDialog; строки каталога team.ts (`transferOwner/transferConfirmTitle/transferConfirmText`, RU+UZ).
- **#305 «Общие» редактируемы**: приветствие клиента =
  `tenants.settings.bot_texts.greeting` (`home_screen.custom_greeting` бьёт
  каталог); backend PUT /api/admin/settings принимал его ВСЕГДА — не хватало
  поля в GeneralTab. Имя бизнеса: `TenantSettingsIn.name` (min_length=1) +
  "name" в COLUMN_FIELDS → колонка `tenants.name`.
- Тесты на vdska (хостовый `test-pg`, booking_test): `cd ~/projects/lead-platform &&
  PYTHONPATH=. .venv/bin/python -m pytest tests/api/test_team_transfer_owner.py
  tests/api/test_settings_name_greeting.py -q` — 8 passed.
