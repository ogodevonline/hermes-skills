---
name: flight-ticket-briefing
description: Use when билет в почте, рейс, багаж, встреча, ВНЖ.
---

# Flight ticket briefing

Class: someone (Василий or a relative/близкий) flies; find the ticket, extract the facts, verify the schedule, answer "когда вылет / печатать ли / во сколько быть", and produce a ready-to-forward message + the ticket file.

## Procedure

1. **Find the ticket in mail** (skill `google-workspace`, account svaaugust):
   - Search `in:anywhere` from the start — agency/airline mail often sits in SPAM.
   - Query by passenger name (Latin + Cyrillic + nickname), by city/IATA (`Nukus OR Нукус OR NCU`) and by sender (`from:onetwotrip`, aviasales, airline).
   - Agency reminder mails ("ваш скорый перелёт") point to the order; then open the order mail itself.
   - Also search the agencies he actually uses: `from:tutu.ru OR from:onetwotrip.com` plus flight no./PNR/order no. once known. Newsletters from the same senders flood results, so read subjects for «Маршрутные квитанции», «заказ №», «бронированию XXXXXX».
   - Rule out past trips: an airline mail series («Важная информация о рейсе по бронированию …» followed by «Оставьте отзыв») is a flight that already happened. The upcoming one is the newest order mail with a future date.
2. **Download attachments** with `google-workspace/scripts/gmail_attachments.py` and read the PDFs via read_file. Primary source = airline's itinerary receipt (fare name, seat selection, baggage, PNR, ticket no.), not the agency HTML.
3. **Verify the schedule before giving times.** Ticket times are fixed at purchase; airlines move flights by season/weekday.
   - FlightAware page parsed via curl — see `references/schedule-verification.md`.
   - Compare same-weekday past flights with the ticket time; if they differ, also search mail for a schedule-change notice («изменение расписания», from airline/agency) and tell the user to confirm in airline «Управление бронированием» (surname + ticket no.).
   - A fresh agency/airline reminder mail sent 1–2 days before departure («ваша поездка послезавтра», time «по местному времени») is generated from the live booking — treat it as confirmation of the time; FlightAware history from a different weekday does not override it.
   - Do NOT tell the passenger "быть в аэропорту в X" until the time is verified — do this check BEFORE drafting the forwardable message, not after.
