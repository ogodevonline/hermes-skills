# Combi gas boiler + radiators (domain notes)

## How a monothermic combi (e.g. E.C.A. Gelios HM) works
- Two separate waters that never mix: closed heating loop (котёл → батареи → насос → котёл, pressure on display) and pass-through tap water (водопровод → датчик протока → пластинчатый теплообменник → кран).
- Tap opened → flow sensor triggers → diverter sends hot loop water through the plate HE instead of radiators (ГВС priority; radiators pause).
- Gelios display: in ГВС mode shows outlet hot-water temperature; mode knob has a «bar» position that shows loop pressure. Reset = mode knob to OFF-Reset 5 s.

## «Вода сначала горячая, потом холодная» — triage order
1. Flow below sensor minimum (Gelios 24 HM ≈ 3 л/мин): mixing cold or half-open tap kills the burner. Test: only hot, fully open; 5-л банка < 1:40. Clean aerator/shower head/inlet mesh.
2. Scale in plate HE (most common): burner cuts out by overheating, sometimes F16. Plate HE is removable/washable (citric acid, new gaskets) — not the case for bithermic HEs.
3. Low loop pressure (F7 < 0.8 бар).
4. Gas / voltage (F4 no flame, F8 < 165 В → stabilizer).
Ask him to photograph the display at the moment the water turns cold — the code decides.

### Step sequence that worked (one observable per step)
1. Boiler on (mode knob ❄/☀), only hot tap open. A few seconds' ignition delay is normal — don't jump to the gas cock if the flame appears late.
2. ГВС knob to ~12 o'clock (≈ 50 °C); after 1 min ask: display number + is tap water hot.
3. Fully open tap and display stays ~25–30 °C with flame on → flow exceeds what the boiler can heat (Gelios 24 ≈ 10 л/мин at Δt 33 °C, winter inlet is cold) → half-close the tap and watch.
4. Half-open: display climbs to ~45 °C, then flame goes out WITHOUT a code while the tap icon stays lit, then re-ignites. Do NOT conclude «scale» yet — at low flow the burner's minimum power overshoots the setpoint and cycles (normal behaviour, fix = setpoint, not repair).
5. Split the two: only hot, ГВС knob down to ~40 °C. Water steady warm for 3–4 min → it was overshoot/flow, not scale; interim household rule = «только горячая, температура ручкой на котле, холодную не подмешивать». Still cycling cold without mixing → scaled plate HE → flush (citric acid + new gaskets) or master.
6. The household will not accept «don't mix cold» as a permanent fix — next real fixes in order: clean the cold-inlet flask filter (cheap, 30 min) → flush plate HE → master lowers min burner power (gas valve, never DIY).

### «Горелка не срабатывает» on hot-tap demand — split by sound first
Ask ONE observable: open only hot fully and listen.
- Silence (no fan, no click, no code) → the boiler never sees demand: flow sensor (stuck/dirty turbine, connector off after reassembly) or flow below minimum (flask filter, aerator). Masters go straight to the flow sensor here.
- Fan + ignition clicks, no flame / F4 → ignition side (electrode, flame sensor, gas) — master only.
- Ignites, then cuts out and water cools → overshoot/scale (section above).

### While the master has the boiler open / after he finishes
- Rust + white crust on the bottom plate under the hydraulics = long-term drip from above (unions, plate-HE block). Ask him, in one message the partner can relay: clean the plate, find the drip source and fit new gaskets on every union, rinse the flask filter, check whether water reached the gas valve/board, price for all of it.
- Acceptance test before he leaves: only hot, full → hot in 10–20 s; repeat open/close 3–4×; then low flow with cold mixed (his real shower habit); no drips under the boiler; radiators heat. Ask what part was replaced (see the old one), total price, warranty.

### Gelios error codes (manual §6.2)
F1 перегрев (radiator valves open? reset) · F2 датчик ГВС (master) · F4 нет пламени (gas cock, reset) · F5 дымоход/вентилятор (master) · F7 < 0.8 бар (top up) · F8 < 165 В (stabilizer) · F15 давление высокое (close fill valve, bleed) · F16 забит пластинчатый ТО (flush). Knob ranges: ГВС 35–64 °C, отопление 30–80 °C.

