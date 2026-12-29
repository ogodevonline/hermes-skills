# Источники вакансий и готовые job-search навыки

HeadHunter (hh.ru, hh.uz) исключён владельцем.

## Удалёнка для русскоговорящих
- career.habr.com, getmatch.ru, geekjob.ru, remocate.app, djinni.co, relocate.me
- Telegram-каналы вакансий: читать без логина через `https://t.me/s/<канал>`; живость канала проверять по дате последнего поста.
- Для каждой вакансии: берут ли нерезидентов РФ / кандидата из УЗ, формат оформления (ИП/контракт/Deel), как получать оплату в Узбекистан (навык uzbekistan-finance).

## Узбекистан / Нукус
- olx.uz (Работа, фильтр Нукус), ish.uz, IT Park Uzbekistan (филиал Нукус, резиденты), LinkedIn, узбекские Telegram-каналы IT-вакансий.
- Запасные варианты в Нукусе: преподавание программирования (IT-школы, IT Park), техподдержка, автоматизация.
- Правовой вопрос найма гражданина РФ в УЗ-компанию только по lex.uz / migration.uz (навык uzbekistan-migration).

## Поиск
- `~/.cargo/bin/web-tools search "..." --source google --no-region` даёт рабочую выдачу по GitHub/англоязычным запросам; при мусоре встроенный web_search.
- Звёзды/свежесть/лицензию репо проверять через `curl -sL https://api.github.com/repos/<owner>/<repo>` (stargazers_count, pushed_at, license.spdx_id), а не по сниппетам и агрегаторам скиллов.

## Готовые job-search навыки (Agent Skill Standard)
- career-ops-hq/career-ops (MIT): скан вакансий, оценка 1-5 против CV, адаптация резюме/сопроводительного, подготовка к интервью, трекинг; сам не откликается. Работает в разных агентных CLI. Ориентирован на западный рынок.
- ai-job-search-dev/ai-job-search (MIT): аналогичный фреймворк на Claude Code.
- Мелкие: proficientlyjobs/proficiently-claude-skills, paramchoudhary/resumeskills (резюме/ATS).
- Перед установкой: clone --depth 1 в scratch, прочитать SKILL.md и скрипты, grep сетевых вызовов (curl/fetch/telemetry/«shared map») и инъекций; ставить в `~/.hermes/skills/` только после вердикта и ОК.
