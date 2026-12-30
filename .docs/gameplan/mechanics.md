# Mechanics and Interaction — Music Workshop: The Symphony of a Silent World

Owner of player action, rules, controls, objects, state transitions, tutorial, hints and recovery. Exact formulas and tick order live in `simulation.md`. Feedback timings live in `references/game-feel-and-reward.md` and `reward-map.md`.

## 1. Core loop and play layers

**Core loop:** Explore → read signature plaques → decide whether the current Satchel can answer them → recall to the workshop if needed → assemble / tune / equip three Melody instruments plus, from `LVL-03-02` onward, one Coda-slot instrument → aim and play → a matching Verb + Affinity wakes the receiver → watch the world respond → chain forces to latch Chord Seals → reach the Chord Crown → Movement Complete.

| Layer | Time scale | Goal | Core action | Feedback / reward | Needs served | Psych rationale and evidence strength |
|---|---|---|---|---|---|---|
| Micro | 0.1–3 s | Make a sound that lands | Aim, tap/hold Play, switch instrument | Instrument phrase, ripple/ribbon/ring, receiver flash and movement, Breath pip update | Competence, sensory delight | Immediate causal feedback supports learning and agency (Self-determination, Research; feedback loop, Heuristic). |
| Level / round | 8–20 min | Solve the stage's chain and reach the Chord Crown | Read locks, choose order, combine 2–4 forces, manage Ensemble windows | Lock chimes, Chord Seal latch, world state change, Echo Mote collectible | Competence, curiosity | Fair "aha" and clear cause-effect support flow (Heuristic); closure supports peak-end (Heuristic). |
| Session | 25–40 min | Complete 1–2 stages and a workshop visit | Craft/tune, explore, read story beats, stop at results | Movement Complete summary, autosave, next preview | Autonomy, relatedness | Clean stopping point with visible progress (Limited/Heuristic: closure). |
| Daily | 1 day | N/A — no daily loop, streaks, energy or timed rewards exist (`DEC-004`, `DEC-017`). | N/A | N/A | N/A | N/A — the game is a finite premium story adventure. |
| Long-term | 6–8 hours (main path) | Complete the story and the workshop | Unlock all 16 parts, craft a personal Vault, restore regions, choose an ending | Region Chord milestones, Living Voices, Workshop restoration, ending | Autonomy, relatedness, completion | Ownership through visible, self-made objects (Heuristic); narrative transportation (Heuristic). |

**Second-by-second loop (P1–P3):** 0.0 s read target; 0.1 s raise instrument; 0.15 s aim assist snaps to a matching receiver; 0.2 s Play starts (≤100 ms visible response); 0.4–1.0 s receiver activates; 0.8–2.0 s world object moves/unfolds; 2.0–5.0 s chain next force or reposition.

**Minute-by-minute loop:** enter panel → scan signature plaques (Verb icon + Affinity icon + pattern) → test or plan a sequence → play force A → run/walk to the next Play Pad → play force B inside the window → latch a Chord Seal → proceed through the opened path.

**Session loop:** choose stage on map → read pre-stage briefing and suggested loadout → recall to workshop if a required Body + Material is missing → craft/tune/equip → complete stage → Movement Complete (autosave) → workshop/story beat → stop or next stage.

**Natural stopping point:** `SCR-COMPLETE-01` after every stage; `SCR-COMPLETE-02` after every Region Chord; the workshop hub and World Map are also safe save points.

## 2. Controls

The game targets Windows PC and Steam Deck; touch input is not supported at launch (`ASM-002`). Every action has a keyboard+mouse mapping, a keyboard-only path, and a gamepad mapping. **Assisted Aim** (default ON) softly biases toward the nearest matching receiver within the current instrument's reach + 1.0 u, so a keyboard-only player can play without a mouse and gamepad aiming is forgiving; Free Aim can be selected in Settings. Hold-free Play toggle is available for every hold action.

| Control ID | Action | Touch input | Mouse / keyboard / controller equivalent | Tolerance | Feedback | Edge case |
|---|---|---|---|---|---|---|
| `CTRL-01` | Move Melody left/right | N/A — PC/Steam Deck only | A/D or Left/Right; gamepad left stick X | 4.2 u/s; 0.15 s acceleration; 0.12 u ground snap | Footstep loop, clockwork sway, dust puff | Both directions at once → zero; near ladder → snap when vertical input held. |
| `CTRL-02` | Climb ladder/vine | N/A — PC/Steam Deck only | W/S or Up/Down; gamepad left stick Y | 2.8 u/s; ladder top/bottom snap 0.25 u | Ratchet tick per 0.5 u | Moving away at ladder top steps onto platform; leaving ladder mid-way falls gently to Coda Lift. |
| `CTRL-03` | Aim | N/A — PC/Steam Deck only | Mouse position; keyboard-only uses Assisted Aim + Shift+A/D fine rotate (±60°); gamepad right stick or facing direction | Assisted snap cone ±25° toward matching receiver within reach + 1.0 u; dead zone 0.2 | Aim arc shows Verb colour, shape and Affinity pattern | No valid target → aim follows facing; target behind a Wave Wall → no snap. |
| `CTRL-04` | Play instrument (hold for Gust/Resonance/Bloom; tap for Pulse) | N/A — PC/Steam Deck only | Hold LMB or Space; gamepad RT (toggle alternative LMB/Space press or RT click via Settings) | Costs 1 Breath; channel 0.35–2.5 s (Tuner 3.0 s); Pulse cooldown 0.5 s | Instrument phrase, verb ribbon/ring, Breath pip spend, ≥100 ms visual onset | Breath 0 → soft empty-pip click, auto-regenerates; holding during switch cancels and does not refund; rapid taps cap at Breath. |
| `CTRL-05` | Switch active instrument (1, 2, 3) | N/A — PC/Steam Deck only | 1/2/3 or Tab cycle; gamepad LB/RB cycle, D-pad Left/Right direct | 0.12 s swap animation; cancels current channel; no Breath cost | Case-open timbre, HUD card slide, aim reticle change | Switching to empty slot → soft error tick; switching mid-channel ends channel without new cost. |
| `CTRL-06` | Interact (plaques, NPC, Crown, Coda Perch, collect Mote) | N/A — PC/Steam Deck only | E or F; gamepad X | 1.2 u radius; 0.15 s hold-to-read optional in Settings | Hand/eye flicker, dialogue tick, object response | Rapid tap debounced 300 ms; cannot interact through a Wave Wall. |
| `CTRL-07` | Request Coda Nudge (hint) | N/A — PC/Steam Deck only | H; gamepad Y | Opens `SCR-PLAY-04`; hint tiers cycle Nudge → Point → Plan | Coda chirp, journal-style card, optional highlight ring | Never pauses an Ensemble timer? Opening the hint panel pauses the domain tick and shows "paused while reading". |
| `CTRL-08` | Rewind 5 seconds | N/A — PC/Steam Deck only | R; gamepad D-pad Down | Restores nearest snapshot 5 s ± 0.25 s old; instant | Reverse-clock whirr, ribbon rewind visual (reduced-motion: static fade) | If fewer than 5 s elapsed, restores stage start; cannot rewind during dialogue or results; does not affect saved progress. |
| `CTRL-09` | Reset Room | N/A — PC/Steam Deck only | T; gamepad hold D-pad Up 0.6 s | Restores the initial room snapshot and clears all local dynamics; Melody returns to the panel entry | 0.4 s settle, soft reset chime | Hold progress ring; release early cancels; a confirm is shown only if a Chord Seal was latched since the last checkpoint (it is not, because each latch checkpoints). |
| `CTRL-10` | Pause / resume | N/A — PC/Steam Deck only | Esc; gamepad Start | Opens `SCR-PLAY-02`; pauses domain tick and audio (ducked) | Pause tick, music duck 6 dB | Auto-pauses on focus loss; resume returns focus to active instrument card. |
| `CTRL-11` | Journal overlay (Echo Letters, Voices, controls) | N/A — PC/Steam Deck only | J; gamepad View/Back | Opens `SCR-PLAY-05`; pauses domain tick | Paper flutter, page turn | Does not pause music, ducks 6 dB instead. |
| `CTRL-12` | Craft / assemble / equip (UI) | N/A — PC/Steam Deck only | Mouse click; keyboard Tab/arrows, Enter/Space; gamepad D-pad/stick, A, B | 300 ms confirm debounce; 48 px minimum targets; drag optional with click-to-assign alternative | Part snaps into socket, preview rotates, Test Phrase plays | Vault full → Assemble disabled with "Dismantle an instrument to make room"; invalid part → no state change. |
| `CTRL-13` | UI navigate / confirm / back | N/A — PC/Steam Deck only | Arrows/WASD, Tab, Enter/Space, Esc; gamepad D-pad/stick, A confirm, B back | Visible focus ring; focus never trapped; back closes top popup first | Focus tick, confirm tone, back whoosh | Rapid confirm debounced 300 ms; Esc in gameplay opens Pause and never discards progress instantly. |
| `CTRL-14` | Toggle hold-free play mode | N/A — PC/Steam Deck only | Settings → Controls; keyboard shortcut Ctrl+H is not bound | Toggle ON = press once to start channel, press again to stop; Pulse unchanged | Toggle tick, HUD shows "Channel: toggle" | Mode is saved per profile; visuals and timing unchanged. |

