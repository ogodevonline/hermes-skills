---
name: personal-portrait-writing
description: Use when roast, toast, greeting, bio or «about me».
version: 1.0.0
author: hermes
license: MIT
metadata:
  hermes:
    tags: [writing, personal, roast, memory]
    related_skills: [humanizer, lima-care]
---

# Personal portrait writing (roast / toast / bio / «describe me»)

Texts ABOUT the user built from memory: roasts, toasts, «what do you know about me», bios, character sketches. The failure mode is a confident portrait of a person the agent mostly invented.

## When to Use

Any request to write about the user himself: «прожарь меня», «что ты обо мне знаешь», тост, био, портрет, характеристика.

## Why this is hard

Memory and skills hold only the slice of life the user brings to Hermes: tasks, study projects, reminders, expenses, crises. They are written by past sessions and can be WRONG (a misheard remark saved as fact). A roast amplifies every error into a punchline, and the user reads it as «this is who you think I am».

## Procedure

1. **Ask before writing.** Unless the user already gave material, ask one question: «Дай 3–5 реальных фактов, над чем над тобой стебутся близкие/друзья». Offer to write from memory only as a fallback, labelled «по тому немногому, что я вижу».
2. **Classify each memory fact before using it:**
   - stated by the user as identity (profession, history) → usable, but past profession/background facts are the most error-prone — prefer ones confirmed in this conversation;
   - a short past stint (a job for a month or two) → NOT an identity; never call him «бывший X» from it — the main profession is what defines him (this user: ex gymnastics coach → programmer);
   - an event that happened once or twice → NOT a habit; never turn «прислал пару схем» into «вечно смотрит рилсы про схемы»;
   - project status → check the exact word: учебный проект ≠ бизнес ≠ стартап; «не запустил» ≠ «ноль клиентов, провал».
3. **Know the audience.** If the text will be forwarded to someone else (wife, friends), drop Hermes inside jokes (agents, `df -h`, cron, skills) — they don't land for outsiders. Write about the person, not about his tooling.
4. **Don't roast the whole life from the Hermes slice.** No sweeping verdicts («ты не живёшь, ты ведёшь проект», «ракета стоит на старте годами») — the agent cannot see the rest of his life and such lines read as false and hurtful.
5. Exclude fresh pain: current family conflict, health/surgery, money anxiety.
6. **A roast must still sting.** Safe facts are not a licence to write compliments — after cutting the wrong material, keep the jabs sharp: exaggerate confirmed quirks (rigid schedule, impatience, over-engineering, arguing with the AI in this very chat) rather than praising them. A list of virtues reads as «это не ростинг».
7. **Short.** 4–6 punchy paragraphs, one joke each, no lists of facts; the user wants a «base worth highlighting», not a dossier.
8. Output: plain text, ready to copy (no markdown headers/bold, no meta-notes inside), comments to the user only after a `---` separator. When the user says «только текст», send the text and nothing else — no intro line, no trailing note.

## Greetings to other people (birthday, holiday) in his voice

The user rejects «высокий стиль» templates («заключение по осмотру», lists of wishes) as «скукота». The accepted shape:

1. Collect the hook first: profession or shared history (стоматолог → зубы). Check vault/contacts for the person; if nothing, write на «ты» and say so.
2. **3 lines max:** casual opener («с днюхой!») + ONE personal joke from his side of the relationship («единственный, перед кем я сижу с открытым ртом и молчу») + ONE wish that is itself a vivid profession image («денег как зубов у акулы: много, в несколько рядов и постоянно новые»). Generic wishes («здоровья, денег, пациентов») read as boring even after a good joke.
3. Offer 3-5 short variants at once, then iterate on the exact line he points at (he says «2-е предложение плохо» → give 4-5 options for that line only, plus the assembled full text).
4. A mutual-friend touch (wife who also goes to this person) lands better than self-irony alone.
5. Final: assembled text in a quote block, no long dash; sending from his account only after OK and only with a known @username/number (none in vault → ask).

## When the user says «бред / откуда ты это взял»

- Name the exact source (which memory/profile line) and admit if the agent inflated it. No defending the joke.
- Fix the wrong memory line in place the same turn (`memory` patch: replace, don't append).
- Asked where a memory rule/fact came from and unsure — `session_search` the topic before answering; report what the history shows and say «не могу подтвердить», never invent an origin story.
- After 2 rejections stop iterating on the roast: offer the honest alternative (a one-line reply in his own voice, e.g. «ИИ знает меня только по списку дел и напридумывал херни») or ask for real facts.
- «А что ты реально можешь сказать правильного?» — answer ONLY with traits observed in this very conversation (how he reacted, what he asked, what he said he wants), 3–4 items, then state plainly what you cannot see. This is the version he accepts; anything from stored notes about his life as a whole reads as more бред.
