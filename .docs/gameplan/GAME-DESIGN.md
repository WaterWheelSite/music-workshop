# GAME-DESIGN — Music Workshop: The Symphony of a Silent World

## 0. Document control

| Item | Value |
|---|---|
| Game title | **Music Workshop — The Symphony of a Silent World** |
| Tagline | *"When the world forgot how to sing, one little inventor discovered that every broken thing could make a beautiful sound."* |
| Slug | `music-workshop` |
| Repository | `https://github.com/WaterWheelSite/music-workshop` (public, branch `main`) |
| Output root | `C:\Work\Game-dev\music-workshop\.docs\gameplan\` |
| Preset | **Standard** (`ASM-001`, `DEC-001`; default selection rule, not user-confirmed) |
| Package version | 1.0.0 — Gate 1, Gate 2, Gate 3 (Batches A–D), Gate 5 and mandatory `asset-engine.md` complete; Gates 4 and 6 honestly `HOLD` |
| Date | 2026-12-30 |
| Mode | **One-go mode** — Checkpoints 1–3 completed in one run, no `"continue"` waits |
| Source material | User brief "Music Workshop — The Symphony of a Silent World" (FACT-USER, 2026-12-30) |
| Evidence labels | `FACT-USER`, `FACT-PROJECT`, `MEASURED`, `ASM`, `PROPOSAL`, `DEC`, `OQ`, `RSK`; psychology strengths Research / Limited / Heuristic |
| Owning files | Each section file owns its rules; this master snapshot is rebuilt from them and is consistent at handoff. |
| Status line | **Design complete. Prototype result: `HOLD — awaiting prototype test results`. Release readiness: `HOLD — verification pending`.** |

**Build state:** this is a design and implementation-plan package, **not a playable Unity build**. Host design-data checks (package validator, stage validator, canonical replay, economy simulator, prompt coverage) ran and passed; Unity runtime, hardware, accessibility audits, playtests, legal review and release sign-off remain `HOLD` (`OQ-004`, `OQ-014`).

---

## 1. Executive summary

**Music Workshop — The Symphony of a Silent World** is a story-driven **2.5D musical crafting adventure** for family-friendly players aged 9+. **Melody**, a little clockwork inventor, finds her missing grandfather's abandoned workshop and a cracked Practice Flute in a world where nobody can hear music anymore. With **Coda**, a fussy clockwork songbird, she rebuilds modular instruments whose sounds physically reshape the world: a wooden flute calls wind that wakes Sleepbells and lifts kites; a mechanical violin makes ghost bridges solid; a big drum pushes ore and rings gongs; a crystal piano restores forgotten places.

Across **4 regions, 14 handcrafted story stages and 6 optional Echo Studies**, she restores each region's lost musical/emotional thread — **Happiness** (Lullaby Lane), **Courage** (Anvil Heights), **Communication** (Twofold Reach) and **Wonder** (The Quiet Spire) — gathers four Living Voices (Tobin's Laugh, Brindle's Brave Bleat, the Twin Finches' Duet, Melody's own Clockwork Heart), and learns that the Great Silence began with her grandfather's own World Symphony, a machine built to keep sound safe by holding it still. At **The Last Score** the player chooses between completing **The Maestro's Cadence** or writing **The Open Symphony**; both endings are warm, complete and replayable.

**Core pillars**
- **Instrument grammar:** `4 Bodies × 3 Cores per Body × 4 Materials × 5 Accent states (none + 4) × 5 Tunings = 1,200 configurations` (`DEC-007`, `ASM-009`). Body sets the Verb (Flute→Gust, Violin→Resonance, Drum→Pulse, Piano→Bloom); Material sets the Affinity (Whistlewood→Verdant, Brass→Clockwork, Lumen Quartz→Memory, Velvet Reed→Heart); Core shapes delivery; Accent is a comfort modifier. Any Core/Accent of the correct Body + Material solves a lock (`DEC-007`).
- **World that answers:** 29 objects, a 16-cell Resonance Matrix, 20 Hz deterministic domain, Ensemble Locks (6–12 s windows refreshed by each hit) and the late-game **Coda slot + Coda Perch** (`DEC-013`).
- **Safe creative laboratory:** crafting, dismantling, equipping and retuning are free; **no fail state**, no combat, no timers, no ads, no IAP, no analytics, no daily loop (`DEC-004`, `DEC-009`, `DEC-017`). Echo Dust (2,080 obtainable) buys only optional Tune comfort and six purely cosmetic Workshop restorations (1,920 sinks; 160 completionist surplus).
- **Accessibility as core design:** the entire game is completable with sound off through the shape-coded Visual Sound Language; reduced-motion, high-contrast, colourblind-safe palette, 150% text, full remapping, hold-free play and captions are specified (`A11Y-01`–`A11Y-20`).

**Key risks and unknowns**
- **Must be fun:** a built instrument visibly and audibly reshaping the room, and the next sound chaining onto it (`RSK-001`).
- **Largest design risk:** crafting collapsing into icon-matching/menu tedium or Ensemble fiddliness (`RSK-002`, `RSK-007`).
- **Largest technical risk:** 1,200 instrument configurations staying visually coherent/audibly pleasant at 60 FPS on minimum PC/Steam Deck alongside deterministic multi-force simulation (`RSK-003`, `RSK-004`, `RSK-010`).
- **Smallest prototype:** Unity 2.5D greybox, 2 rooms (~12–16 min) plus bench: `LVL-01-01` and adapted `LVL-01-03`; 5-player test (`test-notes.md` §6.2).

**Model defaults (all `ASM`, unconfirmed):** Standard preset; Windows 10/11 PC via Steam + Steam Deck Verified target; premium USD 19.99; audience 9+; 6–7 person team, 10–12 months, USD 220k–300k; English-only launch; no voice-over. See `registers/assumptions.md`, `decision-log.md`, `open-questions.md`.

---

## 2. Game Profile (owner: `profile.md`)

### 2.1 Needs, promise and loop

| Field | Value |
|---|---|
| Player fantasy | You are Melody, a small clockwork inventor with a keyhole heart and a workshop full of broken instruments — the one person who still believes every broken thing can make a beautiful sound. |
| Player promise | *"Every broken part can become an instrument, and every instrument you build changes how the world answers you."* |
| Core action | Read the room's signature plaques, craft and tune instruments at the workshop, then aim and play three Melody instruments plus (from `LVL-03-02`) one Coda-slot instrument at Coda Perches so sonic forces move, reveal, push and restore the environment. |
| Core rule | An instrument's Body sets its Verb, its Material sets its Affinity, its Core shapes delivery and its optional Accent modifies comfort. A receiver responds only to its required Verb from a matching Affinity; any Core/Accent of the correct Body + Material can solve a lock. Ensemble Locks require 2–4 signatures within a visible shared window. |
| Core loop | Explore → read plaques → recall to workshop if needed → assemble/tune/equip → aim and play → matching Verb + Affinity wakes the receiver → world responds → chain forces / refresh Ensembles → latch Chord Seals → reach Chord Crown → Movement Complete. |
| Win condition | **Stage:** all required Chord Seals latched + Interact with the open Chord Crown for 0.25 s. **Region:** complete its story stages, restore its Region Chord, collect its Living Voice. **Game:** collect 4 Living Voices, reach `LVL-04-02` Crown, choose and complete `LVL-04-03A` or `LVL-04-03B`. |
| Fail condition | **None by design** (`ASM-007`, `ASM-018`, `DEC-009`). No health, enemies, timer, lives or fail screen. Coda Lift, Rewind 5 s and Reset Room are free. |
| Session length | 25–40 minutes = one stage (8–20 min) + workshop visit (3–8 min) + story beats (`ASM-006`). Main path 6–8 hours (`ASM-029`). |
| Natural stopping point | `SCR-COMPLETE-01` after every stage, `SCR-COMPLETE-02` after every Region Chord; Workshop Hub and World Map are safe save points. |

**Player Needs Profile:** primary **builder/creator** and **puzzle explorer**; secondary **relaxer**, **narrative-immersed player**, **music-curious player**. Top three needs: **Autonomy/self-expression**, **Competence/insight**, **Relatedness/curiosity**. Intentionally not targeted: competitive comparison, leaderboards, social pressure, urgency/FOMO, daily streaks, spending-driven status, gambling-style rewards.

### 2.2 Classification (axes kept separate)

| Axis | Value |
|---|---|
| Experience / genre (primary; secondary) | Creative crafting / puzzle adventure; narrative adventure, sandbox workshop, music toy |
| Session model | Level session grouped by region with workshop hub between stages |
| Content structure | 4 regions, 14 story stages, 6 optional Echo Studies, 1 workshop hub, 1 map |
| Dimension | **2.5D** — 3D gameplay meshes constrained to the X–Y plane at Z=0 + painted 2D far/mid/near/foreground backdrops + 2D soft-depth UI (`DEC-006`) |
| Camera | Side-view perspective diorama, FOV 28°, 8° downward tilt, horizontal follow, room bounds (`ASM-027`) |
| Art style / representation | Handcrafted clockwork storybook (tactile, warm, luminous); hybrid modular 3D meshes + layered painted 2D cards + 2D 2.5D-look UI |
| Interaction | Move, climb, aim, hold/tap Play, switch slot, interact, craft/assemble, tune, dialogue/choice |
| Narrative model | Character-led linear story with one final binary choice and two complete endings; environmental restoration and Echo Letters |
| Complexity | Layered — instrument grammar → four Verbs → four Affinities → world receivers → Ensemble Locks → Coda slot/Perch four-instrument ensembles |
| Platform / input | Windows 10/11 PC via Steam + Steam Deck Verified target; keyboard + mouse, XInput gamepad, full remapping (`ASM-002`) |
| Business model | Premium one-time purchase, base USD 19.99; no ads/IAP/subscription/live ops (`ASM-003`, `ASM-025`) |
| Production scale / preset | Small team (6–7 people), 10–12 months, USD 220k–300k (`ASM-014`); **Standard** preset (`ASM-001`) |
| Audience | Family-friendly 9+, reading age 9+ (`ASM-004`) |

### 2.3 Falsifiable Experience Hypothesis

> "For curious, creative players aged 9+ who enjoy tactile building, cozy worlds and fair puzzles, Music Workshop delivers the fantasy of a little clockwork inventor whose handmade instruments physically reshape a world that has forgotten music, through assembling instruments from modular parts and aiming their Gust, Resonance, Pulse and Bloom forces at matching world receivers; and it succeeds if, in a moderated prototype playtest with 5 target players, at least 4 of 5 understand the goal of each of the first two prototype rooms unaided, at least 4 of 5 can explain unprompted that Body and Material choices mattered, at least 4 of 5 want to build another instrument, median enjoyment is at least 4/5, median perceived fairness is at least 4/5, and there are zero crashes or P0 blockers."

### 2.4 Smallest prototype

- **Scope:** Unity 2.5D greybox, 2 rooms (~12–16 min) plus Crafting Bench: **P1 `LVL-01-01` layout** (Practice Flute, two Sleepbells, Breath Bloom, Mote, Crown) and **P2 adapted `LVL-01-03` layout** (Field Bench unlocks Piano/Lumen Quartz/Chime; craft Crystal Piano; Bloom Forgotten Stage + Gust Sleepbell within 8.0 s; Crown). Full minimal flow: title → bench → briefing → play → seal → Movement Complete → save → quit/resume; Rewind/Reset, Pause, Reduced Motion and sound-off.
- **Placeholders:** `TEMP-ASSET-001`–`TEMP-ASSET-012` (listed in `test-notes.md` §6.1; none may ship).
- **Pass criteria (`ASM`, Gate 4):** ≥4/5 understand P1 unaided; ≥4/5 want next room; median enjoyment ≥4/5; median fairness ≥4/5; ≥4/5 explain Body+Material mattered; median bench time ≤90 s; ≥4/5 describe crafting as building/inventing; 0 crashes/P0; input-to-feedback ≤100 ms.
- **Outcome now:** `HOLD — awaiting prototype test results` (`OQ-004`).

---

## 3. Module Activation (owner: `module-activation.md`)

Preset Standard · **ACTIVE 19 · NOT APPLICABLE 4 · BLOCKED 0**

| Module | Status | Reason (short) |
|---|---|---|
| Game understanding and profile | ACTIVE | Gate 1 profile, separate axes, needs and falsifiable hypothesis |
| Mechanics and interaction | ACTIVE | Instrument grammar, controls, four Verbs/Affinities, 29 objects, Ensembles, Coda Perch, hints, tutorial, recovery |
| UI and screens | ACTIVE | 27 screens/overlays, flow, tokens, components, Unity UI plan |
| Player experience | ACTIVE | Always loaded; needs profile and per-mechanic rationale |
| Prototype and validation | ACTIVE | Always loaded; Gate 4 protocol and Gate 1–6 records |
| Reuse audit | ACTIVE | Always loaded; Gate 2 completed, 25 rows |
| Technical architecture | ACTIVE | Unity 6 LTS/URP, domain, save, performance, build/CI |
| Art and asset pipeline | ACTIVE | 2.5D direction, region/workshop looks, contracts, register |
| QA and playtesting | ACTIVE | 127 test cases, host checks, prototype and Round 2 protocols |
| Accessibility and localization | ACTIVE | Measurable rules `A11Y-01`–`20`; English launch workflow |
| Ethics | ACTIVE | Full `EQ-01`–`EQ-21` audit, 56 rows |
| Game feel and reward | ACTIVE | 4-step colour combo and 30 `DM` rows |
| Level and content design | ACTIVE | 14 story stages + 6 studies, 10 full samples, validator/replay |
| Narrative and world | ACTIVE | Premise, 10 cast entries, 60 beats, mystery boxes, two endings |
| Progression and economy | ACTIVE | Unlock schedule, Echo Dust ledger, Tune/cosmetics, free completion |
| Simulation and systems | ACTIVE | Deterministic 20 Hz sound-field world model and validation scenarios |
| AI and procedural systems | NOT APPLICABLE | All stages handcrafted; no runtime AI/opponent/procedural content; deterministic audio synthesis sits in animation-audio.md |
| Animation and audio | ACTIVE | 170 animations, 121 SFX bases/222 variants, 30 music stems, 8 haptics |
| Monetization and live ops | NOT APPLICABLE | Premium one-time purchase; no ads, IAP, subscriptions, events or live ops |
| Retention | NOT APPLICABLE | Finite single-player story; no daily loop, streaks, notifications or timed events |
| Analytics and privacy | NOT APPLICABLE | No runtime analytics, telemetry, accounts, cloud saves or personal data; local save only |
| Release and legal | ACTIVE | Standard checklist: policy, store, legal, production plan, 20 risks, 90-day plan |
| Asset prompts | ACTIVE | Mandatory `asset-engine.md`: 529 generated prompts + 175 source-only rows; zero missing |

Multiplayer/network/social: not requested; no network module exists; none designed.

---

## 4. Narrative and World (owner: `narrative.md`)

**Premise:** Every town in the valley once had its own music. After **The Great Silence**, instruments stopped and people forgot what music felt like. **Melody**, a small clockwork inventor, finds her missing grandfather **Aurel Vox's** abandoned workshop and one cracked Practice Flute. With **Coda**, a clockwork songbird, she rebuilds instruments whose sounds move, reveal, push and restore the world. Each region has lost a human musical thread: **Happiness** (`REG-01` Lullaby Lane), **Courage** (`REG-02` Anvil Heights), **Communication** (`REG-03` Twofold Reach), **Wonder** (`REG-04` The Quiet Spire). The twist: the Silence began with Aurel's own **World Symphony**, a vessel built to keep every sound safe by holding it still. Finishing it requires the **Living Voices** of living creatures, and only the player can decide whether to complete his score or write a new one.

**Tone:** warm, tactile, gently funny, emotionally honest, family-friendly; no villains, no cruelty, no scolding. Aurel's mistake is a loving one made by someone afraid of losing what he loved.

**Cast (`CH-01`–`CH-10`):**

| ID | Name | Role | Want / flaw / change | Signature sound |
|---|---|---|---|---|
| `CH-01` | Melody | Protagonist, clockwork inventor | Wants to find Grandfather and hear music; flaw: believes she must fix everything alone and that a made thing cannot make "real" music; change: learns her own heartbeat counts and music is made together. | `SFX-CH-001`–`006` glass-bell motif, key trill |
| `CH-02` | Coda | Clockwork songbird companion, hint-giver, Coda Perch partner | Wants to keep Melody steady and find the lost song; flaw: fusses over "wrong notes"; change: learns to improvise. | `SFX-CH-007`–`010` chirps, wing whirr |
| `CH-03` | Aurel Vox | Missing grandfather, inventor echo | Wants to preserve every beautiful sound; flaw: thought keeping meant not letting it change; change: accepts a living symphony must be played and shared. | `SFX-CH-011`–`013` low cello hum, quill, echo bell |
| `CH-04` | Mara Bellweather | Hush-Hollow baker and lantern-keeper | Wants to bring back the Laughing Round; flaw: insists "we're fine" and refuses help; change: laughs, asks for help. | `SFX-CH-014`–`015` rolling hum, bell laugh |
| `CH-05` | Tobin | Hush-Hollow child; **Living Voice 1 = Tobin's Laugh** | Wants his kite to fly to the Maypole; flaw: shy about humming/laughing in front of others; change: shares his laugh and puts it in the Open Symphony. | `SFX-CH-016`–`018` giggle motif, kite string |
| `CH-06` | Orin | Anvil Heights forge apprentice | Wants to ring the Heartlift's starting bell; flaw: afraid of loud mistakes; change: rings the bell and finds the rhythm still catches him. | `SFX-CH-019`–`021` hammer tap, steady bell |
| `CH-07` | Brindle | Cragspine mountain goat; **Living Voice 2 = Brindle's Brave Bleat** | Wants to climb the Heartlift and keep Orin moving; flaw: stubborn and loud; change: learns to wait for Orin's rhythm. | `SFX-CH-022`–`024` bright bleat, collar jingle |
| `CH-08` | Sena | Twofold Reach west tower keeper | Wants the east tower to hear her; flaw: speaks louder instead of listening; change: learns call-and-response and lets a different answer be part of the song. | `SFX-CH-025`–`027` low pennywhistle |
| `CH-09` | Daro | Twofold Reach east tower signal keeper | Wants to prove the east does not need the west; flaw: answers everything with the same signal; change: answers in his own register and discovers harmony. | `SFX-CH-028`–`030` bright cornet, flag snap |
| `CH-10` | Twin Finches | Bridge birds; **Living Voice 3 = Twin Finches' Duet** | Want a safe nest on the bridge cables; sing only when both sides answer; their duet becomes the bridge's Living Voice. | `SFX-CH-031`–`032` low call / high answer |

**Living Voices:** `VOICE-01` Tobin's Laugh (`LVL-01-04`), `VOICE-02` Brindle's Brave Bleat (`LVL-02-04`), `VOICE-03` Twin Finches' Duet (`LVL-03-03`), `VOICE-04` Melody's Clockwork Heart (`LVL-04-02`). All four are earned in main story; none is gated by a study or purchase.

**Story arc:** Hook `STB-001`–`006` → Lullaby Lane `STB-007`–`017` → Anvil Heights `STB-018`–`030` → **Midpoint twist** `STB-031` (Aurel's World Symphony kept sound; it did not steal it) → Twofold Reach `STB-032`–`041` → Quiet Spire `STB-042`–`049` → Finale A `STB-050`–`053`/`058` or Finale B `STB-054`–`057`/`059` → Epilogue `STB-060`. 60 beats total, each at most 2 short lines of ≤72 characters, all skippable and replayable in the Journal (`DEC-021`).

**Two endings (`SCR-FINALE-01`, `REQ-012`):**
- **The Maestro's Cadence (`LVL-04-03A`):** complete Aurel's World Symphony exactly as written. Every voice is held in a perfect, unchanging chord; the world hears again, and the Spire becomes a warm concert hall. Bittersweet: beautiful, the same every time; the workshop stays open for anyone who wants to add a note.
- **The Open Symphony (`LVL-04-03B`):** return each voice to its owner and compose an open theme every village answers in its own key. Hopeful: a little messy and alive; Aurel's echo rests; the Spire becomes a shared bandstand.
- Both are complete and warm; neither is marked "true" or "bad"; the other ending remains replayable after completion without losing instruments, dust or progress.

**Mystery boxes (planted → recalled → answered):** (1) Why did instruments stop? (`STB-013` → `STB-023` → `STB-031`); (2) Where did Grandfather go? (`LVL-02-01`/`STB-023` → `LVL-02-04` → `STB-043`–`044`); (3) What is the World Symphony for? (`STB-013`/`031` → `STB-037`/`LVL-04-01` → `STB-045`–`048`); (4) Can music be kept, or must it be played? (`STB-037`/`045` → `SCR-FINALE-01` → chosen ending/post-ending beat).

**Visible restoration:** `RESTORE-01`–`03` switch each region's eight environment layers from `Still` to `Breathing` and light the Workshop window garden, forge hearth, map-table bridge and letter shelf; `RESTORE-04` opens the skylight differently for Ending A or B. Six optional cosmetic restorations (`COS-01`–`COS-06`) are pure decoration.

---

## 5. Mechanics and Interaction (owner: `mechanics.md`)

### 5.1 Controls (Windows PC / Steam Deck; touch N/A)

`CTRL-01` Move (A/D or Left/Right; left stick) · `CTRL-02` Climb (W/S; left stick) · `CTRL-03` Aim (mouse; Assisted Aim default ON + Shift+A/D fine rotate; right stick) · `CTRL-04` Play (hold LMB/Space or RT; hold-free toggle alternative) · `CTRL-05` Switch slot (1/2/3 or Tab; LB/RB, D-pad Left/Right) · `CTRL-06` Interact (E/F; X) · `CTRL-07` Coda Nudge (H; Y) · `CTRL-08` Rewind 5 s (R; D-pad Down) · `CTRL-09` Reset Room (T or hold D-pad Up; tap in hold-free) · `CTRL-10` Pause (Esc; Start) · `CTRL-11` Journal (J; View) · `CTRL-12` Craft/assemble UI · `CTRL-13` UI navigate/confirm/back · `CTRL-14` Hold-free Play toggle. Input is mapped to intents in `SYS-001`; gameplay never reads raw keys.

### 5.2 Instrument grammar and stats

| Body | Verb | Cores (3) | Base stats |
|---|---|---|---|
| `BODY-FLUTE` Breeze Flute | **Gust** | Reed (balanced), Bellows (wide/short/strong), Ocarina (long/narrow) | Cone reach 7.0 u, half-angle 17°, force 8.0 u/s², contact 0.60 s, channel 2.5 s, linger 2.0 s |
| `BODY-VIOLIN` Resonance Violin | **Resonance** | Bow (balanced), Spinet (short/wide), Aeolian (long/narrow) | Beam/fan reach 9.0 u, half-angle 12°, contact 0.50 s, channel 2.5 s, linger 6.0 s for bridges/structures (2.4 s for reveal-only) |
| `BODY-DRUM` Heartbeat Drum | **Pulse** | Membrane (radial), Hammer (directional, strong), Kettle (wide radial) | Radial ring radius 5.5 u, impulse 6.0 u/s, wave speed 14 u/s, latch 8.0 s, cooldown 0.5 s |
| `BODY-PIANO` Memory Piano | **Bloom** | Chime (radial), Arpeggio (forward fan), Dulcimer (placed aura ahead) | Aura radius 6.5 u, contact 0.40 s, channel 2.5 s, restored duration 12.0 s |

**Materials → Affinity:** `MAT-WOOD` Whistlewood→Verdant; `MAT-QUARTZ` Lumen Quartz→Memory; `MAT-BRASS` Brass→Clockwork; `MAT-VELVET` Velvet Reed→Heart.
**Accents:** `ACC-AMPLIFIER` reach ×1.15; `ACC-SUSTAINER` linger/latch/restored ×1.30; `ACC-TUNER` channel ×1.20 and Breath regen 1 note/0.64 s after 0.4 s; `ACC-FOCUSER` potency ×1.20, reach/area ×0.90.
**Tuning:** 5 pentatonic keys, pitch/name only. **Tune tiers I–III:** +6/12/18% reach, optional, Echo Dust 10/20/30, fully refundable; never required by a stage.
**Solvability invariant:** every receiver lies within **5.0 u** of a designated Play Pad with clear line-of-sight; shortest legal reach is Bellows × Focuser = **5.355 u**; therefore any Core/Accent of the right Body + Material solves any lock of that Verb. `tools/validate_stage.py` enforces ≤5.0 u on every canonical step.
**Breath:** max 3 notes; Play costs 1; regen 1 note/0.8 s after 0.5 s idle; channel min 0.35 s / max 2.5 s (Tuner 3.0 s); Pulse tap costs 1, cooldown 0.5 s; empty Breath is soft-corrected and never a dead end; Breath Blooms refill to 3.
**Satchel:** 3 Melody slots from start + 1 **Coda slot** unlocked after `LVL-03-02`; Vault 24 designs; 4 loadout presets; Coda-slot design is played only by Coda at Coda Perches.

### 5.3 Resonance Matrix — 16 canonical Verb × Affinity responses

| Verb \ Affinity | Verdant (Whistlewood) | Clockwork (Brass) | Memory (Lumen Quartz) | Heart (Velvet Reed) |
|---|---|---|---|---|
| **Gust** | `OBJ-007` Sleepbell wakes into platform; `OBJ-008` Glider Kite rides rail and latches | `OBJ-009` Pinwheel Winch turns and latches a gate/lift | `OBJ-010` Echo Fog parts and unblocks the path | `OBJ-011` Heart Banner lifts and holds a Sunheart Gate |
| **Resonance** | `OBJ-012` Seedpod Bridge knits across a gap | `OBJ-013` Spectral Scaffold becomes solid ghost-iron | `OBJ-014` Memory Bridge reveals and holds a span | `OBJ-015` Listening Shell opens with a stored voice clue |
| **Pulse** | `OBJ-016` Hollow Log rolls into a bridge or plate | `OBJ-017` Ore Cube slides 1.5 u; ring strikes gongs/plates | `OBJ-018` Memory Bell toggles its gate/lift | `OBJ-019` Courage Drum opens a courage gate |
| **Bloom** | `OBJ-020` Garden Bloom unfolds a petal platform | `OBJ-021` Ghost Gear turns temporarily | `OBJ-022` Forgotten Place returns for 12 s | `OBJ-023` Cherished Keepsake restores a treasured object/memory/path |

`OBJ-024` Breath Bloom = neutral refill; `OBJ-004` Echo Lock = generic receiver; `OBJ-005` Chord Seal latches; `OBJ-006` Chord Crown completes; `OBJ-026` Pressure Plate; `OBJ-027` Resonance Gate; `OBJ-028` Wave Wall (opaque, blocks sound lines and movement); `OBJ-029` Coda Perch. Mismatch gives a readable grey *dead echo* and no state change (`DM-004`). Full 29-object list with states, domain values and `ANM`/`SFX` IDs is in `mechanics.md` §3.7.

### 5.4 Completion, Ensemble Locks, Coda Perch, recovery

- **Completion:** all required Chord Seals latched → Chord Crown opens; Interact 0.25 s → `COMPLETE`/`SCR-COMPLETE-01`; 3 optional Echo Motes per stage; no star rating.
- **Ensemble Locks:** 2–4 receivers linked to one seal; all active at once. Window **6.0 s** default, **8.0 s** tutorial `LVL-01-03`, **10.0 s** for `LVL-02-04` and `LVL-03-03`, **12.0 s** for `LVL-04-02`/finales. Countdown starts on first member activation; every new member activation resets the shared timer to full. On expiry, non-latched members reset, with a soft two-note cue and "Window closed — try again."; no Breath or progress loss.
- **Coda slot / Coda Perch:** from `LVL-03-03`, Interact at a Perch makes Coda play its Coda-slot design from the Perch's fixed anchor for **12.0 s** (sustained field refreshing matching receivers every 0.25 s; Pulse every 2.0 s), then a **2.0 s cooldown**. Coda uses no Melody Breath. An empty Coda slot prompts a free recall to the workshop; no soft-lock.
- **Recovery:** **Coda Lift** after 7 unsupported ticks or Y<−2.0 u returns to last safe ground in 0.4 s; **Rewind 5 s** restores the nearest snapshot 5 s ±0.25 s; **Reset Room** restores the room start while preserving latched checkpoint seals; all free, no Breath or reward loss.
- **Chain (feedback only):** distinct Verbs activated within 4.0 s up to 4 steps; drives colour/pitch only (`DM-007`–`009`), never rules or rewards.
- **Hints:** `SCR-PLAY-04` free, unlimited, three tiers Nudge → Point → Plan from validated solutions; panel pauses tick; optional quiet offer at most once after 3 Resets or 8 min, can be disabled; no paid hint or ad.
- **Mechanics list:** `MECH-001` Instrument Assembly · `002` Aim/Play/Breath · `003` Gust · `004` Resonance · `005` Pulse · `006` Bloom · `007` Affinity/Signature Reading · `008` World Receivers · `009` Chord Seals/Crown · `010` Ensemble Locks · `011` Coda slot/Perch · `012` Rewind/Reset/Coda Lift · `013` Coda Nudge · `014` Workshop Recall/Satchel · `015` Resonance Chain · `016` Onboarding. Each has mastery arc, Psych Rationale and UX risk in `mechanics.md` §8.
- **Tutorial:** first ten stages teach one idea each (Gust/Sleepbell; cone width/Bellows; Bloom/Ensemble; chain/kite; Pulse/cube/plate; Resonance scaffold; Bloom×Clockwork prep-first; three-instrument finale; Echo Fog/Memory Bell; Heart Banner/call-and-response); prompts ≤12 words, skippable/replayable, accessible variants, no timers/ads.

---

## 6. Simulation and Systems (owner: `simulation.md`)

- **Boundary:** single X–Y plane, fixed-point milli-units (1/1000 u), **20 Hz** ticks (50 ms), integer timers; real acoustics, rigid-body physics, 3D depth, combat, AI, economy ticks and weather are out of scope. No runtime randomness; no Unity Rigidbody decides puzzle outcomes.
- **Per-tick order:** pre-tick commands → Melody movement → Breath regen → field/Pulse spawn → Pulse wave advance → receiver matching/activation/timers → Ensemble group update/latch/expiry → direct seals & gates → kinematic object motion + Coda Perch timers → support & Coda Lift → Crown completion check → chain presentation mask → snapshot every 5 ticks and FNV-1a state hash.
- **Key formulas/constants:** see `PARAM-001`–`PARAM-040`; examples: `PARAM-004` Breath 3 notes/1 note per Play; `PARAM-009` Flute base; `PARAM-011` Violin base; `PARAM-013` Drum base; `PARAM-015` Piano base; `PARAM-019` Play Pad ≤5.0 u; `PARAM-020` shortest reach 5.355 u; `PARAM-021` window 8/6/10/12 s; `PARAM-022` Coda Perch 12 s/2 s pulse/2 s cooldown; `PARAM-029` snapshot ring 32 entries every 5 ticks; `PARAM-035` Tune/cosmetic costs.
- **Invariants:** I1 Melody never inside a solid after a step; I2 Breath in [0,3000] milli-notes; I3 no negative timers; I4 activation requires exact Verb + Affinity; I5 latched seals never unlatch inside an attempt; I6 satisfied Ensembles stay satisfied; I7 ledger grants never double-apply; I8 identical inputs produce identical state hashes.
- **Save continuation:** simulation state is memory-only during a stage; each Chord Seal latch writes a checkpoint (seal mask, mote mask, entry position); temporary dynamics reset on resume; Rewind snapshots are not written to disk; no dust is granted until Movement Complete.
- **Validation:** `VAL-SIM-01` Gust wake/ticks; `02` affinity negation; `03` LoS wall; `04` Pulse cube + plate; `05` Resonance linger; `06` Ensemble refresh/expiry; `07` snapshot/Rewind hash; `08` Coda Perch four-signature finale; `09` 100-run repeatability ×2 seeds ×2 device classes. All specified; execution **HOLD** until EditMode tests exist.

---

## 7. Level and Content Design (owner: `levels.md`)

**Structure:** 4 regions · 14 story stages · 6 optional Echo Studies · 10 fully specified samples (with `music-stage/1` JSON) · 3 Echo Motes per story stage (42 total) · one Workshop Hub.

| Region | Nodes | Lost thread / chord | Finale / Voice | Echo Studies |
|---|---|---|---|---|
| `REG-01` Lullaby Lane (Hush-Hollow) | `LVL-01-01` The Unlocked Door (Tutorial) · `01-02` Kite Weather (Easy) · `01-03` The Sleepy Orchard (Easy) · `01-04` The Laughing Round (Medium/Finale) | Happiness · G major, 96 BPM | Tobin's Laugh (`VOICE-01`) | `LVL-X-01` |
| `REG-02` Anvil Heights (Cragspine) | `LVL-02-01` First Beat (Tutorial) · `02-02` Strings in the Dust (Easy) · `02-03` The Heartlift (Medium) · `02-04` The Steady Hammer (Hard/Finale) | Courage · D minor→D major, 104 BPM | Brindle's Brave Bleat (`VOICE-02`) | `LVL-X-02`, `LVL-X-03` |
| `REG-03` Twofold Reach (Whisperwood) | `LVL-03-01` The West Tower (Medium) · `03-02` The East Tower (Medium) · `03-03` The Unheard Bridge (Hard/Finale) | Communication · A Dorian, 88 BPM | Twin Finches' Duet (`VOICE-03`) | `LVL-X-04`, `LVL-X-05` |
| `REG-04` The Quiet Spire | `LVL-04-01` The Listening Stairs (Hard) · `04-02` The Last Score (Expert) · `04-03A` The Maestro's Cadence (Expert/Finale A) · `04-03B` The Open Symphony (Expert/Finale B) | Wonder · C Lydian, 76 BPM | Melody's Clockwork Heart (`VOICE-04`) | `LVL-X-06` |

**Difficulty curve (`ASM`):** Tutorial ≥90% first-try (6–10 min) → Easy ≥85% (8–12) → Medium 65–75% (10–15) → Hard 55–65% (12–18) → Expert 45–55% (15–22); relief via `LVL-02-01` tutorial after Region 1 finale, `LVL-03-01` Medium opener after `02-04`, and Relax/Bonus studies `X-01`, `X-02`, `X-03`, `X-05`. No stage requires Tier I+ Tune, a study or a paid feature.

**Ten fully specified samples:** `LVL-01-01`, `01-02`, `01-03`, `01-04`, `02-01`, `02-02`, `02-03`, `02-04`, `03-03`, `04-02` — each with layout, pads, objects, intended solution, 3 Motes, hints, threats/edge cases, dialogue/music and expected time in `levels.md` §4, plus JSON in `data/levels/`.

**Canonical sample highlights:**
- `LVL-01-03`: craft Lumen Quartz Chime Piano; Bloom `FP-S` at P-B1, run to P-G and wake Sleepbell A inside an **8.0 s** first Ensemble; optional Memory Stair for `M3`.
- `LVL-02-04`: Brass Piano ghost gear → ride lift → Brass Violin Scaffolds A and B → Velvet Reed Hammer Drum Courage Drum; four locks in a **10.0 s** Grand Ensemble; Orin rings the forge bell; `VOICE-02`.
- `LVL-03-03`: Coda-slot Brass Chime Piano at CP-1 restores both Ghost Gears (4.12 u each, Chime radius 6.5 u) → bridge Seal; then west chime, Listening Shell, east chime within **10.0 s** → `VOICE-03`.
- `LVL-04-02`: `S1` Flute Sleepbell + Coda Piano Keepsake; `S2` Quartz Violin Memory Bridge + Brass Drum Ghost Gear; `S3` Flute SB-2 (latches) → Quartz Violin MB-2 → cross to CP-2 for Coda Piano Keepsake → same-spot Drum GG-2, four signatures inside **12.0 s**; `VOICE-04` and `SCR-FINALE-01`.

**Content pipeline:** Unity Stage Editor → `music-stage/1` JSON → `tools/validate_stage.py` (schema, IDs, bounds, 5.0 u pads, unlocked parts, seals, 3 Motes, hints, solution references) → `tools/replay_stage.py` (host canonical graph to `COMPLETE`) → Unity EditMode replay → human PC/Deck check; rejection criteria, versioning, rollback and 5–7 days/stage velocity estimate are in `levels.md` §7. **Post-launch content:** not committed (`ASM-026`); optional free Echo Pack only after M3 velocity/sales review.

---

## 8. Progression and Economy (owner: `economy.md`)

| Item | Value |
|---|---|
| Currency | **`CUR-01` Echo Dust** only; not purchasable, no repeatable farm, cap 9,999 (max obtainable 2,080) |
| Sources (2,080) | 14 story stage first clears × 80 = 1,120; 42 Echo Motes × 10 = 420; 6 Echo Studies × 60 = 360; 3 Region bonuses × 60 = 180 |
| Sinks (1,920) | 24 instruments × 3 Tune tiers (10+20+30 = 60) = 1,440; 6 cosmetics (40+60+80+80+100+120) = 480 |
| Completionist result | Collect all + buy all = **160 surplus**; free story path costs **0 Echo Dust** |
| Free actions | Crafting, dismantling, part swaps, equipping, renaming, loadout presets, Tune reset and Dismantle refunds (100% Tune dust) |
| Progression currency | 16 part families unlocked by story: start Flute/Reed/Wood; `01-02` Bellows/Ocarina/Amplifier + Tune I; `01-03` Piano/Quartz/Chime + Arpeggio/Sustainer; `01-04` Dulcimer/Tuner; `02-01` Drum/Brass/Membrane + Hammer/Kettle; `02-02` Violin/Bow + Spinet/Aeolian/Velvet Reed + Tune II; `02-03` Focuser; `03-02` Coda slot; `03-03` Tune III; studies/`X-06` as mapped |
| Collection | Vault 24 designs; 3 Melody slots + 1 Coda slot; 4 loadout presets; 42 story Motes; 4 Living Voices; workshop shelf grows with designs |
| Optional restoration | `COS-01` Lantern Garland 40; `COS-02` Woven Echo Rug 60; `COS-03` Blueprint Wall 80; `COS-04` Window Garden 80; `COS-05` Music Box Shelf 100; `COS-06` Aurora Skylight 120 — purely decorative |
| Integrity | All grants keyed/idempotent; refunds exact; single integer transaction; no clock-dependent systems; Vault-full and starter-protection rules; no P2W or paid randomness |
| Simulator (`MEASURED`) | `tools/economy_sim.py`, seed 20261230, 10,000 runs per cohort: saver min 1,440/median 1,580/max 1,720; completionist 160; casual min 1,100/median 1,550/max 1,900; **0 negative, 0 blocked, PASS** |

---

## 9. UI, Screens and Design System (owner: `screens-and-ui.md`)

- **27 screens/overlays** with full field tables: `SCR-BOOT-01`, `SCR-MENU-01` (Main Menu), `SCR-MENU-02` (Save Select), `SCR-INTRO-01`, `SCR-MENU-04` (Credits), `SCR-MENU-05` (Extras), `SCR-HUB-01`–`05` (Workshop, Bench, Satchel, Vault, Cosmetics), `SCR-MAP-01`, `SCR-PRE-01`, `SCR-PLAY-01` (HUD), `SCR-PLAY-02` (Pause), `SCR-PLAY-04` (Hint), `SCR-PLAY-05` (Journal overlay), `SCR-STORY-01`, `SCR-COMPLETE-01`, `SCR-COMPLETE-02`, `SCR-FINALE-01`, `SCR-END-01`, `SCR-SETTINGS-01`, `SCR-CONTROLS-01`, `SCR-JOURNAL-01`, `SCR-ERROR-01`, `SCR-CONFIRM-01`; `SCR-PLAY-03` (Reset/Rewind confirm) is N/A — hold ring/immediate rewind. Shop, ads, purchase, consent, parent gate, daily, notifications and rate prompts are **N/A — absent by design**.
- **Flow:** Boot → Menu → (Save Select → Intro → Hub) | Continue → Hub; Hub ↔ Bench/Satchel/Vault/Cosmetics/Journal, Hub → Map → Briefing → stage load → Play; Play ↔ Pause/Hint/Journal/Story; Play → Movement Complete → (Region Restored) → Hub/Map; `LVL-04-02` Crown → Finale Choice → Finale → Ending → Hub. Back closes top popup first; gameplay Esc opens Pause; 300 ms confirm debounce; focus loss auto-pauses.
- **2.5D UI look:** top-left 45° light; bevels elevation 0–3 = 4/8/12/6 px; 3-layer sprite structure; shadows `0 4px 8px` to `0 16px 32px rgba(19,32,43,.25–.38)`; 3-stop gradients; 4 px ink `#13202B` contour; 9% top-face perspective; 4% grain; press travels exact bevel in 70 ms, release 160 ms 3% overshoot. Full rule table in `screens-and-ui.md` §3.
- **Colour tokens (measured contrast):** `text-primary #1E2A33` on `surface #F4E6CC` 11.88:1; `text-secondary #4B5A63` 5.79:1; `accent-teal-text #1F6F67` 4.83:1; `accent-brass-text #8A5A14` 4.79:1; `success #2E6B3A` 5.19:1; `warning #8A4F0C` 5.32:1; `error #B03A2E` 4.88:1; `text-on-dark #F4E6CC` on `bg-ink #13202B` 13.42:1; muted `#B8C4C9` 9.28:1; focus ring `#FFD166` 11.48:1 on ink (always paired with ink outline on parchment). Verb/Affinity fills: Gust `#2F7C98`, Resonance `#6B4A8C`, Pulse `#B84F3A`, Bloom `#4F7A3A`; Affinity Verdant `#4F7A3A`, Clockwork `#8A5A14`, Memory `#2F6F9E`, Heart `#B84F3A`, each with unique shape and pattern. Reward steps `#2A8C82 → #D9A441 → #E07A5F → #FFC857` are reserved for `DM` hits.
- **Typography:** Fraunces (display, SIL OFL 1.1, fallback Georgia) + Atkinson Hyperlegible (body, SIL OFL 1.1, fallback Verdana); 1920×1080 reference; Title 56/64, H1 40/48, H2 28/36, Body 22/32, Caption 18/26 (minimum), Button 22/28, Number 28/34; 100/125/150% scale; 40% expansion; no baked text except approved logo wordmark.
- **Layout:** CanvasScaler 1920×1080 match 0.5; 16:9, 16:10, 21:9 support; minimum 1280×720; 1280×800 Deck; 48 px side margin; 8 px spacing grid; targets ≥48 px; layout matrix at 6 resolutions × 100/125/150% + 140% pseudo-localisation.
- **Scenes/prefabs:** Boot, MainMenu, Workshop, WorldMap, Stage_REG01–04 + Persistent; `PF_UI_*`, `PF_HUD_*`, `PF_STAGE_*`, `PF_CH_*`, `PF_CAM_StageFollow`, `PF_AUDIO_SourcePool`; UI atlases ≤2048².