Input is mapped to **intents** (`Move`, `Climb`, `Aim`, `PlayStart`, `PlayEnd`, `SwitchSlot(1–3)`, `CycleSlot`, `Interact`, `Hint`, `Rewind`, `Reset`, `Pause`, `Journal`) in `SYS-001`; gameplay code never reads raw keys or buttons.

## 3. Rules

### 3.1 Objective, win, fail and partial success

- **Stage objective:** latch every required **Chord Seal** in the stage, then walk into the opened **Chord Crown** (or interact with the named Crown object such as the Maypole Bell) to complete the stage. Every stage has 1–3 Chord Seals and one Crown (`LVL-*`).
- **Win condition (exact):** `all(seal.latched for seal in stage.required_seals) == true` AND `Melody.within(crown.interact_radius)` AND Interact/Crown overlap for 0.25 s. The stage then transitions to `COMPLETE` and opens `SCR-COMPLETE-01`.
- **Fail condition:** **none** (`ASM-007`, `ASM-018`). There is no lose state, no health, no timer, no enemy, no fall damage and no fail screen.
- **Partial success:** an individual Chord Seal can be latched while other seals remain open; the stage keeps that progress and autosaves a checkpoint at each latch. An Echo Mote is optional and never blocks a seal or completion.
- **Star thresholds:** N/A — there is no 1–3 star score. Every stage carries **3 optional Echo Motes** (0–3 collected); each is worth 10 Echo Dust once and has no effect on completion or ending. Boundary test values: 0/3, 1/3, 2/3, 3/3 all complete the stage identically; only the `echo_motes` count and first-time dust grant differ.
- **No time limit:** no stage timer; the only timed rules are local channel durations, receiver lingers/latches and Ensemble windows, all displayed.

### 3.2 Instrument assembly (MECH-001)

An instrument design has five fields: `Body`, `Core`, `Material`, `Accent` (may be `none`) and `Tuning` (0–4). The **name** is generated as `"<Material> <Core> <Body>"` plus `" with <Accent>"` when an accent is fitted, for example `"Whistlewood Reed Flute"`, `"Brass Hammer Drum with Amplifier"`; the player may rename any design to 1–24 characters. Names are display strings, not keys.

| Tier | Component ID | Name | Verb / Affinity / effect | Unlock |
|---|---|---|---|---|
| Body | `BODY-FLUTE` | Breeze Flute | **Gust**; forward cone, sustained | Start |
| Body | `BODY-VIOLIN` | Resonance Violin | **Resonance**; forward beam/fan, sustained | Start of `LVL-02-02` |
| Body | `BODY-DRUM` | Heartbeat Drum | **Pulse**; radial ring or directional wave, instant | Start of `LVL-02-01` |
| Body | `BODY-PIANO` | Memory Piano | **Bloom**; radial/fan aura, sustained | Start of `LVL-01-03` |
| Core | `CORE-REED` | Reed Core | Flute; balanced cone: reach ×1.00, half-angle ×1.00, potency ×1.00 | Start |
| Core | `CORE-BELLOWS` | Bellows Core | Flute; wide short cone: reach ×0.85, half-angle ×1.40, potency ×1.25 | Clear `LVL-01-02` |
| Core | `CORE-OCARINA` | Ocarina Core | Flute; long narrow cone: reach ×1.25, half-angle ×0.60, potency ×0.85 | Clear `LVL-01-02` |
| Core | `CORE-CHIME` | Chime Core | Piano; balanced radial aura: radius ×1.00 | Start of `LVL-01-03` |
| Core | `CORE-ARPEGGIO` | Arpeggio Core | Piano; forward fan: reach 7.5 u, half-angle 22° | Clear `LVL-01-03` |
| Core | `CORE-DULCIMER` | Dulcimer Core | Piano; placed aura 4.0 u ahead, radius 5.0 u | Clear `LVL-01-04` |
| Core | `CORE-MEMBRANE` | Membrane Core | Drum; balanced radial ring: radius ×1.00, impulse ×1.00 | Start of `LVL-02-01` |
| Core | `CORE-HAMMER` | Hammer Core | Drum; directional wave 7.0 u, half-angle 20°, impulse ×1.15 | Clear `LVL-02-01` |
| Core | `CORE-KETTLE` | Kettle Core | Drum; wide radial ring: radius ×1.30, impulse ×0.90 | Clear `LVL-02-01` |
| Core | `CORE-BOW` | Bow Core | Violin; balanced beam: reach ×1.00, half-angle ×1.00 | Start of `LVL-02-02` |
| Core | `CORE-SPINET` | Spinet Core | Violin; short wide fan: reach ×0.70, half-angle ×2.10 | Clear `LVL-02-02` |
| Core | `CORE-AEOLIAN` | Aeolian Core | Violin; long narrow beam: reach ×1.25, half-angle ×0.65, potency ×0.90 | Clear `LVL-02-02` |
| Material | `MAT-WOOD` | Whistlewood | Affinity **Verdant** | Start |
| Material | `MAT-QUARTZ` | Lumen Quartz | Affinity **Memory** | Start of `LVL-01-03` |
| Material | `MAT-BRASS` | Brass | Affinity **Clockwork** | Start of `LVL-02-01` |
| Material | `MAT-VELVET` | Velvet Reed | Affinity **Heart** | Clear `LVL-02-02` |
| Accent | `ACC-AMPLIFIER` | Amplifier | Reach ×1.15 | Clear `LVL-01-02` |
| Accent | `ACC-SUSTAINER` | Sustainer | Linger, latch and restored duration ×1.30 | Clear `LVL-01-03` |
| Accent | `ACC-TUNER` | Tuner | Channel maximum ×1.20; Breath regeneration interval ×0.80 | Clear `LVL-01-04` |
| Accent | `ACC-FOCUSER` | Focuser | Potency ×1.20; reach and area ×0.90 | Clear `LVL-02-03` |
| Tuning | `TUNE-0..4` | Tuning key | Five pentatonic keys; pitch and name only; no stat effect | First five keys available from start |
| Tune tier | `TIER-0..3` | Instrument Tune | Reach ×1.06 per tier (Tier I–III, maximum ×1.18); costs Echo Dust, reset refunds fully | Tier I after `LVL-01-02`; II after `LVL-02-02`; III after `LVL-03-03` |

