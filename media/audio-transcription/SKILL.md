---
name: audio-transcription
version: "1.0.0"
author: Hermes Agent
description: "Транскрибация аудио/видео/рилов: Kilo, fallback whisper."
platforms: [linux]
metadata:
  hermes:
    tags: [transcription, audio, kilocode, media]
    category: media
    related_skills: [video-translate, web-search-scraper]
---

# Audio Transcription Skill

Транскрибирует аудио и видео (голосовые, рилы, записи звонков, лекции) в текст через аудио-модели шлюза KiloCode — без локального Whisper и без отдельных API-ключей (используется ключ kilocode из config.yaml). Не занимается переводом — только verbatim-текст; перевод при необходимости делает сам агент поверх транскрипта.

## When to Use

- Пользователь прислал аудио/видео/голосовое и спрашивает «о чём там говорят», «переведи», «сделай транскрипт».
- Нужен текст из рила/сторис/лекции/звонка, файл уже скачан локально.

## Prerequisites

- `ffmpeg` в PATH (конвертация в wav 16k mono).
- `python3` + модуль `yaml` (есть в системном python3).
- Ключ Kilo в `~/.hermes/config.yaml` → `model.api_key` + `model.base_url` (уже настроено).
- Скрипт: `~/.hermes/scripts/transcribe_audio.py`.

## How to Run

```bash
python3 ~/.hermes/scripts/transcribe_audio.py <file> [--model MODEL] [--lang LANG] [--out out.txt]
```

Модели (проверены 2026-09):

- `mistralai/voxtral-small-24b-2507` — по умолчанию, чистая транскрибация.
- `openai/gpt-audio` — запасная, добавляет ремарки вроде «(crying)».

## Quick Reference

- `--lang ru` — подсказка языка (улучшает точность). Без него модель определяет сама.
- `--chunk-min 9` — длинные файлы режутся на куски ≤9 мин (~17MB wav), по умолчанию так и есть.
- `--out file.txt` — сохранить транскрипт в файл (иначе печатает в stdout).
- Если файл — видео (.mp4/.mov/.webm), ffmpeg сам вытащит дорожку; указывать путь как есть.

## Procedure

1. Если файл пришёл из Telegram/интернета и ещё не скачан — скачать (`terminal`, для соцсетей yt-dlp) в понятное место вроде `~/downloads/`.
2. Запустить `python3 ~/.hermes/scripts/transcribe_audio.py <путь>`.
3. Если язык известен заранее — добавить `--lang ru`/`--lang en`.
4. Дождаться вывода (на длинных файлах прогресс «chunk i/n» в stderr).
5. Ответить пользователю: краткий пересказ «о чём говорят» на русском (если просили пересказ) или приложить транскрипт файлом, если просили текст целиком.

## Pitfalls

- ⚠️ НЕ использовать `openai/gpt-audio-mini` — отказывается транскрибировать (отвечает как «терапевт»/отнекивается).
- ⚠️ НЕ слать mp3 напрямую — модели на шлюзе Kilo не слышат mp3-часть. Только wav 16k mono (скрипт делает сам).
- ⚠️ Voxtral игнорирует `audio_url` с data-URI — только OpenAI-формат `input_audio`.
- Локальный faster-whisper в ~/.hermes/venvs/whisper существует, но медленнее и хуже слышит речь поверх музыки — Kilo-модели точнее.
- Модель может добавить в скобках эмоции («(crying)») — при verbatim-задаче просили «только текст», но лёгкие ремарки допустимы, не считать ошибкой.
- На аудио с музыкой/шумом ВАЖНО НЕ обрезать «тихие» куски самому — модель слышит речь поверх музыки лучше VAD-фильтров.

- ⚠️ Если скрипт падает `HTTP Error 404` (модели сняты со шлюза Kilo) — не чинить на ходу, сразу fallback на локальный whisper. Не глушить stderr (`2>/dev/null`): при ошибке шлюза скрипт может вернуть exit 0 с пустым stdout, и трейсбек виден только в stderr — пустой вывод считать сбоем, а не «рил без речи». Fallback:
  `ffmpeg -i in.mp4 -ar 16000 -ac 1 in.wav` → `~/.hermes/venvs/whisper/bin/python -c "from faster_whisper import WhisperModel; m=WhisperModel('small',device='cpu',compute_type='int8'); s,_=m.transcribe('in.wav',language='ru'); print(' '.join(x.text for x in s))"` (рил ~1 мин ≈ 1–2 мин на CPU).