### Reading the display photo
- Icons left of the digits: tap = ГВС demand, flame = burner on, radiator = heating. Tap icon without flame during demand = burner cut out.
- Knob at «bar» shows loop pressure instead of temperature (e.g. 2.1 hot = fine); remind him to return it to ❄ afterwards.

## Reading the underside photo (Gelios, left → right)
Heating flow out (rust streaks = old leak, check dry) · ГВС out · gas (often an external round ProGas regulator DN20 + flex hose to a yellow-marked cock — never touch) · cold inlet, frequently with a transparent flask filter (PPR with blue stripe below it = cold; white butterfly valve under the flask shuts water to the boiler) · heating return. The fill valve is the blue knob visible inside the underside opening. A wall voltage stabilizer shows in/out volts — out ≈ 220 means power is not the cause.

## Cleaning the cold-inlet flask filter (one step per message)
Boiler that stood without gas/use for weeks-months → check this first (sediment, rust).
1. Mode knob → OFF. 2. White butterfly valve under the flask → across the pipe (water to boiler shut). 3. Open the hot tap until it stops dripping (depressurizes the flask), close it. 4. Basin + rag under the flask; unscrew the clear bowl by hand, против часовой seen from below, no wrench/force. 5. Rinse mesh/bowl, check O-ring seated, screw back hand-tight, open butterfly, look for drips, boiler back to ❄, retest only-hot flow.

## Pressure and the fill valve (кран подпитки)
- Quick identification test: open the blue knob a little and watch «bar» — rising = fill valve; fluctuating up/down = loop is following mains pressure (still the fill valve, close it).
- Norm cold 1.3–1.5 бар (Gelios manual); +0.3–0.5 when hot is normal; safety valve at 3 бар.
- Fill valve open = loop connected to mains: pressure follows mains and «гуляет», can even drop if mains is weaker. Rule: open only to top up when cold < 1.3, stop at 1.5, ALWAYS close.
- Pressure rising over days with the fill valve closed → suspect leaking plate HE → master.
- Where scale forms (he asks this): plate HE gets fresh mains water on every hot-tap use → scales fastest and causes ГВС hot/cold; main HE sees the same closed-loop water, so new scale enters only with top-ups (frequent topping / fill valve left open adds it). The inlet flask filter stops rust/sand, NOT dissolved salts.
- White/rusty crust on a nut or fitting under the boiler = slow weep (water evaporates, salts stay). Could be a pipe union or the safety-valve outlet — never tighten blindly; ask for a close-up and a dry-napkin test overnight.

## Service prices (Uzbekistan, sum) — orientation only
Regional cities (Nukus) publish no price lists; masters quote by phone. Tashkent ranges: chistka/profilaktika combi 200k–400k; chemical flush of heat exchanger ~800k–960k; «не греет воду» call-out from 250k; replacements: HE from 1.3M, 3-way valve 450k, pump 600k, pressure sensor 250k; wall-boiler installation labour from 400–450k (materials and gas-service connection extra). Gaskets/parts are almost always extra — tell him to ask for the price «с прокладками». Re-check current prices before quoting; these drift.

## Radiator bleed (кран Маевского)
- Location: top side cap, usually on the end away from the pipes; metal body, white plastic swivel nozzle with a ~2 мм side hole, and a small metal slotted screw in the nozzle's centre. A plain chrome cap with no insert is a blank plug — do not touch.
- The white plastic part only rotates to aim the outlet (down into a cup); turning it does nothing — several free turns of it is the classic «кручу, ничего не происходит». The valve is the metal screw (flat screwdriver / ключ Маевского); if rusted, don't force it (stripped slot = replace the valve).
- Bottom white valves with «бабочки» = radiator shut-offs, keep open.
- Prefer boiler OFF and 15–20 min cool-down (water 50–80 °C). Turn only the metal screw, против часовой, ≤ ½ оборота; close по часовой without force. Nothing comes out after ½–1 turn → stop, close back, ask for a close-up (stuck/stripped insert or decorative cap).
- Only bleed for pressure if cold reading > ~2 бар or ≥ 2.5 hot.