---

## 10. Art Direction and Asset Pipeline (owner: `art-assets.md`)

- **Direction:** handcrafted, tactile, warm, clockwork, storybook. Six word-pictures (music box under a lamp; layered paper pop-up valley; clockwork workbench; cliffside forge town; misty tuning-fork gorge; round observatory under aurora). Ink/parchment foundations with teal/brass workshop identity and region accents; round characters, chamfered brass, petals/leaves/spirals/tuning forks/gears; warm key from front-left, cool teal rim; family-friendly avoid list (no gore, weapons, horror, gambling, urgency imagery).
- **2.5D representation:** 3D meshes constrained to X–Y plane at Z=0 for characters (1.05 u Melody), instruments, objects and select props; painted 2D cards for far Z+20 / mid +12 / near +6 / foreground −3.5 with parallax 0.15/0.40/0.80/1.20; perspective side-view camera FOV 28°/8° tilt; URP key `#FFE2B0` + teal rim `#7FE3D4`; blob/contact shadows; UI follows the 2.5D look rule table.
- **Region looks × 8 assets each (Still/Breathing × 4 layers):** Lullaby Lane (mint/peach/buttercream, kites, Maypole, lanterns, sleeping bellflowers), Anvil Heights (slate/ember/gold, Heartlift, forge, ghost scaffolds), Twofold Reach (teal/plum/mist, twin tuning-fork towers, bridge, finches), Quiet Spire (indigo/ivory/aurora, organ pipes, star maps, listening stairs). `Still → Breathing` keeps silhouettes aligned and adds colour, motion, light and life. Workshop base 4 layers + `AST-ENV-WKS-R1..R3` restoration overlays + `AST-ENV-WKS-END-A/B` + `AST-ENV-COS-01..06` cosmetics.
- **Asset inventory (274 register rows):** environment 47; characters 20 (10 meshes + 10 portraits); instrument kit 25 (4 bodies, 12 cores, 4 accents, 4 material trim sets, 1 stand — 1,200 configurations composed at runtime, no per-combination export); world objects 27; VFX 18; UI 29 master families → 115 state/variant outputs; endings 6; store generated 7; source-only fonts 2 + store captures 7. Totals in `asset-engine.md`: **258 non-store visuals + 7 store + 12 FX sheets + 222 SFX variants + 30 music stems = 529 generated prompts**; source-only 175.
- **Budgets (`ASM`):** texture memory ≤600 MB; env layers ≤160 MB; UI atlases ≤64 MB; stage draw calls ≤300; composed instrument ≤8k tris/≤3 materials; particle systems ≤12, live particles ≤600; visible tris ≤60k; `TEMP-ASSET-001`–`012` prototype placeholders must all be replaced before beta and fail the release scan if present.
- **Pipeline:** prompt pack for concept/first drafts → human final/retouch (`ASM-024`) → register contract → import in real camera/UI → acceptance check → provenance log; licence/IP records in `release-legal.md` §5; any AI-assisted output disclosed per `POL-005` (`OQ-009`).

