---
name: guided-pc-repair
description: Use when guiding Vasily through device or appliance fixes.
version: 1.0.0
author: hermes
license: MIT
metadata:
  hermes:
    tags: [windows, bios, ventoy, troubleshooting, step-by-step]
    related_skills: [systematic-debugging]
---

## When to Use
User fixes a laptop/PC, a phone/tablet setting or app problem (e.g. an app blocked on a kid's tablet), or a household device (gas boiler, radiators, plumbing) by hand and sends photos; I direct each action.

# Guided repair (user does the hands, I read photos)

Class: remote, step-by-step troubleshooting of a physical machine or appliance (Windows install, boot errors, BIOS, USB media; combi boiler, radiators) where the user sends photos and does what I say.

## Always-on rules (user preferences)
- ONE step per message. Format: 1–2 lines of what the last photo shows → `**Шаг N:**` one action (commands in one code block) → what to photograph/report back. Never dump the whole plan — the user explicitly hates «простыня».
- This holds from the FIRST message of a hands-on thread, including «дай инструкцию / как устроено» answers: send the manual/HTML via MEDIA with ≤ 5 lines of pointers, then switch to single steps. Long cause tables + code lists + procedures in chat end with «иди более мелкими шагами»; the depth belongs in the file, not the chat.
- Phones/tablets and app errors are the same class: the first reply after his photo is ONE step, not a ranked list of «Вариант 1/2/3» with sub-steps. A multi-option menu there got «инструкции тупые, не поочерёдные» after two options failed. Give the cheapest decisive step (e.g. open the same service in the browser to split app/account vs network), then wait for the photo.
- Only name buttons/icons visible on his LAST photo or certain to exist on that screen. An error screen often hides the app's own menu (no avatar on a full-screen block), so route through the system Settings or another app instead of «tap the avatar». Unknown device model → ask for a photo of Settings → О планшете/телефоне before menu paths, since kid-tablet launchers and vendor skins rename sections.
- Kid tablet under a Google child account (Family Link): «YouTube is not available in this region» in the app + Chrome «Ask your parent» = supervised account, not the network. On the tablet, Settings → Accounts answers «Эта настройка не поддерживается в вашем аккаунте», so removal goes through the PARENT's phone (Family Link → ребёнок → Устройства → сброс и удаление данных). A child under 13 cannot be converted to adult. Don't offer the parent's own account on the kid device (rejected: the child must not see Lima's content); offer a separate new account just for the tablet + YouTube «Безопасный режим». When he creates that account on the tablet, warn BEFORE the birthday screen: enter the adult owner's date (his own), never the child's, because a child's date makes Google create another supervised account and the block returns; if he asks for the child's data (name spelling, birthday), take it from `~/hermes-vault/Areas/Contacts/people/` but still say not to use it in that form.
- On a supervised tablet even «Add account» shows «You'll need a parent's help», so an adult account can't be created there; the path that works is: create the adult account on HIS phone (accounts.google.com/signup, his birthday) → sign it in on the tablet via parent approval or after a Family Link reset. Once YouTube works, Aylin's feed should be educational for age 3 in Uzbek + Russian + English (e.g. Aqlvoy, Bek va Lola / Синий трактор, Малышарики / Super Simple Songs, Numberblocks) + Restricted Mode; he rejected «просто мультики». Shorts are shaped by the same signals (subscriptions, watch seconds, «Не интересует» / «Не рекомендовать канал»), so tell him to scroll them WITH her for the first days; the hard brake is Settings → Time management → Shorts feed limit (can be 0), but say plainly that on an adult account the limit prompt is dismissable — a non-dismissable limit exists only for supervised accounts.
- Settings shown in a language other than his chat (English UI on a kid tablet) → don't describe a menu path; tell him to tap the Settings search field and type the English keyword (`accounts`), since section names and order differ per vendor skin.
- Each step asks for exactly one observable (a number, «пламя горит?», «вода горячая?») — two-question steps get half-answered.
- Keep a running list of what was ALREADY tried (from his recap or earlier turns) and never re-issue an action from it. Before each step ask: is this new information or a new action? Repeating a tried step = «водишь по кругу», he gets angry. If I made that mistake, admit it in one line and give a genuinely new step.
- Every step must either change something new or gather a decisive fact (prefer a diagnostic that splits hypotheses: e.g. `list disk` tells «disk visible → bypass setup» vs «not visible → controller/BIOS»).
- Read the photo carefully (versions, labels, sizes, footer hints like `WIMBOOT Mode`, build numbers) and correct my own earlier wrong claims explicitly when the photo contradicts them.
- Mark guesses as guesses.
- Do not announce a root cause («это накипь, зови мастера») from a symptom that two hypotheses both explain — first run the one cheap step that splits them; a premature verdict sent him toward a costly fix the next test disproved.
- When an interim workaround works (setting, usage rule), give it as the result for tonight in 3 lines, but if he says «так не пойдёт» treat it as a request for the real fix ladder (cheapest physical fix first), not as a complaint to argue with.
- Read his typed commands in the photo before the errors (e.g. `efi size=16` typed instead of 300 → «volume too small»); point at the exact typo.