- Один рил целиком одной командой terminal: `yt-dlp -q --no-warnings -o 'r.%(ext)s' --print-json <url>` (из JSON взять `title` = автор и `description` = подпись) → ffmpeg wav + кадры → whisper `small`. Если пользователь пишет во время прогона, команда уходит в фон — дождаться через `process_manage(action=wait, session_id=…)`, не перезапускать.
- Рилы Instagram: `~/.local/bin/yt-dlp --no-update -o reel.mp4 <url>` качает без логина; кадры для контекста — `ffmpeg -vf "fps=1/4,scale=360:-1,tile=4x2" -frames:v 1 frames.jpg`. Если yt-dlp отвечает «empty media response» (пост за логин-стеной) — хотя бы подпись автора: `curl -s https://r.jina.ai/<reel url>` (в Title — ник автора и полный текст подписи); пользователю честно сказать, что видео не смотрел, разбор только по подписи.
- **Пост-карусель Instagram (`/p/<id>/`, картинки)** — yt-dlp падает «No video formats found» на каждом слайде. Подпись и ПЕРВЫЙ слайд даёт страница `https://www.instagram.com/p/<id>/embed/captioned/` (curl с `-A "Mozilla/5.0"`; подпись — блок `class="Caption"`; картинки — URL `cdninstagram`/`fbcdn` после замены `\/`→`/` и `\u0026`→`&`, крупнейший файл ≈1080 px — это слайд 1) → прочитать через vision. Остальные слайды без логина недоступны: честно сказать, что видел только подпись и первый слайд, концовку не додумывать; альтернатива — попросить скриншоты.
- **Пачка рилов (3+) — сначала подписи, потом звук фоном.** Подписи через `r.jina.ai` для всех ссылок — секунды и обычно хватает для ответа «о чём они»; скачивание + whisper запускать одним скриптом-файлом через `terminal(background=true, notify=true)` с моделью `base` (`beam_size=1`), записью в out.txt по мере готовности. `small` на CPU по 5 рилам в foreground упирается в таймаут terminal (~7 мин) и теряет весь вывод; `&` внутри foreground-команды terminal отклоняет — параллельность делать ThreadPoolExecutor в скрипте.
- **Песня (а не речь)** — whisper коверкает пение до бессмыслицы; текст брать живым поиском «<исполнитель> <название> текст» и сверять с 2–3 сайтами текстов, транскрипт — только чтобы узнать название. Название и автора берёт `--print "%(title)s | %(uploader)s | %(duration)s"`.
- **Отдать видео с YouTube файлом в чат:** `yt-dlp --no-playlist -f "bv*[height<=720][ext=mp4]+ba[ext=m4a]/b[height<=720][ext=mp4]/b" --merge-output-format mp4 -o song.%(ext)s --no-simulate <url>` (ссылки с `&list=RD…` без `--no-playlist` качают весь микс) → `MEDIA:/path/song.mp4`; 720p держит файл в лимите Telegram.
- Рил без речи (ИИ-сценка с субтитрами/музыкой) — транскрипт может прийти пустым: смотреть кадры-сетку, текст сцены часто в субтитрах.
- Whisper на чистой музыке галлюцинирует титры («Редактор субтитров …», «Корректор …», «ИНТРИГУЮЩАЯ МУЗЫКА») — это не речь: считать рил безречевым, смысл брать из `description` (хэштеги, строка песни) и кадров-сетки через vision.

## Verification

- Скрипт вернул exit 0 и непустой текст.
- Контрольная фраза из проверенного рила (@iamjaycarvalho, 2026-09): на входе должен получиться текст про «I keep trying, but I keep failing… Shut up! … Get your ass up and do it again». Если на этом файле пусто/мусор — что-то сломалось.