Crafting, dismantling, equipping, swapping parts and retuning an instrument are **free**; a design may be saved to the Vault (24 slots) or assigned to one of three **Melody Satchel slots**. After `LVL-03-02` is cleared, a fourth **Coda slot** is unlocked: the instrument placed there is carried and played by Coda at Coda Perches, not by Melody (`mechanics.md` §3.5). Dismantling returns any Tune-tier Echo Dust in full. The Vault always keeps at least the starter Practice Flute.

**Base Body stats** (before Core, Accent, Tune):

| Body | Verb | Delivery shape | Base reach / radius | Base half-angle | Contact time | Channel max | Potency | Linger / latch / restored |
|---|---|---|---|---|---|---|---|---|
| Breeze Flute | Gust | Forward cone, sustained | 7.0 u | 17° | 0.60 s | 2.5 s | Push acceleration 8.0 u/s² | 2.0 s after channel; latched objects stay latched |
| Resonance Violin | Resonance | Forward beam/fan, sustained | 9.0 u | 12° | 0.50 s | 2.5 s | 1.0 attunement | 6.0 s for structures/bridges/shells; 2.4 s for reveal-only receivers |
| Heartbeat Drum | Pulse | Expanding ring from Melody (or directional fan for Hammer) | 5.5 u | 360° (radial) | Instant on wave contact | N/A | Impulse 6.0 u/s; ring speed 14 u/s | Latch 8.0 s; Pressure Plates latch permanently |
| Memory Piano | Bloom | Radial aura (or fan/placed aura for its cores) | 6.5 u | 360° (radial) | 0.40 s | 2.5 s | 1.0 restoration | Restored state 12.0 s after last matching contact |

**Solvability invariant:** every receiver's centre is within **5.0 u** of its designated Play Pad with an unobstructed line. The shortest possible reach is Bellows (5.95 u) × Focuser (0.90) = **5.355 u**, so every Core and Accent combination for the correct Body can activate every lock of its Verb; Cores and Accents change comfort, range, arc and style, never whether a lock is solvable. The stage validator enforces this invariant plus an opaque-line check (`levels.md` §5, `simulation.md` §7).

### 3.3 Playing an instrument and Breath (MECH-002)

- **Breath:** maximum **3 notes**, starting at 3 at stage start and at each checkpoint resume. A Play costs 1 note (instant Pulse or channel start). After 0.5 s without playing, Breath regenerates at 1 note per 0.8 s (Tuner: 0.4 s idle, 1 note per 0.64 s). Breath never goes below 0; at 0 a Play input produces a soft empty-pip click and the HUD shows a small refill ring. There is no failure or punishment for waiting.
- **Hold Verbs (Gust, Resonance, Bloom):** holding Play channels for a minimum of 0.35 s and a maximum of 2.5 s (Tuner 3.0 s); releasing ends the channel early. The Breath note is spent at channel start and is not refunded by an early release. A tap of at least 0.1 s starts the minimum 0.35 s channel, so short taps are forgiving. A new Play while channeling is ignored (no extra Breath spent).
- **Pulse (Drum):** one press sends one expanding ring (or Hammer fan) and costs 1 note; cooldown 0.5 s. Holding does not repeat; each deliberate press is one beat.
- **Breath Bloom (OBJ-024):** any Play whose active field touches a Breath Bloom restores Breath to 3 once per Bloom per 3.0 s; this is a convenience, not a requirement.
- **Facing and aim:** Melody faces the aim direction while playing and for 0.4 s afterward; horizontal movement cancels a channel with no refund. On ladders, Play is disabled with a soft "not while climbing" tick and no Breath cost.
- **Empty Breath is never a dead end:** regeneration always resumes, Breath Blooms refill, and Reset Room restores full Breath.

### 3.4 Sound fields, signature matching and receivers (MECH-003–MECH-008)

A **Play** emits a `SoundEvent` with `verb`, `affinity`, `shape`, `origin`, `direction`, `reach`, `halfAngle`, `potency` and `source`. The domain resolves it against receivers as specified in `simulation.md` §4.

1. **Verb shape:** Gust = cone from Melody in aim direction; Resonance = fan/beam from Melody; Pulse = expanding ring/fan that strikes each receiver once; Bloom = aura/fan or placed aura. Wave Walls (`OBJ-028`) block sound line-of-sight for cones, beams, fans and rings.
2. **Contact:** sustained Verbs activate a matching receiver after `contactTime` of continuous matching contact (Gust 0.60 s, Resonance 0.50 s, Bloom 0.40 s); Pulse activates on the tick its wavefront reaches the receiver. A receiver requires **both** the correct Verb and the correct Affinity.
3. **Mismatch ("dead echo"):** a SoundEvent that reaches a receiver with the wrong Verb or wrong Affinity produces a small grey ripple, a soft muted thud, and the HUD briefly shows the two required sigils side by side with the player's sigils, without changing the receiver. No Breath is refunded. This is readable feedback, never a fail state.
4. **Linger and latch:** sustained receivers stay active while contact continues and for their linger time after contact ends; bridge/structure receivers linger **6.0 s** and bloom-restored objects **12.0 s**; pulse receivers latch **8.0 s** (Pressure Plates permanently) unless the stage data overrides within the allowed 6–12 s range for story finales. The exact override is shown in the plaque's "Resonance" line and by the countdown ring.
5. **Refresh:** every new matching contact resets the receiver's linger/latch timer to full. Ensemble Locks use the same rule: a successful hit on any lock in the group resets the shared window timer for the whole group (see §3.5).
6. **Signature plaque (`OBJ-003`):** every receiver displays a three-part plaque on approach and in the pre-stage briefing: Verb icon (Gust spiral, Resonance tuning fork, Pulse rings, Bloom flower), Affinity icon (Verdant leaf, Clockwork gear, Memory quartz, Heart knot), and a distinct pattern (dots, chevrons, waves, diamonds) so nothing relies on colour alone. A small instrument-matching hint shows whether the current Satchel contains a matching Body + Material.
7. **All 16 Verb × Affinity responses** are listed in §3.6. Every canonical object has idle, contact/activating and active states with distinct animation and sound.

### 3.5 Ensemble Locks and Coda Perch (MECH-010–MECH-011)