## Appliances (boiler, plumbing, heating)
- Identify the exact model FIRST: ask for a photo of the nameplate (табличка) before giving any panel/button/error-code instructions. Brands ship several series with different panels and codes (E.C.A. Premix = buttons, Gelios = knobs); series-generic instructions turned out wrong and had to be retracted.
- Then find the official manual for that model IN RUSSIAN, download the PDF into scratch, verify it is a real PDF (`file`, read_file first lines), and send it via MEDIA with the 3–5 sections worth reading.
- When the user asks how a device works «нарисуй / нормально / схему», do NOT answer with ASCII art — he rejects it, and he asks for «реальный рисунок». Build ONE self-contained HTML (sent via MEDIA). What he accepts (earlier versions with bare numbered dots, an unlabeled generic SVG and a separate text decision tree were each rejected as «непонятно»):
  1. First tab = schematic + faults merged: every part drawn AND named in plain words with its job («Пластинчатый — греет воду ДЛЯ КРАНА, здесь копится накипь», «Датчик протока — „кран открыли?“»); pipes at the bottom numbered in the SAME left→right order as on his photo. Under it two button groups «Что видишь» (symptoms) and «Код на экране» (F-codes); a tap highlights the culprit parts on the schematic (red glow, others dimmed) and shows Что это / Почему / Что сделать самому (numbered) / Когда мастер.
  2. Tab «Трубы на фото»: HIS photo with each pipe traced as a thick semi-transparent colour line + animated flow dashes (hot red, tap cyan, gas yellow, cold blue, return orange), mode buttons that light up only the pipes active in that mode, tap → card below.
  3. Tab «Нормы»: pressure table, knobs, codes, never-touch list.
  Save every finished schematic OUTSIDE scratch (scratch is pruned after 24 h): `~/hermes-vault/Areas/Home/<device>-schema.html` (+ png); the E.C.A. Gelios 24 HM boiler HTML currently lives at `~/.hermes/files/kotel_gelios.html` (move/copy into the vault path when touching it).
  «Расскажи как всё работает» / any explain-request about an already-documented device: FIRST find and resend the existing doc-based HTML (search the vault and `~/.hermes/files` with `search_files(target='files', pattern='*schema*'|'*<device>*')`, then `session_search` by device words), extended if needed. Do NOT redraw from scratch: a fresh PIL overlay + generic flow chart was rejected as «слабая схема, в прошлый раз ближе к реальности» — he expects the manual-based interactive picture. Only for a device with no prior schematic start with the numbered PIL overlay on his photo, then build the HTML.
  Pruned from scratch? Recover the exact file from the checkpoint git store: `git --git-dir=~/.hermes/checkpoints/store log --all --format=%H -- '*<file>.html'` → `git --git-dir=... show <sha>:<path-from-show --name-only>` > new path; verify with `sha256sum` against the ledger entry in `checkpoints/store/ledgers/*.json`.
  When he asks to add a process («как доливается вода»), add it as another button that shows its own animated path on the schematic, not a chat essay. Base part roles on the manual; mark positions as approximate and the SVG as simplified. Text labels on SVG need a white `paint-order:stroke` halo so they stay readable over pipes.