4. **Check-in / printing rules** — from the airline's official page, per departure airport (Pobeda: `references/pobeda-checkin.md`). Decide from fare: no seat selected → no online check-in → desk check-in, boarding pass printed at the desk, nothing to print at home.
5. **Arrival-at-airport time** = desk opening time per airline rules (not the agency's generic "за 3 часа на международные") minus ~30 min buffer for entrance screening.
6. **Report the found ticket immediately**, before any slow step (browser, booking site, schedule check): agency + airline, flight, date/time, passengers + ticket nos., PNR, fare, baggage included or not. The user waits impatiently during long tool chains, so give the facts first and do the deeper step after.
7. **Add-ons (багаж, место) / «в личном кабинете нет заказа»** — see § Managing the booking below.
8. **Deliver**: ready-to-forward message + `MEDIA:` ticket PDF. Writing to the passenger directly (Telegram/email) only after the user's OK on the text.
   - Agencies (Туту) attach one itinerary receipt PER PASSENGER with hash filenames (`receipt_<hash>.pdf`) — read each to map passenger → file before sending; when one traveller needs "her ticket", send only her PDF and say she has her own e-ticket no. and can fly alone on the shared PNR.

## Managing the booking (багаж, доплаты, «не вижу заказ»)

- Always name WHERE the ticket was bought: agency (Туту, OneTwoTrip…) vs the airline site. The user usually doesn't remember, and that decides where the order is visible.
- Agency-bought tickets typically don't show in the airline's account login (it lists orders made on the airline site). Send the user to the airline's «Управление бронированием», which needs no login: PNR (or ticket no.) + surname in Latin exactly as on the ticket. The fallback is the agency account (Заказы → order no.) under the email the order went to.
- Don't quote a baggage price from memory: it's dynamic per flight/date. Either read it in manage-booking or say it wasn't checked.
- Give the steps as a numbered list with the exact PNR / surname / ticket no. already filled in, ready to copy.

## Arrival day: «прилетел?» / встреча пассажира

1. Status from FlightAware (`references/schedule-verification.md` § Live status): landed time + gate ETA, in MSK for Moscow arrivals.
2. Then the practical timeline from wheels-on: international arrival (from Uzbekistan etc.) = bus from remote stand (Pobeda often) → passport control (the long part) → baggage → customs green channel → meeting hall. Typical exit 30–60 min after landing. «Прибыл» on the board means only landed.
3. Vnukovo: arrivals hall is terminal A, floor 1, international zone has its own exit; confirm terminal on the live board (vnukovo.ru) — sources disagree (some old ones mention terminal B for Central Asia).
4. Passenger's phone/roaming often doesn't work: advise standing at the international arrivals exit, pre-sending a «жду у выхода» message for when she catches Wi-Fi; offer to send it only after the user OKs the text.
5. Heavy luggage → suggest taxi over metro transfers. Kievsky↔Vnukovo is no longer Aeroexpress: ЦППК suburban trains, ~33 min, roughly hourly ~07:00–23:00 to the airport (last back ~23:15), arrive under terminal A; after that only metro («Аэропорт Внуково», entrances till 01:00), night bus н11, taxi. Check the exact train in Яндекс Расписания before quoting.

## Departure night: «рейс перенесли / во сколько посадка, не хочу опоздать»

1. `TZ=Europe/Moscow date` + Gmail `in:anywhere newer_than:1d` from the airline/agency: the retime mail carries the new departure and arrival times — quote them with the mail's timestamp.
2. Compute desk close and boarding close from the airline rules (Pobeda: `references/pobeda-checkin.md` § Delayed) — both from the new time and from the ticket time; recommend the earlier.
3. Ask the one thing that changes the advice: bag already dropped? passport control passed? Not passed → go now, eat after (night queues on international flights).
4. Offer nothing more — set a one-shot Telegram reminder «к гейту» ~5 min before the conservative gate time (cron no_agent, MSK) and say it's set. He may be drinking/eating: keep the reply to times + one action.
5. Same-day plans built around the flight (outings, taxi to the airport) — any move of departure time → update the Telegram reminders and Calendar events in place.

## Someone else's itinerary screenshot → памятка пассажиру

Screenshot from a booking app (often Chinese: Trip/Ctrip, 航班 = flight, 值机柜台 = check-in desk, 预订号 = PNR, 航班延误/计XX到达 = delayed, expected arrival XX, T2/T3 = terminal).

1. Read every field per leg: flight no., date, local dep/arr times, airports + terminals, desks, PNR, delay/change notices. Note same-day round trips explicitly.
2. Time question («местное или нет?»): first line «всё время на билете местное». Check the offset by arithmetic (dep + duration = arr ⇒ same zone), then give the conversion to the user's city (Нукус UTC+5) per leg, labelled.
3. Entry formalities of the arrival country from the official source (Malaysia: MDAC online within 3 days before arrival, imigresen-online.imi.gov.my/mdac/main). If the passenger says «заполню на месте», answer: officially before arrival; in practice possible on the phone in the arrival hall/kiosks but slow and risks queues — recommend doing it now.
4. **Before any visa or route advice, ask two things: citizenship and purpose of the trip** (visit the city vs fly back the same day: visa run / reset of visa-free days). A same-day return on two separate PNRs is usually a visa run: the passenger does not go to the city, so train/city tips are noise and the real question is airside transfer. Rules and per-country facts: `references/transit-and-entry.md`.
   - Going to the city: airport → city transport from the operator site (KL: KLIA Ekspres klia2 → KL Sentral 33 min) and the return deadline: airline desk close (AirAsia international = 1 h, boarding close 20 min) → latest arrival at airport → latest departure from the city.
   - Staying airside: decide by baggage (hand luggage only → International Transfer, never the Arrival hall; checked bag on separate PNRs → immigration + entry card + re-check-in) and get the 2nd-leg boarding pass by online check-in now.
5. Visa claims only after the citizenship is known and checked against the official bilateral source; never write a generic «проверь, что виза многократная»: a visa-free passenger reads it as a scare and it was wrong. State the visa-free limit (days per entry and per 180 days) instead.
6. Send to the passenger as **ONE message, numbered chronological steps** (1️⃣ сейчас: карта прибытия → 2️⃣ вылет → 3️⃣ прилёт + дорога → 4️⃣ когда выезжать обратно → 5️⃣ обратный вылет → 6️⃣ прилёт), bold for times/flight/terminal, emoji per line, Telethon `parse_mode="md"`, `link_preview=False`. Several fragmented messages were rejected as confusing; a memo is not casual chat.

7. **Passenger who is not travel-savvy («ей нужно всё разжёвывать»):** no airport jargon («транзитная зона», International Transfer, airside) and no branching by baggage. Steps in plain words: «выходишь из самолёта → сама никуда не иди → покажи сообщение ниже работнику аэропорта/авиакомпании → делай, как скажут», plus «быть у выхода к HH:MM» and «если сайт анкеты не открывается, ничего страшного». Then a SEPARATE second message, an English card for staff («Hello! I am in transit. My next flight: <airline> <no.> to <city>, today at <time>. Booking number: <PNR>. Please show me where to go.») so she can show it from the phone without scrolling. Staff route her correctly whether she must stay airside or clear immigration, so she never has to understand the airport layout. Send the memo only after the user's OK on the text, even when departure is close: say the deadline and ask, don't send silently.
8. **Entry-form error screenshots** (MDAC alert «Please enter Date of Arrival»): translate the alert, say which field is empty, give the values for every likely field (arrival/departure date, mode AIR, flight no., last port, address «Transit Only <next flight>, <terminal>»), and compare the screenshot clock (passenger's local time) with boarding close: if boarding is near, «бросай анкету, иди на посадку» first.
9. **«Сайт анкеты не открывается»:** check it from the server (`curl -s -o /dev/null -w '%{http_code} %{time_total}s' -A Mozilla/5.0 <url>`): a 200 means the site is up and the block is regional or just slow (the MDAC register page takes ~10 s), so advise waiting 20 s / mobile data / VPN. Offer to fill the form on the passenger's behalf (MDAC FAQ allows a third party) and list the passport fields needed; never fill it with guessed data.

Already-sent memo turned out wrong (wrong scenario, wrong visa line): edit the same message by id (`edit_message`, replacing only the wrong line after asserting it is present) or delete + resend one corrected memo; never add a correction as a second message.

**Boarding-pass photo questions:** on AirAsia (and most) passes `B.TIME` = boarding START, not departure; gate closes 20 min before departure. Answer with the three times (посадка → выход закрывается → вылет) and the gate, and compare with the clock the user quotes. Copy PNR/flight codes letter by letter from the document image (zoom with `vision_analyze` region): a transposed PNR in a staff card is useless; the boarding pass is the authoritative spelling.

## Travel history / days abroad

For «сколько ещё можно отсутствовать», «даты выездов за год» (ВНЖ 6-month rule, annual notification): reconstruct legs from mail and compute against the law — `references/travel-history-from-mail.md`. Give the number with its assumption («если с января по июнь не выезжала») and a safe margin, never a bare figure.

## Output rules (user preferences)

- **All times in the departure city's local time**, labelled («по нукусскому»). Arrival in arrival-city local time. Never lead with a MSK conversion — a parenthetical "= 07:45 МСК" gets read as the departure time. Mention MSK only if asked.
- Give the passenger a timeline: приехать → регистрация откр. → закр. → посадка закр. → вылет.
- "Печатать?" — yes/no first, separately for itinerary receipt vs boarding pass, then the source link.
- Forwardable message: short, emoji bullets, flight no., date, local times, documents, baggage limits, PNR — a plain block the user copies whole.
- Low-cost basic fares: always state the cabin-bag size limit and that checked baggage is not included.