- **Ensemble Lock:** a group of 2–4 receivers linked to one Chord Seal. All group receivers must be active at the same time. The group has a `window` value: **6.0 s** by default, **10.0 s** for `LVL-02-04` and `LVL-03-03`, **12.0 s** for `LVL-04-02` and the finales. The window countdown starts when the first receiver in the group becomes active; every new successful activation in the group resets the shared remaining time to the full window. If it reaches zero before all are active, any non-latched group receivers turn off and the group resets with a soft descending two-note cue and a visible ring collapse (no punishment, no Breath loss, no progress loss). Once all are active, the linked Chord Seal latches permanently and the group locks lit.
- **Coda slot and Coda Perch (`OBJ-029`, from `LVL-03-03`):** on clearing `LVL-03-02`, the Satchel screen gains a fourth **Coda slot** in addition to Melody's three slots. A design placed in the Coda slot is carried by Coda and cannot be played by Melody; swapping the Coda slot is free at the workshop and in any pre-stage loadout. At a marked **Coda Perch**, Interact activates the Perch: Coda plays its Coda-slot instrument from the Perch's fixed anchor point for up to **12.0 s**. A sustained Verb creates the instrument's field in the Perch's fixed direction (cone/fan) or around the Perch (aura), refreshing matching receivers every 0.25 s at the normal contact threshold; a Pulse instrument emits one pulse every **2.0 s** (latch refreshed). After the 12.0 s duration, the Perch enters a **2.0 s cooldown** before it can be activated again. Because the Coda-slot instrument sits outside Melody's three slots, a pre-stage loadout of three Melody designs plus one Coda-slot design covers the four signatures of `LVL-04-02` and `LVL-04-03`. Coda Perch freezes while paused and resets on Room Reset. It is introduced with a safe practice beat at the start of `LVL-03-03` and required in `LVL-04-02` and `LVL-04-03`.
- **Why this is fair:** Coda Perch is optional for non-finale stages and its timer, Verb and Affinity are shown on the HUD as a fourth card. No stage hides which instrument Coda is expected to carry; hints name it in Tier 2/3. A player who forgot to fill the Coda slot sees "Coda slot empty — recall to the workshop" on the Perch prompt and in Tier 2 hints; no stage soft-locks because recall is always free.

### 3.6 Resonance Matrix — the 16 canonical responses

| Verb \ Affinity | Verdant (Whistlewood) | Clockwork (Brass) | Memory (Lumen Quartz) | Heart (Velvet Reed) |
|---|---|---|---|---|
| **Gust** | `OBJ-007` Sleepbell wakes and unfolds a leaf platform; `OBJ-008` Glider Kite rides its rail to a latched stop. | `OBJ-009` Pinwheel Winch turns and latches a gate or lift. | `OBJ-010` Echo Fog parts, revealing and unblocking the path behind it. | `OBJ-011` Heart Banner lifts and holds open a Sunheart Gate. |
| **Resonance** | `OBJ-012` Seedpod Bridge knits across a gap. | `OBJ-013` Spectral Scaffold becomes solid ghost-iron. | `OBJ-014` Memory Bridge reveals and holds a forgotten span. | `OBJ-015` Listening Shell opens and plays a stored voice clue. |
| **Pulse** | `OBJ-016` Hollow Log rolls to become a walkable bridge or strikes a plate. | `OBJ-017` Ore Cube slides 1.5 u; ring strikes Gong Locks and pressure plates. | `OBJ-018` Memory Bell rings, toggling its linked gate or lift. | `OBJ-019` Courage Drum gives one steady beat that opens a courage gate. |
| **Bloom** | `OBJ-020` Garden Bloom unfolds a petal platform over thorns. | `OBJ-021` Ghost Gear turns temporarily, restoring a machine. | `OBJ-022` Forgotten Place returns (stage, stairs, room) for 12 s. | `OBJ-023` Cherished Keepsake restores a treasured object, memory and path. |

`OBJ-024` Breath Bloom is neutral and refills Breath when touched by any Play. `OBJ-004` Echo Lock is the generic receiver that links to any of the 17 objects or to a door; `OBJ-005` Chord Seal latches when its linked locks are satisfied; `OBJ-006` Chord Crown ends the stage when reached.

### 3.7 Objects, obstacles, collectibles and power-ups

All objects are kinematic domain objects on the X–Y plane; there are no Rigidbodies or power-up consumables. "Physics values" are domain values owned by `simulation.md`; animation and sound IDs are defined in `animation-audio.md` (idle/enter `ANM-GP-0NN`, active/response `ANM-GP-1NN`; sound `SFX-GP-0NN`, where `NN` is the object number).