- When he asks «что это за X» about an internal part, answer physically first: what it looks like, size, where it sits, what it does in one analogy (чайник/батарея), how it fails, how it is fixed — ≤ 8 lines.
  - Hotspot/overlay workflow: pick the clearest wide photo → draw numbered circles on a copy with PIL (script file in scratch, run with the hermes-agent venv python) → check placement with vision_analyze and fix coordinates → embed the photo as base64 (resize ~960 px, JPEG q≈70) so the file works offline on the phone → `new Function(script)` syntax check with node before sending.
  - A part hidden in the photo (e.g. pipe behind a regulator) gets its label from the manual's connection diagram — say so in the reply.
- Give exact physical directions for small actions: which part turns, which must NOT be touched (e.g. on a radiator bleed valve the white plastic part is only a swivel outlet nozzle; the valve is the small metal slotted screw in its centre; outer nut and chrome blank plug stay untouched), direction (против часовой = открыть), and a hard limit (≤ пол-оборота). If nothing happens after the limit → tell him to stop and screw back, then ask for a close-up photo. Unbounded «крути» → he turned 4 turns into a nothing-happens dead end.
- Before any draining/bleeding step, ask for the decisive number (давление, бар) and say explicitly when the step is not needed at that value.
- Safety line in every gas-appliance thread: never touch gas valve/burner/board; запах газа → окна, ничего не включать, выйти, звонить 104 (Узбекистан).
- When the household is in conflict over the repair (partner wants him to fix it himself, no master), offer the split «user-level checks myself, gas internals = master» as one sentence he can say, then go back to steps; if a fight erupts mid-repair, pause the repair and follow lima-care. If he reports violent words said in the fight, ask ONE direct safety question («вы оба в безопасности?» + 103/102) before any advice; resume the repair only when he asks for it.
- Price questions («сколько стоит мастер/чистка/установка в <город>»): search local listings (OLX, ustabor, profimaster) and service price lists; if the city has no published prices, say so plainly, give the capital's ranges with sources, local contacts (phones with spaces — Telegram masks bare numbers), and a one-line script for the call (model + symptom + «цена с прокладками?»). If he wants the assistant to find and poll masters itself, switch to telegram-account-bridge `references/local-service-outreach.md` (city Telegram groups, outreach from his account, reply monitoring).
- Domain notes for combi boilers and radiators (incl. UZ price ranges): `references/home-heating.md`.

## Procedure
1. Rebuild the tried-list from history AND the device's backstory from ALL past sessions (`session_search` with no session_id: model, past outages like gas cut off for months, earlier repairs). FTS ANDs all terms — run 2–3 short object-word queries (e.g. «газ отключили», «котел бойлер газ включили»), not one phrase copied from his current wording; a search scoped to the current session_id misses facts he told in another chat. Never tell him «ты мне не говорил» before that cross-session search — he remembers telling me in another chat and gets furious; the backstory also changes the triage (long idle → sediment in inlet filter / flow sensor first).
2. Pick the cheapest decisive diagnostic not yet done.
3. One step → wait for photo → interpret → next.
4. Before interpreting a result, check the photo's command history/versions to confirm the step was actually done (e.g. same cmd window + DISM 26100 = he did NOT reboot into the other ISO). If not, say so in one line and re-issue only that step.
5. «media driver missing» while diskpart sees the SSD → test the image: `dism /get-imageinfo` on install.wim; Error 13 «data is invalid» = install.wim unreadable, not drivers. A copy to SSD made FROM the same stick proves nothing. Error 13 on TWO different ISOs → suspect the USB stick itself; decisive test on Linux: `sha256sum` the ISO twice (different sums = flaky stick).
   - Ventoy ISO drive letter changes per boot (E: → F:); find it first: `for %d in (C D E F G H I) do @if exist %d:\sources\install.* dir %d:\sources\install.*`
6. When the evidence says a GUI tool's error is false (e.g. installer says driver missing but diskpart sees the disk), stop fighting the GUI and bypass it.

## References
- `references/windows-install.md` — Windows 11 install via Ventoy: 0xc000014c, «media driver missing», VMD, manual DISM install.
- `references/home-heating.md` — combi gas boiler (ГВС hot→cold, pressure, fill valve) and radiator bleeding.