---

## 11. Animation and Audio (owner: `animation-audio.md`)

- **Animation (170 IDs):** `ANM-UI-001`–`020` (button idle/focus/press/release/disabled/locked, toggles, sliders, tabs, cards, panels, toasts, counters, errors, turntable, socket snap, sound-shape preview); `ANM-SCR-001`–`012` (boot, menu, push/pop, modal in/out, stage curtain, results, hint drawer, credits, ending); `ANM-CH-001`–`036` (Melody 10, Coda 6, Aurel 4, Mara 3, Tobin 3, Orin 3, Brindle 3, Sena 2, Daro 2); `ANM-GP-003`–`029` idle + `ANM-GP-103`–`129` active (27 objects × 2); `ANM-FX-001`–`012` generated VFX flipbooks; `ANM-AMB-001`–`036` ambient loops (32 region layer states + 4 workshop layers). Every row has trigger, duration, easing, interrupt, reduced-motion alternative, sound, haptic, priority.
- **Feedback:** inputs respond within **100 ms**; press travels 8 px in 70 ms, release 160 ms with 3% overshoot; chain steps use `ANM-FX-001`–`004`; no sequence >3 flashes/s; no full-screen white flash; level 4–6 rewards never stacked back-to-back.
- **SFX (121 bases → 222 variant files):** instrument layers 20 bases/60 variants (4 body + 12 core + 4 material); world objects 27/54; characters 32/32; UI 20/40; ambience 8 loops; rewards 14/28. Runtime instrument = Body articulation + Core envelope + Material timbre + Accent filter, quantised to the current region scale; pitch ±3 semitones.
- **Music (8 cue families, 30 stems):** `MUS-001` Main Menu (2 stems); `MUS-002` Workshop (3); `MUS-003` Lullaby Lane G major 96 BPM (4); `MUS-004` Anvil Heights D minor→D major 104 BPM (4); `MUS-005` Twofold Reach A Dorian 88 BPM (4); `MUS-006` Quiet Spire C Lydian 76 BPM (4); `MUS-007` Last Score (5 stems including four voice motifs); `MUS-008A` Maestro's Cadence (2) and `MUS-008B` Open Symphony (2). Crossfades 1200–1500 ms; pause ducks 6 dB; 150–300 ms quiet dip before payoffs; Ending A repeats its cadence every 16 s by design, Ending B varies every 8 bars.
- **Mix/technical:** Master 80, Music 70, Instrument 85, SFX 80, UI 70, Voice/Characters 75, Ambience 55; full mix -16 LUFS integrated, peaks below -1 dBTP, stems -18 LUFS; 32 logical voices with priority steal; 48 kHz sources, OGG Vorbis; audio focus/pause safe; 8 haptics `HAP-001`–`008` with independent toggle and non-haptic fallback.
- **Sound-off:** full Visual Sound Language (Verb shapes/colours + Affinity icons/patterns), numeric window timers, text labels, captions; every SFX base has a substitute; sound-off playthrough is a P0 test.

