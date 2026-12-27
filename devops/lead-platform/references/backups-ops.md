# Бэкапы lead-platform: проверка, сбой, алерты

Канон в репо: `docs/ops/backups.md` (что делает `scripts/backup.sh`, ротация, rclone+crypt). Здесь только порядок действий агента.

## Где что
- Cron пользователя hermes: `30 3 * * * scripts/backup.sh >> ~/backups/lead-platform/backup.log`, ежемесячный `restore.sh --latest`, `ops_check.sh` каждые 10 мин.
- Настройки: `~/.config/lead-platform/ops.env` (chmod 600): `BACKUP_REMOTE=rclone:lpbackup-crypt:`, `BACKUP_MEDIA_SRC=lpbackup:lp-media-1`, `BACKUP_MEDIA_DST=lp-media-crypt:`, `ALERT_BOT_TOKEN`, `ALERT_CHAT_ID`.
- rclone remotes: `lpbackup` (s3, Timeweb `s3.twcstorage.ru`, бакеты `lp-backups-1`, `lp-media-1`), `lpbackup-crypt` → `lp-backups-1/lead-platform`, `lp-media-crypt` → `lp-backups-1/media`.

## «Оплатил хранилище / проверь бэкапы»
1. `grep -nE 'ALERT|OK:' ~/backups/lead-platform/backup.log | tail` — с какой даты падает и на каком шаге; последняя удачная копия вне сервера = последняя строка «✅ … копия вне сервера».
2. Доступ: `rclone lsf lpbackup:`, `rclone lsf lpbackup-crypt:daily | tail -3`, сухой прогон проблемного шага (`rclone sync <SRC> <DST>/current --dry-run`).
3. Доступ есть → запустить бэкап вручную тем же способом, что cron (`bash scripts/backup.sh >> backup.log 2>&1`), проверить `exit=0`, строку `OK: бэкап <дата> готов` и новую папку в `rclone lsf lpbackup-crypt:daily`. Только после этого говорить «работает».
4. Отчёт: период сбоя, дата последней внешней копии, что прошло сейчас (базы/uploads/медиа, размер), когда следующий автозапуск. Причину сбоя (неоплата и т. п.) называть гипотезой, если не проверена.

## Алерт о сбое не дошёл
Основной путь алерта идёт через контейнер app (`scripts/send_ops_alert.py`); когда app лежит, нужен запасной curl с `ALERT_BOT_TOKEN`/`ALERT_CHAT_ID`. Пустые значения = строка в логе «алерт НЕ отправлен: нет пути».
Заполнение (после ОК владельца): токен рабочего бота и `super_admin_telegram_id` взять изнутри app скриптом (`sync_platform_tokens()` + `worker_token(None)` + `settings.super_admin_telegram_id`, запуск `docker compose exec -T app python - < script.py`), бэкап ops.env, удалить старые строки `ALERT_*`, дописать новые, chmod 600, проверочный `sendMessage` через Bot API и проверить `"ok":true`. Токен в вывод не печатать (только `<id бота>:***`).