| Object ID | Name | Category | First level | Behaviour and states | Physics / domain values | Counter-play / limit | Psych rationale | Animation / sound IDs |
|---|---|---|---|---|---|---|---|---|
| `OBJ-001` | Melody | Player avatar | `LVL-01-01` | Idle, walk, climb, aim, play per Body, interact, celebrate, perch-call | Walk 4.2 u/s; climb 2.8 u/s; radius 0.30 u; no jump | Cannot fall out; Coda Lift | Competence/ownership | `ANM-CH-001..010`; `SFX-CH-001..006` |
| `OBJ-002` | Coda | Companion | `LVL-01-01` | Idle hover, follow, hint, voice sensor, lift, perch hold | Follows at 1.8 u; hint on request; Perch 12 s | Never blocks; no damage | Relatedness, guidance | `ANM-CH-011..016`; `SFX-CH-007..010` |
| `OBJ-003` | Sound Signature Plaque | Readable | `LVL-01-01` | Idle, open, matched/unmatched state | 1.2 u interact radius | None | Competence/readability | `ANM-GP-003` / `ANM-GP-103`; `SFX-GP-003` |
| `OBJ-004` | Echo Lock | Receiver | `LVL-01-01` | Idle, contacting, active, expired | Contact/linger per Body; linked to object or gate | Wrong key → dead echo | Insight, fairness | `ANM-GP-004` / `ANM-GP-104`; `SFX-GP-004` |
| `OBJ-005` | Chord Seal | Progress anchor | `LVL-01-01` | Idle, charging, latched | Latched when all linked locks active simultaneously; permanent per attempt | None | Completion, closure | `ANM-GP-005` / `ANM-GP-105`; `SFX-GP-005` |
| `OBJ-006` | Chord Crown | Stage exit / complete | `LVL-01-01` | Dormant, awake, complete | Interact 0.25 s inside 1.2 u radius after all seals latched | Locked before seals | Closure | `ANM-GP-006` / `ANM-GP-106`; `SFX-GP-006` |
| `OBJ-007` | Sleepbell | Gust × Verdant | `LVL-01-01` | Closed, unfolding, open platform, Reset restores | Unfolds over 0.6 s to a 2.0 u walkable platform; latches | Needs 0.60 s contact; play pad within 5.0 u | Delight, causality | `ANM-GP-007` / `ANM-GP-107`; `SFX-GP-007` |
| `OBJ-008` | Glider Kite | Gust × Verdant | `LVL-01-02` | Idle, lifted on vertical rail, latched top, lowered on Reset | Rail length 3.0 u; rises at 2.0 u/s after 0.6 s contact; latches at top | Cone must cover it; Obstacles may block | Spatial reasoning | `ANM-GP-008` / `ANM-GP-108`; `SFX-GP-008` |
| `OBJ-009` | Pinwheel Winch | Gust × Clockwork | `LVL-01-03` | Idle, spinning, latched open | Spins over 0.6 s contact; linked gate opens in 0.5 s; permanent | No reverse until Reset | Machine-building fantasy | `ANM-GP-009` / `ANM-GP-109`; `SFX-GP-009` |
| `OBJ-010` | Echo Fog | Gust × Memory | `LVL-03-01` | Opaque veil, parting, parted, returns | Blocks sound/vision while present; parted while channeled + 2.0 s linger | World objects behind hidden; re-closes | Discovery | `ANM-GP-010` / `ANM-GP-110`; `SFX-GP-010` |
| `OBJ-011` | Heart Banner | Gust × Heart | `LVL-03-02` | Furled, lifting, flying, furled | Active while channeled + 2.0 s; linked Heart Gate stays open while active | Must be refreshed inside Ensemble windows | Emotional resonance | `ANM-GP-011` / `ANM-GP-111`; `SFX-GP-011` |
| `OBJ-012` | Seedpod Bridge | Resonance × Verdant | `LVL-03-01` | Dormant, knitting, bridge, dormant after linger | Active 6.0 s after last contact; walkable 4.0 u span | Needs 0.50 s contact | Growth metaphor | `ANM-GP-012` / `ANM-GP-112`; `SFX-GP-012` |
| `OBJ-013` | Spectral Scaffold | Resonance × Clockwork | `LVL-02-02` | Invisible, appearing, solid, dissolving | Solid 6.0 s after last contact; walkable/blocking | Only visible while active | Insight, "hidden made real" | `ANM-GP-013` / `ANM-GP-113`; `SFX-GP-013` |
| `OBJ-014` | Memory Bridge | Resonance × Memory | `LVL-02-02` | Hidden, revealed, solid, dissolving | Solid 6.0 s after last contact; walkable 4.0 u span | Reveal only via Resonance × Memory | Wonder, memory | `ANM-GP-014` / `ANM-GP-114`; `SFX-GP-014` |
| `OBJ-015` | Listening Shell | Resonance × Heart | `LVL-03-03` | Closed, opening, open, closing | Opens after 0.50 s contact; stays open 6.0 s + refreshes | Holds a voice clue; Ensemble member | Relatedness | `ANM-GP-015` / `ANM-GP-115`; `SFX-GP-015` |
| `OBJ-016` | Hollow Log | Pulse × Verdant | `LVL-02-01` | Resting, rolling, settled bridge | Rolls 2.0 u in wave direction at 1.5 u/s if clear; settles in 0.30 s; becomes bridge over a 2.0 u gap if aligned | Cannot roll into a wall; Reset restores | Physical causality | `ANM-GP-016` / `ANM-GP-116`; `SFX-GP-016` |
| `OBJ-017` | Ore Cube | Pulse × Clockwork | `LVL-02-01` | Resting, sliding, settled, on-plate | 1.5 × 1.5 u; each hit slides 1.5 u with ground check, 0.30 s settle; plate latches permanently | Blocked by walls/other cubes; no push off ledges | Planning, weight | `ANM-GP-017` / `ANM-GP-117`; `SFX-GP-017` |
| `OBJ-018` | Memory Bell | Pulse × Memory | `LVL-03-01` | Idle, ringing, cooldown | Toggles linked gate/elevator on each hit; 1.0 s ring immunity | Wrong Verb/Affinity does nothing | Memory, rhythm | `ANM-GP-018` / `ANM-GP-118`; `SFX-GP-018` |
| `OBJ-019` | Courage Drum | Pulse × Heart | `LVL-02-04` | Idle, beat, open, closed | Opens linked courage gate on first hit; stays open 8.0 s (refreshed) | Ensemble member | Emotional courage | `ANM-GP-019` / `ANM-GP-119`; `SFX-GP-019` |
| `OBJ-020` | Garden Bloom | Bloom × Verdant | `LVL-03-01` | Bud, blooming, petal platform, wilting | Active 12.0 s after last contact; walkable | Needs 0.40 s contact | Growth, grace | `ANM-GP-020` / `ANM-GP-120`; `SFX-GP-020` |
| `OBJ-021` | Ghost Gear | Bloom × Clockwork | `LVL-02-03` | Ghostly, restored, turning, fading | Active 12.0 s after last contact; linked lift/gate moves while active or latches at end stop | Ensemble member; timer visible | Engineering joy | `ANM-GP-021` / `ANM-GP-121`; `SFX-GP-021` |
| `OBJ-022` | Forgotten Place | Bloom × Memory | `LVL-01-03` | Missing, restoring, present, fading | Active 12.0 s after last contact; restores 2.0–4.0 u walkable stage/stairs/room | Ensemble member; timer visible | Memory, wonder | `ANM-GP-022` / `ANM-GP-122`; `SFX-GP-022` |
| `OBJ-023` | Cherished Keepsake | Bloom × Heart | `LVL-03-02` | Dim, glowing, restored, dim | Active 12.0 s after last contact; opens linked Heart Gate or reveals clue | Ensemble member | Empathy, relatedness | `ANM-GP-023` / `ANM-GP-123`; `SFX-GP-023` |
| `OBJ-024` | Breath Bloom | Refill | `LVL-01-01` | Closed, puffed, refill sparkle | Any active Play hit restores Breath to 3; 3.0 s per-Bloom cooldown | Cannot be damaged | Relief, pacing | `ANM-GP-024` / `ANM-GP-124`; `SFX-GP-024` |
| `OBJ-025` | Echo Mote | Collectible | `LVL-01-01` | Floating, collected | Auto-collect within 0.6 u; 3 per stage; 10 Echo Dust first time each | Optional | Curiosity, completion | `ANM-GP-025` / `ANM-GP-125`; `SFX-GP-025` |
| `OBJ-026` | Pressure Plate | Trigger | `LVL-02-01` | Up, pressed, latched | Latches while a qualifying Ore Cube rests on it; permanent | Ore Cube only | Planning | `ANM-GP-026` / `ANM-GP-126`; `SFX-GP-026` |
| `OBJ-027` | Resonance Gate | Barrier | `LVL-01-01` | Closed, opening, open, locked | Opens 0.5 s after its linked locks are satisfied; blocks movement while closed | Cannot be opened by force | Readability | `ANM-GP-027` / `ANM-GP-127`; `SFX-GP-027` |
| `OBJ-028` | Wave Wall | Opaque terrain | `LVL-01-04` | Static; stops sound lines | AABB; blocks cones/beams/fans/rings and movement; never blocks UI | Route around or reveal hidden side | Spatial reasoning | `ANM-GP-028` / `ANM-GP-128`; `SFX-GP-028` |
| `OBJ-029` | Coda Perch | Companion station | `LVL-03-03` | Ready, playing, cooldown, empty Coda slot | Interact plays the Coda-slot instrument from the fixed anchor for 12.0 s; sustained field refreshes every 0.25 s; Pulse every 2.0 s; 2.0 s cooldown | One Coda-slot instrument; empty slot prompts recall | Mastery, partnership | `ANM-GP-029` / `ANM-GP-129`; `SFX-GP-029` |

**Collectibles:** Echo Motes (`OBJ-025`) only. **Power-ups:** Breath Bloom (`OBJ-024`) only. Neither is purchasable. There are no consumables, keys, currencies on the play plane or fail-state resources.

### 3.8 State model and transitions

| State | Entry condition | Exit condition | Event / owner |
|---|---|---|---|
| `BOOT` | Application start | Boot load complete → `MENU` | `SYS-008`, `SYS-005` |
| `MENU` | From Boot or Quit-to-Menu | Continue/New Game → `LOADING`; Quit → application exit | `SYS-008` |
| `WORKSHOP` | From Menu, Map, or recall from Pause | Enter Craft/Satchel/Vault/Cosmetics popup; choose Map → `MAP`; start stage → `LOADING` | `SYS-015`, `SYS-006` |
| `MAP` | From Workshop or Results | Select stage → `PRE_STAGE`; back → `WORKSHOP` | `SYS-008` |
| `PRE_STAGE` | Stage selected | Start → `LOADING`; Workshop → `WORKSHOP`; back → `MAP` | `SYS-005` |
| `LOADING` | Stage/workshop/map requested | Loaded → `PLAYING` or target screen | `SYS-005` |
| `PLAYING` | Stage loaded | Pause → `PAUSED`; all seals + Crown → `COMPLETE`; recall to workshop → checkpoint save + `WORKSHOP` | `SYS-003`, `SYS-004` |
| `PAUSED` | Pause, dialog, hint, focus loss | Resume → `PLAYING`; Rewind/Reset → `PLAYING`; Recall/Quit → `WORKSHOP` or `MAP`; Settings → `PAUSED_SETTINGS` → `PAUSED` | `SYS-008` |
| `DIALOGUE` | Story beat trigger or NPC Interact | Advance/skip → `PLAYING` (domain tick paused) | `SYS-008` |
| `COMPLETE` | Win predicate true | Continue → `WORKSHOP`; Map → `MAP`; Replay → `LOADING` | `SYS-005`, `SYS-007` |
| `ENDING_CHOICE` | `LVL-04-02` crown reached | Choose A/B → `LOADING` finale variant | `SYS-008` |
| `ENDING` | Finale complete | Continue → credits → `WORKSHOP` (post-game) | `SYS-008` |
| `ERROR_RECOVERY` | Corrupt save/storage error | Retry → prior screen; load backup → `MENU` | `SYS-007`, `SYS-017` |