---

## 12. Technical Plan (owner: `technical-plan.md`)

- **Baseline:** Unity 6 LTS (`6000.0.x`, exact patch pinned at project start) + URP 3D renderer, IL2CPP x86-64, Input System 1.11.x, TextMeshPro, Unity Localization 1.5.x, Addressables 2.x, Cinemachine 3.x, Test Framework; Windows 10 21H2+ and SteamOS 3/Deck; Git + Git LFS; `unity-publishing-pipeline` `CONFIGURE` at M2 for Steam builds.
- **Assemblies:** `Game.Domain` (pure C#), `Game.Application`, `Game.Infrastructure`, `Game.Presentation`, `Game.Content`, `Game.Editor`, `Game.Tests.EditMode/PlayMode`; Domain never references UnityEngine. Scenes: Boot, MainMenu, Workshop, WorldMap, Stage_REG01–04 + Persistent; Addressables groups per region/UI/audio/characters.
- **Systems `SYS-001`–`018`:** Input/Intent Router; Instrument Assembly/Catalog; Resonance Field Simulation; World State (receivers, Ensembles, Seals, Coda Perch); Stage Loader/Validator; Progression/Vault/Ledger; Save/Backup/Migration; UI Screen Stack/Tutorial/Hints; Adaptive Audio & Music Director; Instrument Synth/Layer Playback; Animation & Feedback Director; Coda Companion/Sensor; Localization & Accessibility Settings; Camera/Presentation; Workshop Hub/Restoration; Build/Content Pipeline/CI; Diagnostics; Debug/QA Console (stripped). Ads/IAP/analytics/consent/notifications are absent (N/A).
- **Save:** 3 local slots + global settings; atomic temp → verify → `.bak` previous → replace; CRC32 checksum; `saveVersion` with pure migration chain; ≤512 KB typical ≤40 KB; no PII; autosave at stage complete, seal checkpoint, Motes, unlocks, purchases, story/ending flags, settings, recall/quit; corrupt primary → backup → recovery dialog; newer-version save refused; no timers/clock-dependent systems.
- **Performance budgets (`ASM`):** 60 FPS target / 30 FPS floor on minimum PC (GTX 1050 / Ryzen 3 1200 / 8 GB) and Steam Deck 1280×800; ≤300 stage draw calls (≤250 Deck); memory ≤2.5 GB min PC / ≤2.8 GB Deck; texture ≤600 MB (≤550 Deck); audio ≤80 MB; build ≤3.5 GB; cold start ≤8 s PC/≤10 s Deck; stage load ≤3 s/≤4 s; Reset ≤0.8 s/≤1.0 s; GC ≤1 KB/frame; 30-minute soak stable.
- **Determinism:** custom 20 Hz fixed-tick domain, fixed-point positions, no RNG; `VAL-SIM-09` requires identical hashes across 100 runs × 2 seeds × 2 device classes; state hash FNV-1a (`PARAM-037`); Unity physics not used for puzzle outcomes.
- **Build/CI/rollback/debug:** semantic version; pipeline = validate package → validate stages → host replay → economy sim → EditMode → PlayMode smoke → Addressables → IL2CPP Windows build → debug scan → size check → artifact; Steam branches internal → beta → default; rollback prior build within 1 hour of P0; QA cheats (`unlock_all`, `give_dust`, `warp_stage`, `skip_stage`, `show_hitboxes`, `show_state_hash`, `dump_state`, `force_ending`, `set_time_scale`, `reset_save`) live only under `MW_DEV`/Editor and are stripped and scanned in release.

---

## 13. Accessibility and Localization (owner: `accessibility-localization.md`)

| Rule group | Key measurable commitments | Tests |
|---|---|---|
| `A11Y-01`, `02`, `10`, `11`, `16` | Text ≥4.5:1, large/essential ≥3:1; colour never only signal (Verb shapes/patterns, Affinity icons/patterns, reward rings + text); colourblind-safe palette toggle; High Contrast mode; targets ≥48 px; focus ring visible | `TC-A11Y-001/002/006/014/016` |
| `A11Y-03`, `04`, `13` | Whole game completable with sound off; Visual Sound Language; captions default On; 2-line text-first story; every SFX has a visual substitute | `TC-A11Y-003/004/011` |
| `A11Y-05`, `12` | Reduced Motion removes shake/nudge/hit-stop/slow-mo/parallax/particle travel/overshoot/turntable/typewriter/confetti/pulsing rings; replaces with static colour/outline/text; ≤3 flashes/s, no full-screen white flash | `TC-A11Y-005/010`, `TC-ANM-004` |
| `A11Y-06`–`09`, `14`–`18` | Text 100/125/150%; keyboard-only and gamepad-only full play; remap; hold-free Play and tap Reset; independent haptics; screen-reader labels/announcements; safe back/pause/focus loss; tutorial variants | `TC-A11Y-007/008/009/013/015/016/017/018`, `TC-UI-016/017/018` |
| `A11Y-19`, `20` | Safe pause/exit/checkpoint; English-only launch, every string keyed, 40% expansion, 140% pseudo-localisation, OFL fonts + fallbacks, plural/number hooks; no RTL claim | `TC-A11Y-012/017`, `TC-UI-018` |

**Settings defaults:** Master 80, Music 70, Instrument 85, SFX 80, UI 70, Voice 75, Ambience 55, Mono Off, Subtitles On, Captions On, Reduced Motion Off, High Contrast Off, Colourblind palette Off, Haptics On (gamepad), Text 100%, Assisted Aim On (Standard), Hold-free Play Off, Tutorial Prompts On (First time), Skip All Story Beats Off, Hint Offer On, Language English.

**Localization:** English `en` launch (`ASM-013`, `DEC-015`); keys `ui/...`, `level/...title`, `story/STB-###.a/.b`, `speaker/CH-..`, `hint/...`, `caption/...`; Fraunces + Atkinson Hyperlegible OFL; Latin Extended; no baked text except approved logo wordmark; future languages require full layout matrix.

---

## 14. QA, Playtests and Gate Status (owner: `test-notes.md`)

- **Tests:** **127** actual test cases across UI (18), Core (24), Simulation (8), Content (10), Economy (6), Save (6), Narrative (6), Animation (4), Audio (7), Accessibility (18), Performance (5), Asset (4), Release (4), Ethics (4), Playtests (3). Every requirement (`REQ-001`–`034`) has ≥1 linked test; all 127 are `Specified — runtime verification HOLD`.
- **Host checks actually run (design data only):** package validator **PASS 0 errors**; stage validator **PASS 10/10**; canonical host replay **COMPLETE 10/10**; economy simulator **PASS** (10,000 × 3, 0 negative/0 blocked); asset prompt coverage **PASS** (529 generated, 175 source-only, Missing 0). None replaces Unity runtime, device or playtest evidence.
- **Prototype (Gate 4):** 2-room greybox + bench, 5 target players, protocol/tasks/measures/thresholds in `test-notes.md` §6.2 and `TC-PT-001`; outcome **`HOLD — awaiting prototype test results`** (`OQ-004`).
- **Round 2 (M4):** 5–8 players incl ≥2 accessibility/low-skill testers; tutorial/mechanic/recovery/reward/session-end/sound-off/reduced-motion tasks; thresholds and fix-retest rule in §6.3 (`TC-PT-002`). Round 3/content round `TC-PT-003` measures stage durations vs `ASM` targets, session length, Thank You Test.
- **Device/resolution matrix:** minimum PC, recommended PC, Steam Deck 1280×800; keyboard+mouse, keyboard-only, gamepad, remapped, hold-free; 6 resolutions × 100/125/150% + 140% pseudo-loc; sound-off/reduced-motion/high-contrast/colourblind/Narrator passes.
- **12-case smoke list:** `TC-UI-001/002/003`, `TC-CORE-007/008/011/018/020/021`, `TC-SAVE-004`, `TC-A11Y-003`, `TC-ETH-002`.
- **Gate 6:** **`HOLD — verification pending`** (`OQ-014`) — no build, hardware, accessibility audit, legal sign-off or RC Ethics re-audit yet.

---

## 15. Release, Legal and Production (owner: `release-legal.md`)

- **Policy summary:** Steam Windows PC + Steam Deck Verified target; premium USD 19.99; no ads/IAP/accounts/telemetry/notifications/external services; no in-game age gate needed. `POL-001`–`POL-012` checked 2026-12-30, next review 2027-03-31 and at store-page, beta and launch; verify current platform policy.
- **MVP scope / cut list:** ship 14 story stages, both endings, 4 Living Voices, 16 part families, 6 studies, 42 Motes, 6 cosmetics, 4 presets, 4 Verbs/4 Affinities/29 objects, full accessibility and audio. Cut first if slipping: `X-06`, `X-05`, `X-04`, `X-02`, then `X-01`/`X-03`; cosmetics `COS-06`/`COS-05`. Never cut: story stages, endings, Voices, 16 parts, free hints, accessibility core, save safety.
- **Post-launch (not committed; `ASM-026`):** Update 1 weeks 1–4 stability/tuning; Update 2 weeks 5–8 optional free Echo Pack (2 studies reusing kits, no new Verb/Affinity, no paid progress); Update 3 weeks 9–12 accessibility/quality and optional localisation groundwork. No live events, daily rewards, limited offers, loot boxes, paid content or battle pass will be added.
- **DoD / RACI / milestones / budget:** feature, stage, screen, asset and build DoD in `release-legal.md` §2.3; 9 roles (producer/designer, tech lead, Unity dev/tools, art director/3D, 2D/UI, contract audio lead, QA shared, legal, accessibility reviewer); milestones M0 design complete (2026-12-30) → M1 prototype wks 1–3 → M2 vertical slice wks 4–10 → M3 system/content complete wks 11–28 → M4 content complete/beta wks 29–36 → M5 RC wks 37–42 → M6 launch week 44 target → 90-day post-launch; budget **USD 220k–300k** (`ASM-014`, `ASM-025`).
- **Store:** Steam only; 6 capsule/library masters (`AST-STORE-001`–`005`), logo (`006`), thumbnail (`007`), 6 real 1920×1080 screenshots (`008`–`013`), 15–30 s real-gameplay preview video (`014`); English short/long descriptions, tags, What's New template, no guaranteed retention/revenue/addiction claims; ESRB E / PEGI 7 target; IARC only if required; AI disclosure (`POL-005`).
- **Beta/90-day:** 3–4 week closed beta (10–20 players + 2 accessibility reviewers) + optional Steam demo/Next Fest; no in-game telemetry; feedback via moderated sessions/surveys/store conversion. 90-day plan with rollback to previous known-good Steam build within 1 hour for P0; review response ≤3 business days (`ASM`); no remote service/kill switch exists.
- **Legal/privacy/licences:** no personal data collected; data inventory row = local save/settings only; privacy notice outline, GDPR/COPPA/CCPA conservative stance in `POL-009`–`011`; children's rules (no data, ads, social, external links, purchases); licence register `LIC-001`–`011` (Unity packages, org repos, Fraunces, Atkinson Hyperlegible, commissioned audio/art, Python/Git tools not shipped, Steamworks, placeholders); AI provenance log; IP/trademark/character similarity search required before store page (`OQ-001`); support/incident process; sign-off table all pending at design baseline except this package. Legal, trademark, privacy notice, rating questionnaires, provenance and sign-off remain **HOLD**.

---

## 16. Ethics and Reward (owners: `ethics-audit.md`, `reward-map.md`)

- **Ethics audit:** **56 `ETH` rows, all PASS at design, 0 open FIX**; all 21 `EQ` questions covered; 5 absent-feature rows (`ETH-034`–`038`) record no daily/streaks, no ads, no rewarded continue, no notifications, no analytics/consent/accounts. No paid randomness, gambling look-alike, fake urgency/scarcity, pay-to-win, paywall, guilt/shame copy, in-play purchase prompt, manipulative notification or unconsented data. RC re-audit **HOLD** (`OQ-014`).
- **Thank You Test:** *"The player will be glad tomorrow that they played because the instruments they built were theirs, the rooms respected their thinking, the world visibly came back to life around them, and they could stop at a clean, saved ending without being hurried, shamed, or sold anything."* Also a playtest question (`TC-ETH-003`, `TC-PT-001`).
- **Colour combo (4 steps, ASM):**
  - Step 1 Spark — `#2A8C82`/`#7FE3D4`, 12 sparks + 1 ring, 260 ms, C5, `HAP-001`, `DM-005`.
  - Step 2 Rise — `#D9A441`/`#FFE08A`, 20 sparks + 2 rings, 360 ms, E5, `HAP-002`, `DM-007`.
  - Step 3 Strong — `#E07A5F`/`#FFC2A8`, 28 sparks + 3 rings + ribbon, 420 ms, G5, `HAP-003`, `DM-008`.
  - Step 4 Cadence — `#FFC857`/`#FFF6C7` with coral/teal prism, 40 sparks + star-burst, 520 ms, C6, `HAP-004`, `DM-009`; only for four distinct Verbs chained within 4.0 s.
  - Escalation then reset; shape/ring/text backups; reduced-motion static cards; no level 4–6 stacked back-to-back; 150–300 ms quiet dip before stage/region/voice/ending payoffs.
- **Reward map:** 30 rows covering Play tick, Breath refill, aim lock, dead echo, receiver activation, Mote, chain steps 2–4, Ensemble start/refresh/expire, Seal latch, object restoration, stage complete, region chord, Living Voice, workshop milestone, assembly, Test Phrase, Tune, cosmetic, hint, Rewind, Coda Lift/Reset, Study complete, finale confirm, ending, Encore and 3/3 Motes. Preview honesty: briefing shows exact Motes/first-clear dust; no fail-state near-miss exists; rewards never tied to payment or chance.

---

## 17. Asset Engine (owner: `asset-engine.md`)

- **Coverage:** **529 generated prompts** — 258 non-store visual assets (47 environment, 20 characters, 25 instrument parts, 27 objects, 18 VFX, 115 UI outputs, 6 ending tableaux) + 7 store generated + 12 animation flipbooks (`ANM-FX-001`–`012`) + 222 SFX variant files + 30 music stems; **175 source-only rows** (2 fonts, 6 real screenshots, 1 preview video, 8 haptic clips, 158 authored/procedural ANM clips); **Missing 0; prompt check failures 0**.
- **Format:** every visual prompt states subject/purpose, five style adjectives, palette hexes, composition/camera, exact size/format/frame grid, 2.5D look rules where UI/framed, exclusions and acceptance check; every audio prompt states type, moment/emotion, timbre/instruments, BPM/key where relevant, length, loop points, variants, pitch range/envelope, loudness/mix target and avoid list.
- **Negative prompts:** no existing IP characters, watermarks, signatures, gore, weapons, horror, gambling/urgency imagery, fake screenshots, off-palette neon, baked text (except approved logo wordmark `AST-UI-028`/`AST-STORE-006`).
- **Status:** prompt pack complete; asset production, actual import, silhouette review and final audio QA are **HOLD**.

---

## 18. Registers snapshot

| Register | Count / IDs | Key content |
|---|---|---|
| `registers/requirements.md` | 34 (`REQ-001`–`REQ-034`; P0 18, P1 16) | Every requirement atomic/measurable with acceptance, verification, linked tests; all `Specified — execution HOLD` |
| `registers/assumptions.md` | 30 (`ASM-001`–`ASM-030`) | Standard preset; PC/Deck; premium $19.99; 9+; 14+6 content; no fail; 2.5D; 1,200 configs; 20 Hz; two endings; no VO; English-only; team/budget; original score; free hints; economy totals; no telemetry; accessibility baseline; Windows/Deck budgets; and the other assumptions listed in the register. |
| `registers/decision-log.md` | 24 (`DEC-001`–`DEC-024`) | `001` Standard/one-go; `002` WaterWheelSite repo + nested path; `003` public; `004` premium no ads/IAP; `005` PC/Deck; `006` 2.5D definition; `007` instrument grammar; `008` 16-cell matrix; `009` no fail/combat/jump; `010` 14+6 scope; `011` sympathetic Aurel + two endings; `012` free crafting/Echo Dust sinks; `013` Coda slot/Perch; `014` accessibility; `015` English-only; `016` Unity 6 LTS/domain; `017` no telemetry; `018` no assistant attribution or branding; `019` modular instruments/audio layers; `020` 10 samples/prototype slice; `021` 60 skippable beats; `022` cosmetic workshop restorations; `023` free hints; `024` reuse baseline |
| `registers/open-questions.md` | 14 (`OQ-001`–`OQ-014`) | Title/IP, price, Deck performance, prototype results, economy pacing, team/budget, extra languages, voice-over, AI disclosure, rating, external accessibility review, composer rights, Echo Study scope, build verification; working defaults recorded |
| `registers/risk-register.md` | 20 (`RSK-001`–`RSK-020`) | Core fun, crafting-menu risk, instrument coherence, 3D clipping, determinism/soft-lock, tutorial overload, Ensemble fiddliness, story pacing, scope, performance, save, accessibility, music delivery, localisation, policy, IP, economy, scope creep, Echo Studies, discoverability |
| `registers/policy-register.md` | 12 (`POL-001`–`POL-012`) | Steam assets/page/Deck/refunds/AI disclosure; ESRB E; PEGI 7; IARC; GDPR; COPPA; CCPA/CPRA; WCAG 2.2 AA; checked 2026-12-30; next review 2027-03-31; source URLs recorded |
| `ethics-audit.md` | 56 `ETH` rows; 21/21 EQ | All PASS at design; 0 open FIX; RC re-audit HOLD |
| `reward-map.md` | 30 `DM` rows; 4 colour steps | Timings, levels 1–6, needs/evidence, reduced-motion, colour-step column |
| `test-notes.md` | 127 `TC`; 12 smoke cases | All requirements linked; playtests and Gate 4/6 HOLD |
| `registers/id-registry.md` | 1,305 IDs | Every package ID by prefix with owning file; placeholder patterns excluded |
| `registers/traceability.csv` | 161 rows | 34 requirement anchors + 127 test rows, template columns, `Specified — runtime verification HOLD` |

**Traceability structure:** each row links `entity_type, entity_id, requirement_id, design_id, system_id, component_id, asset_or_data_id, test_id, status, evidence` (template `templates/traceability-template.csv`). Example test row for `TC-CORE-022`: requirements `REQ-007; REQ-010`, design `MECH-010; MECH-011; LVL-04-02`, systems `SYS-003; SYS-004`, components `GAME-001; GAME-005`, assets/data `PARAM-021; PARAM-022; OBJ-029; LVL-03-03; LVL-04-02`, test `TC-CORE-022`, status `Specified - runtime verification HOLD`. Every requirement anchor carries all its test IDs. `tools/validate_package.py` verifies coverage and ID resolution.

---

## 19. Traceability and coverage summary

| Layer | Evidence |
|---|---|
| Requirements → tests | 34/34 requirements have ≥1 test; 127 tests total; no unknown REQ/TC references (validator PASS) |
| Requirements → design/system/component/asset-data | `registers/traceability.csv` 161 rows; `REQ_META` in `tools/build_registers.py`; every REQ has design IDs, `SYS` IDs, component IDs and asset/data IDs |
| Content → data → replay | 10/10 `music-stage/1` JSON validate; 10/10 canonical host replays reach COMPLETE; 14 story + 6 study map complete in `levels.md` |
| Story → stage/screen/audio | 60/60 STB beats mapped; 10/10 cast in narrative and animation/audio tables; 4/4 mystery boxes planted/recalled/answered |
| Assets → prompts → register | 258 non-store + 7 store visuals, 12 FX sheets, 222 SFX variants, 30 music stems = 529 prompts; 175 source-only; 274 register rows; 0 missing |
| Accessibility → tests | `A11Y-01`–`20` each with acceptance and test IDs; sound-off/reduced-motion/colourblind/150%/keyboard/gamepad/Narrator specified |
| Ethics → tests | 21/21 EQ covered; 56 rows; `TC-ETH-001`–`004`; RC re-audit pending |
| Host validation | `tools/validation_result.txt`: package validator PASS 0 errors; stage validator 10/10; host replay 10/10; economy sim PASS; prompt coverage PASS |
| Runtime/device/playtest | **HOLD** — no Unity build exists; `OQ-004`, `OQ-014` |

---

## 20. Final self-check

| Check | Result |
|---|---|
| Output root defaulted/nested safely; no other game's package overwritten; repo created under accessible WaterWheel org | **PASS** — `C:\Work\Game-dev\music-workshop\.docs\gameplan\`; `WaterWheelSite/music-workshop`; literal `waterwheel` inaccessible → `DEC-002` |
| Gates completed in ≤3 checkpoints / one-go mode without `"continue"` waits | **PASS** — Checkpoints 1–3 in one run; Gate 4/6 honestly HOLD with protocols/next actions |
| Every Deliverable Manifest item `Written` or `N/A — reason` | **PASS** — 30/30 rows; 4 N/A files intentionally absent |
| Every linked skill file exists; every active module has a file; no rule duplicated across files | **PASS at design review** — 19 active module files + registers + data + tools exist; owning files referenced |
| All registers current; traceability meets Standard; Ethics Audit no open FIX | **PASS at design** — requirements 34, traceability 161, ASM 30, DEC 24, OQ 14, RSK 20, POL 12, ETH 56 PASS, 0 FIX; runtime HOLD |
| `GAME-DESIGN.md` is the complete current master document | **PASS** — this file rebuilt at handoff |
| `asset-engine.md` exists for every preset with zero missing prompts | **PASS** — 529 generated/175 source-only; Missing 0; Prompt failures 0 |
| Host design-data checks | **PASS** — package validator 0 errors; stage validator 10/10; replay 10/10; economy sim PASS |
| Prototype test (Gate 4) | **HOLD — awaiting prototype test results** (`OQ-004`); no PASS fabricated |
| Release readiness (Gate 6) | **HOLD — verification pending** (`OQ-014`); no build, hardware, external accessibility, legal, rating or RC ethics sign-off claimed |
| Final handoff includes path, folder tree, open item counts, next actions with owners | **PASS** — see `PROGRESS.md` and final chat handoff |
| No assistant branding in commits, PRs or repo files | **PASS** — commit with user's git identity only; no attribution trailer or generated-by footer |

**Honest limitations:** all 127 test cases remain unexecuted in Unity; prototype/Round 2 playtests have not run; performance, Steam Deck verification, accessibility audits, legal/trademark/privacy/rating sign-off, asset/audio production, 30-minute soak and release-candidate Ethics re-audit are pending. The host validator/replay check design-data integrity only. This package is ready for production start and Gate 4 execution, not for release.