**Receiver state machine:** `IDLE → CONTACTING (matching field present, accumulating contact time) → ACTIVE (contact threshold reached; timer set) → EXPIRED (timer reaches zero while not refreshed) → IDLE`. Pulse receivers go `IDLE → ACTIVE` on wave contact. Latched receivers go `ACTIVE → LATCHED` and never expire in the attempt. A mismatched field in range moves `IDLE/CONTACTING → DEAD_ECHO` for 0.35 s feedback and does not advance contact time.

**Ensemble group state:** `ARMED (all inactive) → WINDOW (at least one active; timer = window; refreshed on any new activation) → SATISFIED (all active → linked Chord Seal latches)`. If the timer hits 0, `WINDOW → ARMED` with all non-latched members reset and a visible ring collapse; no Breath or progress is lost.

**Simultaneous resolutions:** activation order is `Pulse wave hits → channel contact checks → receiver timer refresh/expiry → Ensemble window → Chord Seal latch → gate/crown state`. If a Pulse wave and channel hit land on the same tick, both are applied; a receiver cannot be counted twice for the same tick. Completion is evaluated after all activations and latches in the tick; if the Crown is reached on the same tick as the last latch, `COMPLETE` wins.

### 3.9 Edge cases

- **Zero Breath:** Play is rejected with a soft tick; regeneration continues; Reset restores 3.
- **Rapid Play taps:** Pulse is limited by the 0.5 s cooldown; hold Verbs ignore extra Play starts while channeling; a toggle-mode double tap starts then stops a channel, spending one note.
- **Switch during channel:** ends the channel, does not refund Breath, applies 0.12 s swap lock; no double activation.
- **Pause during Ensemble window:** domain tick freezes; timer resumes at the same remaining value; hint panel pauses and states it.
- **Focus loss / alt-tab:** auto-pause; domain tick stops; audio ducks/mutes; no timer advances while unfocused.
- **App kill / PC sleep:** current stage resumes from the last Chord Seal checkpoint; unsaved echo motes since the checkpoint are re-collectable, no dust was granted until Movement Complete.
- **Rewind during an Ensemble / channel:** cancels the channel, restores the snapshot, clears temporary windows; latched Chord Seals from saved checkpoints are not undone unless the snapshot predates them, which it never does within the same attempt.
- **Melody inside a closing Forgotten Place or Echo Fog:** if a restored/parted platform closes while Melody is on it, she is moved to the nearest valid floor in 0.25 s; if none exists within 2.0 u, Coda Lift returns her to the last safe ground. No damage, no Breath loss.
- **Ore Cube blocked or against a wall:** the slide is refused with a dull thud and a 0.2 s wobble; no partial illegal overlap. A cube cannot be pushed off a ledge; the slide stops at the ledge edge.
- **Receiver at exact range boundary:** distance is compared with squared fixed-point arithmetic; a receiver at exactly reach is in range (≤). Validator keeps receiver distance ≤5.0 u.
- **Duplicate interact / collect:** Interact debounced 300 ms; Echo Mote grants once per stage ID; first-clear stage/Echo Study dust grants are idempotent by ID.
- **Long translated text:** UI uses keyed strings and flexible rows; pseudo-localisation test at 140% length; no gameplay depends on reading a single line within a time window.
- **Vault full (24):** Assemble disabled with explanation and a Dismantle shortcut; cannot delete the starter Practice Flute; cannot leave the Satchel with zero instruments.
- **Missing save / corrupt save:** recovery dialog; load `.bak`; if both corrupt, offer New Game without overwriting the corrupt files until the player confirms; no PII exists.

### 3.10 Scoring, combo and Resonance Chain

- **Stage score:** none. Completion is binary at `SCR-COMPLETE-01`; optional Echo Motes (0–3) are shown as three filled/empty mote icons with exact labels ("Echo Motes 2/3"), never a hidden percentage.
- **Resonance Chain (feedback-only, MECH-015):** a chain starts when a matching receiver activates and another **different Verb** activates within **4.0 s**; each distinct-Verb link increments the chain step up to **4 steps** (one per Verb). Repeating the same Verb within the window refreshes the 4.0 s timer but does not increment the step. A dead echo, a 4.0 s gap without any matching activation, pause, Rewind, Reset or stage complete resets the chain to 0. Chain steps drive the colour-combo step and rising pentatonic pitch in `reward-map.md`; they do **not** change damage, Breath, loot, lock requirements or completion. The chain is pure feedback for clever play.
- **No near-miss prompts:** there is no fail state, so "1 move short" copy does not exist. Timer rings show real remaining seconds, and Ensemble reset copy says "The window closed — try the sequence again." only when true.

## 4. Physics and determinism (summary)

The puzzle world uses a **custom deterministic domain**, not Unity physics: 20 Hz fixed tick (50 ms), positions in fixed-point 1/1000 unit, integer squared-distance tests, deterministic update order, no random numbers at runtime. Moving objects (Ore Cube, Hollow Log, kites, raised platforms, gates) are kinematic; no Rigidbody or collider participates in puzzle outcomes. Unity colliders are used only for the domain's static ground/wall query data and for UI raycasts. Snapshot, Rewind, Reset and state-hash functions operate on the domain state. Exact values, formulas, update order and validation scenarios live in `simulation.md`; repeatability is proven by 100-run hashes on two device classes (`test-notes.md`).

## 5. Tutorial and onboarding plan

The first ten story stages teach one new idea at a time. Every prompt is short (≤12 words), appears near the relevant object with a hand/arrow or focus ring, can be skipped with "Skip tutorial prompts" in Settings, and can be replayed from the Journal's "How to Play" cards. Tutorial stages are ad-free by design (no ads exist) and never show a purchase prompt. Prompts have keyboard/gamepad glyph variants, captions, reduced-motion static rings and sound-off visual equivalents.

| Stage | One new idea | Exact prompt(s) | Safe practice | Exit condition |
|---|---|---|---|---|
| `LVL-01-01` | Move, aim, hold Play, Breath, Verb × Affinity | "Move with A/D." → "Aim at the sleepy flower." → "Hold Space to play your flute." → "Wind wakes Verdant things." | Two Sleepbells with a Breath Bloom between them; no timer | Both Sleepbells open → gate opens → Crown. |
| `LVL-01-02` | Cone width, Satchel choice, first bench visit | "Your flute's cone wakes what it touches." → "Two kites, one song? Try the Bellows core." | Kites placed 2.3 u apart inside the wide Bellows cone; after clear, the bench opens with Bellows/Ocarina/Amplifier unlocked | Kites latch at top → bridge opens → Crown. |
| `LVL-01-03` | Craft an instrument; Bloom × Memory; first Ensemble | "A new body and a new material!" → "Build a Lumen Quartz Chime Piano." → "Bloom the forgotten stage, then wake the bell before the ring closes." | Field Bench overlay; a Bloom lock on the Forgotten Stage and a Sleepbell lock at P-G, with an 8.0 s tutorial window; a Breath Bloom beside P-G | Both locks active together → Seal → Crown. |
| `LVL-01-04` | Two-instrument chain and latched kite | "Different sounds wake different things." → "Kite first, then the stage and the bell." | Echo of the tutorial: kite latches; the shorter seal window is 8.0 s; no fail if the window closes | Two Chord Seals latched → Tobin beat → Crown. |
| `LVL-02-01` | Drum, Pulse, pushing and plates | "Tap to send a pulse." → "Brass gears answer a steady beat." → "Push the ore cube onto the plate." | Ore Cube corridor with two hits; Gong beside a pad; no timing | Cube on plate latches + Gong lock → gate → Crown. |
| `LVL-02-02` | Violin, Resonance, Spectral Scaffolds | "Hold the note to make ghost-iron real." → "Cross before the ring fades." | Two scaffolds 3.2 u apart; 6.0 s linger; a Memory Bridge is visible but not required | Two linked scaffolds active → Seal → Crown. |
| `LVL-02-03` | Bloom × Clockwork, prep-first order | "Turn the ghost gear first." → "Then cross and push the ore cube." | Ghost Gear near the lift; 12.0 s restored duration; the required cube pad is 5.0 u away | Gear + plate active together → Seal → second Seal → Crown. |
| `LVL-02-04` | Three-instrument loadout and long Ensemble | "Load three instruments at the workshop if you need to." → "Gear, bridges, then the courage beat." | Pre-stage briefing suggests Brass Violin, Brass Piano and Velvet Reed Drum; the Grand Ensemble window is 10.0 s | Grand Ensemble → Orin beat → Crown → Living Voice 2. |
| `LVL-03-01` | Echo Fog and Memory (Gust × Memory) | "Some fog only Memory wind can part." → "A memory bell can open the way." | Two Echo Fog curtains with a 2.0 s linger each; a Memory Bell gate is on the far side | Part fog → ring bell → reveal bridge → Seal → Crown. |
| `LVL-03-02` | Heart Banner and call-and-response reading | "Heart things answer Heart sounds." → "Lift the banner to open the sun gate." | One banner; a second banner is introduced with a visible timer ring; 2.0 s linger | Banner active → gate → Seal → Crown. |
| `LVL-03-03` (first Coda Perch) | Coda slot and Coda Perch, three-part ensemble | "Coda can hold one instrument for you." → "Put the piano in Coda's slot, then interact at the perch." → "Bridge, chimes, then the shell." | Perch practice at CP-1; Coda's Chime Piano restores both Ghost Gears; 12.0 s restored bridge and 10.0 s duet window | Bridge Seal + Duet Seal → Crown → Living Voice 3. |

**Tutorial skip/replay:** Settings → Gameplay → "Tutorial prompts" (On / First time only / Off) and Journal → How to Play → "Replay tutorial" re-opens the prompt sequence for any stage without resetting progress. A returning player with the tutorial-complete flag sees a one-time non-blocking card: "Tutorial prompts are on. Replay them from the Journal, or turn them off in Settings."

**Wrong input:** a mismatched Play shows the dead-echo ripple and the plaque's two sigils; an out-of-range aim shows an empty dotted arc; after two mismatched Plays in a tutorial stage, Coda quietly highlights the required Body + Material card.

## 6. Hints, undo and assist

- **Coda Nudge (`SCR-PLAY-04`, MECH-013):** opened by H / gamepad Y or the HUD lightbulb. Free, unlimited, no purchase and no ad. The panel pauses the domain tick and labels that it is paused. Three tiers, each generated from the stage's validated solution data:
  - **Nudge:** names the next unmet objective in plain language, for example "This plaque wants Bloom from a Memory instrument." Highlight the matching Satchel slot if present; otherwise say "Recall to the workshop and build one."
  - **Point:** highlights the next receiver, the suggested Play Pad and the matching instrument card with an arrow; no solution sequence.
  - **Plan:** lists the next 2–3 steps in order with exact instrument, target and order ("1. Place the Lumen Quartz Chime Piano on Coda's Perch. 2. Ring the Brass Membrane Drum at the west chime...").
  - Tier text is derived from the same `solution_steps` used by the replay solver; a content-validator test proves the Plan steps reproduce the solution. If a player uses a different valid solution, the hint still names a valid next action, not a false failure.
- **Quiet assist offer:** after **3 Resets** in the same room attempt or **8 minutes** without a new Chord Seal, Coda once asks, through a small non-modal toast, "Want a nudge? Press H." It never blocks input, never appears in the first 60 seconds, never repeats after dismiss, and can be disabled in Settings. There is no purchase, ad, energy or "help" currency.
- **Rewind 5 s (`CTRL-08`):** free, unlimited, restores the nearest domain snapshot 5 s ± 0.25 s old; does not affect saved progress or Echo Dust. It is the primary mistake-recovery tool.
- **Reset Room (`CTRL-09`):** free, restores the initial panel state of the current room; latched Chord Seals from the checkpoint are preserved because each latch autosaves a checkpoint and starts a fresh attempt snapshot. No score or star is affected. On `LVL-01-01` it restarts at the entrance.
- **Auto-assist options in Settings:** Assisted Aim (default On), Hold-free Play (toggle), Aim Assist strength (Low / Standard / High), larger timer rings (with audio-visual countdown), and "Show matching Satchel cards on plaques" (default On). None alters puzzle rules except aiming convenience; none is sold.
- **Wrong hints are defects:** if a Plan step fails to advance the solution, QA logs a P0 content defect and fixes the stage data or hint generator.

## 7. Failure and recovery

- **No fail screen, no lose condition, no game-over.** There is nothing to retry from a fail state.
- **Coda Lift:** falling off a valid floor or losing support teleports Melody to the last safe grounded position in 0.4 s with a soft feather-whoosh, a 0.25 s reduced-motion static fade, and no Breath or progress loss. It is triggered at `Y < -2.0 u` or when no support exists at her position for 0.35 s.
- **Stuck states:** Reset Room is always available from Pause and from the HUD hold hint; Rewind 5 s covers local mistakes. A stage is rejected by validation if any required receiver cannot be reached from a valid Play Pad or if the Crown is unreachable after all seals latch.
- **Restart target:** stage reload/reset to playable ≤0.8 s on the minimum PC, which is stricter than the 1 s skill target.
- **Quit / recall:** Pause → Return to Workshop saves a checkpoint at the last latched Chord Seal and the stage's seal mask; leaving a stage without a latch returns to the start of the current room, never to an earlier stage. Quit to desktop from Pause autosaves first; no confirmation is needed for already-saved progress.
- **Corrupt save:** `SCR-ERROR-01` offers Retry, Load Backup and Start New Game; never shows raw exceptions or personal data.

## 8. Mechanic list and rationale

| Mechanic ID | Name | Description and rules | Introduced | Mastery arc | Psych rationale (need, principle, evidence strength) | UX risk and mitigation |
|---|---|---|---|---|---|---|
| `MECH-001` | Instrument Assembly | Choose Body, Core, Material, Accent, Tuning; live preview and Test Phrase; save to Vault or Satchel. | `LVL-01-01` pre-built; bench from `LVL-01-02` | Copy a recipe → understand Body/Material → experiment with Core/Accent → build a signature Vault instrument | Autonomy/self-expression; ownership (Heuristic) | Menu fatigue → free crafting, instant preview, suggested matching parts, 3-slot loadout. |
| `MECH-002` | Aim and Play / Breath | Aim with assist; hold for sustained verbs, tap for Pulse; 3-note Breath regenerates. | `LVL-01-01` | Single target → sweeping a cone → chaining at the edge of range → efficient Breath rhythm | Competence; immediate feedback (Research) | Input ambiguity → aim arc, target sigil, empty-pip feedback, hold-free toggle. |
| `MECH-003` | Gust (Flute) | Cone that pushes light things, lifts kites, wakes plants, turns wind machines, clears Echo Fog. | `LVL-01-01` | Wake one Sleepbell → sweep two kites → clear fog before a timer → combine with Bloom | Competence, sensory delight | Cone width confusion → visible ribbons and Bellows/Ocarina trade-off shown as stat bars. |
| `MECH-004` | Resonance (Violin) | Beam/fan that makes ghost structures, seed bridges, memory bridges and listening shells real. | `LVL-02-02` | Reveal one scaffold → hold and cross → chain two before linger → place in a Grand Ensemble | Insight; curiosity | Timer stress → 6 s linger, countdown ring, Rewind, never a fail. |
| `MECH-005` | Pulse (Drum) | Instant ring/fan that pushes Ore Cubes, rolls Hollow Logs, rings Memory Bells and Courage Drums. | `LVL-02-01` | Push one cube → aim Hammer direction → ring two bells in order → pulse on a Coda Perch | Competence, rhythm | Direction confusion → Hammer shows a directional fan; radial ring shows full circle. |
| `MECH-006` | Bloom (Piano) | Aura/fan that restores Forgotten Places, Ghost Gears, Garden Blooms and Cherished Keepsakes for 12 s. | `LVL-01-03` | Restore one stage → run between two targets → set a perch and combine three forces | Wonder, autonomy | Temporary-state anxiety → obvious timer ring, persistent map plaque, Reset/Rewind free. |
| `MECH-007` | Affinity and Signature Reading | Material selects Affinity; matching both Verb and Affinity wakes a receiver. | `LVL-01-01` | Read two sigils → match with Satchel cards → craft the missing Affinity → predict dead echoes | Competence, fairness | Icon overload → Verb + Affinity + pattern; plaque names the required parts. |
| `MECH-008` | World Receivers | 17 canonical Verb × Affinity objects plus gates, plaques and Wind Walls; state machines with idle/active/expired. | `LVL-01-01` | One object per type → combined objects → target-order planning | Curiosity, mastery | Visual noise → one dominant silhouette per object; idle/active distinct. |
| `MECH-009` | Chord Seals and Crown | Latch all seals, then reach/interact with Crown to complete. | `LVL-01-01` | First seal → three-seal stage → no-backtracking order | Completion, closure | "Where next?" → map panel + Coda sensor + highlight on remaining seals. |
| `MECH-010` | Ensemble Locks | 2–4 linked receivers; all active together; 6–12 s window refreshed on every hit. | `LVL-01-03` | Two Bloom locks → two-verb pair → three-instrument finale → four-signature finale | Competence, mastery | Fiddly switching → generous windows, refresh rule, loadout suggestion, pause-safe hint. |
| `MECH-011` | Coda slot and Coda Perch | Fourth Coda-slot instrument carried by Coda; at a Perch, Interact makes Coda play it for 12 s (sustained field or Pulse every 2 s), 2 s cooldown. | `LVL-03-03` | Fill Coda slot → activate one Perch → use in a three-part ensemble → use in the four-signature finale | Relatedness, mastery | Forgetting the Coda card → persistent fourth HUD card + Perch glow + "Coda slot empty" hint. |
| `MECH-012` | Rewind, Reset, Coda Lift | Free local recovery with snapshots; no fail state. | `LVL-01-01` | Recover from a small mistake → recover a window → trust experimentation | Autonomy, fairness | Misuse as a crutch → no penalty; learning still needed to latch seals. |
| `MECH-013` | Coda Nudge | Free three-tier hints from validated solution data; optional assist offer. | `LVL-01-01` | Nudge → Point → Plan; no purchase | Competence, autonomy | Hint dependence → tier design starts with a nudge; Plan requires an extra press. |
| `MECH-014` | Workshop Recall and Satchel | Recall from Pause; save checkpoint at each seal; equip three Melody instruments and (from `LVL-03-02`) one Coda-slot instrument; pre-stage loadout cards. | `LVL-01-02` | One instrument → two → three → three plus Coda slot | Autonomy, planning | Back-and-forth friction → recall loads quickly, checkpoint at seals, "Suggested Satchel" shortcut. |
| `MECH-015` | Resonance Chain (feedback) | Different Verbs chained within 4 s escalate colour/pitch up to 4 steps; no gameplay effect. | `LVL-01-04` | First chain → 3-step chain → 4-step finale expression | Delight, competence | Over-stimulation → reduced-motion static steps and sound-off text badges. |
| `MECH-016` | Onboarding and Coda Nudge tutorial | One new idea per stage, short prompts, skip/replay, accessible variants. | `LVL-01-01` | Guided → prompt-free → self-directed | Competence, autonomy | Over-prompting → prompts can be turned off; returning-player skip. |

## 9. Prototype acceptance criteria

- [x] Core mechanic (assemble → aim → play → matching Verb + Affinity wakes a receiver → chain to a seal) can be explained simply and is playable in the prototype.
- [x] Player goal, rules, feedback and consequence are clear in the prototype scope (`profile.md` smallest prototype; `test-notes.md` §6).
- [x] Win/complete, pause, Rewind, Reset, quit/resume and return-to-workshop paths are specified; there is no fail path by design (`DEC-009`).
- [x] The one thing that must be fun — a built instrument visibly and audibly reshaping the room — is tested first in `LVL-01-01` and the adapted `LVL-01-03`.
- [x] Every mechanic has a Psych Rationale and edge cases recorded in §3.9.
- [x] No unsupported feature is included only because it is common in the genre; combat, fail states, timers, daily loops, shops and ads are absent by design.
- [ ] Gate 4 passes with 5 target players — **HOLD — awaiting prototype test results** (`OQ-004`).

## 10. Acceptance checklist

- [x] Core loop, play layers, second/minute/session loops and natural stopping point are stated.
- [x] Every input has a keyboard, keyboard-only and gamepad path, tolerance, feedback and edge case (touch is N/A — PC/Deck launch).
- [x] Objectives, win, fail (none), partial success, score/Echo Mote boundaries, chain rules, simultaneous resolution order and state transitions are explicit.
- [x] Every object has an ID, states, domain values, counter-play, rationale and real `ANM`/`SFX` IDs.
- [x] Determinism plan is stated and referred to `simulation.md`; no Unity physics decides puzzle outcomes.
- [x] Tutorial plan covers the first ten stages with exact prompts, practice and exit conditions; skip/replay and accessible variants are included.
- [x] Hints, assist, Rewind, Reset and recovery are free and non-punitive.
- [x] Mechanic list includes mastery arcs, Psych Rationale and UX risks.

**Compliance note:** this file owns player action, rules, objects, tutorial, hints and recovery. It references, rather than restates, numeric tick formulas in `simulation.md`, feedback colours/timings in `reward-map.md` and `references/game-feel-and-reward.md`, accessibility limits in `accessibility-localization.md`, and stage layouts in `levels.md`.
