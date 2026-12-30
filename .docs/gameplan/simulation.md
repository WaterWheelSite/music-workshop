# Simulation and Systems — Music Workshop: The Symphony of a Silent World

Owner of the deterministic Resonance Domain: system boundary, entities, units, update order, formulas, tuning parameters, save continuation and validation scenarios. Player-facing rules live in `mechanics.md`; receiver identities live in `mechanics.md` §3.6 and `registers/id-registry.md`. All values are `ASM` starting values until measured.

## 1. System boundary and intended fidelity

- **Player-facing question:** *"Which Verb, Affinity, order and timing of my instruments will wake these objects inside the visible time windows?"*
- **In scope:** Melody's X–Y movement on ladders/floors, Breath, Play channels and Pulse waves, four sound-query shapes, line-of-sight against Wave Walls, receiver contact/activation/linger/latch state, Ensemble group windows, Chord Seal latch and Crown completion, kinematic motion of 17 resonance objects plus gates/cubes/logs/kites, Coda Perch auto-play, safe-ground checks and Coda Lift, snapshots for Rewind/Reset and stage checkpoint serialization.
- **Out of scope (N/A — intentionally not simulated):** real acoustic wave propagation, fluid dynamics, rigid-body physics, 3D depth, combat, health, AI agents, economics ticks, offline progression, weather, seasons and network/time-of-day state. No random numbers are used at runtime; there is no RNG seed.
- **Fidelity choice:** readable, deterministic, **fixed-tick** rules on a **single X–Y plane**. Visual 3D depth is presentation only and never affects gameplay.
- **Physics engine policy:** Unity's Rigidbody/Rigidbody2D and collision solver do **not** decide puzzle outcomes. Unity colliders may be used for static geometry queries or UI raycasts, but the domain receives plain ground/wall rectangles and responds through its own integer arithmetic.

## 2. Entities, state variables and units

World units are metres (u); the play plane is Z = 0. Domain positions are fixed-point integers in **milli-units** (1 u = 1000 mu). Time is a **50 ms tick** (20 Hz); all timers are integer ticks.

| Entity | State variables | Types / ranges | Units | Invariants |
|---|---|---|---|---|
| World | `tick` (uint32), `attemptId`, `roomIndex`, `bounds` | tick ≥ 0; bounds rectangle | ticks, mu | `tick` increases by 1 per step, never decreases inside an attempt. |
| Melody (`OBJ-001`) | `pos(x,y)`, `vel(x)`, `facing`, `onGround`, `ladderId`, `activeSlot`, `channel`, `breath`, `lastPlayTick` | x,y within stage bounds; facing ∈ {-1,+1}; slot ∈ {0,1,2}; breath 0..3000 (milli-notes); channel ∈ {none, gust, resonance, bloom} | mu, mu/tick, ticks | `breath` ∈ [0,3000]; position never inside a solid wall after a step; `channel != none` only on ground. |
| Instrument design | `body`, `core`, `material`, `accent`, `tuning` | enums; tuning 0..4 | ids | `core` belongs to `body`; `accent` may be `none`. |
| Satchel | `slots[3]` Melody design IDs + `codaSlot` design ID (unlocked after `LVL-03-02`) | 3 Melody entries + 1 Coda entry; no duplicates within the Satchel | ids | At least one valid Melody design; `codaSlot` may be empty but a Perch with an empty Coda slot shows a plain message and does nothing; Coda-slot design is not playable by Melody. |
| Breath / Play state | `breath`, `regenTimer`, `idleTimer`, `channelTicksLeft`, `pulseCooldown` | integers | milli-notes, ticks | Breath is spent once at Play start; regen pauses while channeling. |
| Sound field | `source`, `verb`, `affinity`, `shape`, `origin`, `dir`, `reach`, `halfAngle`, `potency`, `startTick`, `channelTicksLeft` | enums; reach ≤ 14 u; halfAngle ≤ 45°; potency 0.75–1.50 | mu, degrees | A field exists only while its channel is active or for its wave lifetime. |
| Pulse wave | `origin`, `dir`, `reach`, `radius`, `speed`, `hitSet` | radius 0..reach; speed 14 u/s | mu, mu/tick | Each receiver is hit at most once per wave (`hitSet`). |
| Receiver (`OBJ-004` and 17 canonical objects) | `id`, `verb`, `affinity`, `shape`, `pos`, `rect`, `radius`, `contactTicks`, `activeRemaining`, `latched`, `state`, `linkedGateIds` | contactTicks 0..200; activeRemaining 0..600; latched bool; state enum | ticks, mu | `latched == true` is permanent for the attempt; an unlatched receiver is `ACTIVE` iff `activeRemaining > 0`. |
| Ensemble group | `id`, `memberIds[2..4]`, `windowTicks`, `sharedRemaining`, `satisfied`, `sealId` | members 2..4; window 120–240 ticks (6–12 s) | ticks | `satisfied` is permanent; a satisfied group no longer expires members. |
| Chord Seal (`OBJ-005`) | `id`, `linkIds`, `latched` | 1–4 links | bool | Latches once all link conditions hold; never unlatches in an attempt. |
| Gate (`OBJ-027`) | `id`, `open`, `openProgressTicks`, `linkMask` | openProgress 0..10 ticks | ticks | Closed gate blocks movement; open state is a pure function of linked latches/receivers. |
| Movable object (`OBJ-008`, `OBJ-016`, `OBJ-017`) | `pos`, `targetPos`, `moveRemainingTicks`, `settled`, `latched`, `onPlateId` | pos grid-snapped for cubes; tween 10 ticks | mu, ticks | A moving object cannot enter a solid or leave ground support; it settles deterministically. |
| Temporary object (`OBJ-010`, `011`, `012`, `013`, `014`, `015`, `019`, `020`, `021`, `022`, `023`) | `availableRemaining`, `state` | ticks; state enum | ticks | `availableRemaining` counts down only when not refreshed; at 0 returns to inactive (or `LATCHED` if `SURVIVES_ON_LATCH`). |
| Coda Perch (`OBJ-029`) | `playing`, `durationRemaining`, `cooldownRemaining`, `pulseTimer`, `anchor`, `dir` | duration 240 ticks; pulse every 40 ticks; cooldown 40 ticks | ticks | Plays only the Coda-slot design; `playing` is true while `durationRemaining > 0`; Interact ignored during cooldown; pulses refresh latches through the normal Pulse path. |
| Stage state | `phase`, `seals[3..5]`, `echoMotes[3]`, `crown`, `checkpointMask`, `chainVerbs`, `lastActivationTick` | phase enum; motes 0..3 | ticks, bool | `COMPLETE` is terminal for the attempt; `checkpointMask` persists to save. |
| Snapshot | full copy of dynamic domain state + `tick` + `hash` | 32-entry ring, every 5 ticks | — | Restoring a snapshot restores every dynamic field exactly. |

**Instrument stat construction (pure function of design):**

```
base = BODY_STATS[body]                       // reach, halfAngle, contactTicks, channelTicks, potency, lingerTicks, restoredTicks
reach        = base.reach        * core.reachMult * accent.reachMult * (1 + 0.06 * tuneTier)
halfAngle    = base.halfAngle    * core.arcMult                  // degrees, integer tenths
potency      = base.potency      * core.potencyMult * accent.potencyMult
channelTicks = round(base.channelTicks * accent.channelMult)
contactTicks = base.contactTicks                     // 0.60/0.50/0.40 s → 12/10/8 ticks (rounded from 50 ms ticks: 12, 10, 8)
lingerTicks  = round(base.lingerTicks * accent.durationMult)
restoredTicks= round(base.restoredTicks * accent.durationMult)
regenInterval= Tuner ? 13 ticks (0.64 s) : 16 ticks (0.8 s); idleDelay = Tuner ? 8 ticks : 10 ticks
```

`reach` and angles are rounded half-up to the nearest milli-unit / tenth-degree. The shortest legal reach is Bellows (`5.95 u`) × Focuser (`0.90`) = **5.355 u**; every receiver is authored within **5.0 u** of its Play Pad (`mechanics.md` §3.2).

## 3. Inputs, outputs, constraints and invariants

- **Inputs per tick:** ordered `Command` list from `SYS-001` (`MoveX(-1/0/+1)`, `MoveY(-1/0/+1)`, `PlayStart`, `PlayEnd`, `SwitchSlot`, `Interact`, `Hint`, `Rewind`, `Reset`, `Pause`, `Journal`), plus the current Melody Satchel designs, the Coda-slot design and `aimVector`. `Reset`, `Rewind`, `Pause` and `Journal` are handled before the normal tick body; if they change screen state, the tick is not advanced.
- **Outputs:** presentation snapshot each tick (`MelodyPose`, `AimState`, `SoundFieldView`, `ReceiverView`, `ObjectView`, `HudView`, `FeedbackEvents` such as `ReceiverActivated`, `ReceiverDeadEcho`, `SealLatched`, `EnsembleStarted`, `EnsembleRefreshed`, `EnsembleExpired`, `CrownOpened`, `StageCompleted`, `MoteCollected`), plus state hash for tests.
- **Constraints:** fixed 20 Hz tick for simulation; render interpolation uses `alpha = renderTime / 50 ms`; input is sampled per tick; no dynamic allocation in `Tick`; no `float` in domain comparisons (convert aim to integer direction once, rounded to 1/1000).
- **Invariants:** (I1) Melody never occupies a solid rectangle after resolution; (I2) Breath in [0, 3000] milli-notes; (I3) a receiver's `activeRemaining` is never negative; (I4) a receiver activates only when both Verb and Affinity match; (I5) a latched seal never unlatches inside an attempt; (I6) a satisfied Ensemble group stays satisfied; (I7) total Echo Dust and mote grants never double-apply (ledger, §7); (I8) two runs with the same inputs produce the same state hash.
- **Source/sink balance:** Breath is a small local resource (spent 1000 per Play, regenerated 1000 per interval, refilled to 3000 by Breath Blooms); it has no economy or persistence. Every receiver has at least one matching Body + Material unlock path before its stage is available (checked by the content validator).

## 4. Time model and exact update order

The stage ticks at **20 Hz** (`TICK_MS = 50`). One tick executes in this fixed order; all steps use the same `tick` value and do not depend on frame time:

1. **Apply pre-tick commands.** If `Reset`/`Rewind`/`Pause`/`Journal` requested, apply that transition and stop the tick. Otherwise apply `SwitchSlot` (0.12 s = 3-tick swap lock, cancels channel), `PlayStart`/`PlayEnd`, `Interact`, and movement input.
2. **Melody movement.** Walk (`4.2 u/s` → 210 mu/tick), climb (`2.8 u/s` → 140 mu/tick), snap to ladder, resolve static horizontal/vertical solids; update `onGround` and `lastSafePos` when grounded on a valid floor.
3. **Breath regeneration.** If not channeling and `idleTimer >= idleDelay`, add 1000 milli-notes every `regenInterval` ticks up to 3000.
4. **Field emission.** Build the current `SoundField` for an active channel (from Melody or from Coda Perch with its fixed anchor/direction); for a Drum press, spawn a Pulse wave with `radius=0`, `reach`, `hitSet=∅`.
5. **Pulse wave advance.** Increment each wave's `radius += 700 mu` (14 u/s × 0.05 s). Test every receiver not yet in `hitSet`: if its centre distance from the origin is ≤ `radius` and its direction is inside the wave fan (or radial) and the segment to it is not blocked by a Wave Wall, add it to `hitSet` and mark `pulseHitThisTick`. If `radius >= reach`, remove the wave after step 6.
6. **Receiver matching and activation.** For each receiver:
   - Determine `matchingField` = true if any active field has the receiver's exact `verb` and `affinity`, the receiver lies in the field shape (distance and angle/aura test), and line-of-sight is clear. For Pulse, `matchingHit` = true if `pulseHitThisTick` with matching Verb and Affinity.
   - If `matchingField` or `matchingHit`: add this tick to `contactTicks` (cap at contact threshold); set `lastMatchingTick = tick`. If `contactTicks >= contactThreshold` or `matchingHit`: transition to `ACTIVE`, set `activeRemaining = max(activeRemaining, lingerTicks or latchTicks)`, record `justActivated` if previously not active. For a latched receiver (`SURVIVES_ON_LATCH`), set `latched = true` and call `OnLatched(receiver)`.
   - If the receiver's shape is reached with wrong Verb or wrong Affinity (and no matching field), emit one `ReceiverDeadEcho` event per continuous contact (no repeated spam; 0.35 s visual cooldown) and reset `contactTicks` toward zero.
   - If no matching field/hit and `activeRemaining > 0`, set `activeRemaining -= 1`. If it reaches 0 and not latched, transition to `IDLE` and emit `ReceiverExpired` if it was active.
7. **Ensemble groups.** For each group not `satisfied`: if any member emitted `justActivated`, set `sharedRemaining = windowTicks` and emit `EnsembleRefreshed` (or `EnsembleStarted` if it was `ARMED`). If every member is active or latched, set `satisfied = true`, latch its Chord Seal, emit `SealLatched`; else if `sharedRemaining > 0`, decrement it; if it reaches 0, reset all non-latched members of the group to `IDLE` with `activeRemaining=0`, `contactTicks=0`, emit `EnsembleExpired`, and set group `ARMED`. A latched or satisfied group is skipped.
8. **Direct Chord Seals and gates.** For each direct seal not latched, if all its linked conditions hold (all linked receivers active/latched, or plate latched, or required seal mask), latch it and emit `SealLatched`. Update gates: `open = linkedMask satisfied`; advance `openProgressTicks` 1 per tick when open.
9. **Kinematic object motion.** Advance Ore Cube/Hollow Log slide tweens (10 ticks) when not blocked; process Glider Kite/Sleepbell/Ghost Gear/Forgotten Place/Garden Bloom transitions when their receiver becomes active; move platform passengers with the platform; resolve Ore Cube plate checks at slide end (plate latches permanently). Advance Coda Perch duration/cooldown/pulse timer and emit its periodic Play through steps 4–6 on the next tick.
10. **Support and Coda Lift.** If Melody has no valid support below her feet for 7 consecutive ticks (0.35 s) or `y < -2000 mu`, start a Lift to `lastSafePos`; during Lift (8 ticks) movement is ignored; on completion place Melody at `lastSafePos`, zero horizontal velocity, preserve Breath and slot. If a temporary platform closes beneath a grounded Melody, search for the nearest valid floor within 2.0 u; if found, step her there, otherwise Lift.
11. **Crown and completion.** If all required Chord Seals are latched, set crown open. If Melody overlaps the Crown's 1.2 u interact radius while it is open and holds `Interact` for 5 ticks (0.25 s), set phase `COMPLETE` and emit `StageCompleted` once. Completion wins over any same-tick expiry because it is evaluated after seal latching and before the attempt ends.
12. **Chain and presentation events.** Maintain `activatedVerbs` (a 4-bit mask of Verbs with a matching activation in the last 80 ticks = 4.0 s). Clear bits older than 80 ticks; add the current tick's activated Verbs; publish `chainStep = min(4, popcount(mask))` for feedback only; never write chain into lock rules or rewards.
13. **Snapshot and hash.** Every 5 ticks (0.25 s), copy dynamic state into the 32-entry ring (8.0 s) and compute `stateHash` (deterministic FNV-1a over fixed field order). At stage start, store snapshot 0 as the Reset state. On Rewind, choose the oldest snapshot with `tick <= currentTick - 100` (5.0 s) (if none, snapshot 0); on Reset, restore snapshot 0 and re-apply saved checkpoint latches from `checkpointMask` (checkpoint snapshot created when a seal latches; see §8). Increment `attemptId` and clear transient feedback.

**Shape tests (all in fixed-point integers):**

- **Cone/fan (Gust/Resonance/Bloom forward cores):** `dist2(origin, target) <= reach2` AND `abs(angle(origin→target) - aimAngle) <= halfAngle` (elliptical-free, true circular sector using integer dot/cross products; no floating-point `atan2` in comparisons) AND no Wave Wall rectangle intersects the segment from origin to target.
- **Aura (Bloom radial Chime/Dulcimer; Coda Perch bloom):** `dist2(origin, target) <= radius2` AND no Wave Wall intersects the segment.
- **Dulcimer placed aura:** `origin = Melody.pos + aimDir * 4.0 u` clamped to stage bounds and not inside a solid; `radius = 5.0 u` × Focuser 0.90 if fitted; the receiver must lie within it and have clear line-of-sight from the placed centre.
- **Ring/fan (Pulse):** radial ring expands from Melody's centre at `700 mu/tick`; directional Hammer uses a 20° half-angle fan from origin; a receiver at distance `d` is hit when `radius` first reaches `d` (inclusive) and line-of-sight is clear. The wave expires at `reach`.
- **Line-of-sight:** segment vs. AABB slab test against `OBJ-028` Wave Wall rectangles only. Ground, platforms, gates, receivers and other objects do not block sound. A wall may be a puzzle tool; it never causes a "dead echo" without the player seeing the wall.
- **Coda Perch field:** fixed anchor, fixed direction from the Perch definition, uses the Coda-slot instrument's `verb`, `affinity`, Core shape modifiers and Accent modifiers; Melody's own position/aim does not change it; Coda Perch never consumes Melody's Breath and does not fire unless activated (`durationRemaining > 0`).

## 5. Object sub-models

- **Sleepbell (`OBJ-007`, Gust×Verdant):** on receiver activation, starts a 12-tick (0.6 s) unfold; at end, a 2.0 u walkable platform becomes solid; latches for the attempt. Visual state interpolation is presentation-only.
- **Glider Kite (`OBJ-008`, Gust×Verdant):** on activation, target `y = topStop`; moves at 2.0 u/s (100 mu/tick) along its vertical rail; latches at the top stop. If the rail is blocked by a solid, it stops at the last valid point and validator rejects the stage unless the stop is the intended latch. Only Reset restores.
- **Pinwheel Winch (`OBJ-009`, Gust×Clockwork):** on activation, starts a 12-tick spin; linked gate opens over 10 ticks and latches open.
- **Echo Fog (`OBJ-010`, Gust×Memory):** while active, its fog rectangle is non-blocking/non-opaque; after `activeRemaining` reaches 0 it becomes blocking/opaque again. If Melody is inside when it closes, Coda Lift/support resolution in step 10 moves her out; no damage.
- **Heart Banner (`OBJ-011`, Gust×Heart):** active state holds its linked Sunheart Gate open; expires by linger like a sustained receiver (2.0 s after channel), so it must be kept active inside an Ensemble.
- **Seedpod Bridge / Spectral Scaffold / Memory Bridge (`OBJ-012/013/014`, Resonance):** on activation set `activeRemaining = 60 ticks` (6.0 s × Sustainer 1.3 = 78 ticks), become walkable/solid; each new contact refreshes. Latched variants (`LATCH_ON_FULL_BRIDGE` in stage data) stay solid once their linked Chord Seal latches; the validator marks one flag.
- **Listening Shell (`OBJ-015`, Resonance×Heart):** opens on activation, stays open 6.0 s (refreshed), plays a stored voice cue and can be an Ensemble member or a clue holder.
- **Hollow Log (`OBJ-016`, Pulse×Verdant):** on Pulse hit, if the 2.0 u roll path is clear and supported, starts a 10-tick roll toward the wave direction; settles 6 ticks (0.30 s) later. If it ends aligned over a gap marker, it becomes a walkable bridge and latches. Blocked roll: no movement, 0.2 s wobble feedback.
- **Ore Cube (`OBJ-017`, Pulse×Clockwork):** 1.5 × 1.5 u; each qualifying hit starts a 1.5 u slide (10 ticks) in the wave direction if the destination is clear on the same ground level; otherwise no move. At slide end, if its footprint overlaps a Pressure Plate's centre, the plate latches permanently and linked gates/seals update on the next tick. Cubes never leave ledges; a destination without floor support is refused.
- **Memory Bell (`OBJ-018`, Pulse×Memory):** each qualifying hit toggles its linked gate/lift state; ring immunity 20 ticks (1.0 s) so one wave cannot double-toggle; `hitSet` already prevents double hits.
- **Courage Drum (`OBJ-019`, Pulse×Heart):** first hit opens its linked courage gate with `activeRemaining = max(160 ticks)` (8.0 s; Sustainer 208 ticks), refreshed by later matching hits; an Ensemble member uses the same timer.
- **Garden Bloom (`OBJ-020`, Bloom×Verdant):** on activation, unfolds a petal platform over thorns; `activeRemaining = 12.0 s` (240 ticks; Sustainer 312 ticks) after last contact; walkable while active.
- **Ghost Gear (`OBJ-021`, Bloom×Clockwork):** restored while active (12.0 s); its linked elevator moves toward its stop at 1.5 u/s, and if it reaches the stop it latches there even after the gear fades. If it is an Ensemble member, the window still applies.
- **Forgotten Place (`OBJ-022`, Bloom×Memory):** restores stage/stairs/room for 12.0 s after last contact; walkable while present; supports Melody until it fades, then step-10 support rule applies.
- **Cherished Keepsake (`OBJ-023`, Bloom×Heart):** restored for 12.0 s after contact; opens its linked Heart Gate or reveals a clue; Ensemble member or optional story object.
- **Breath Bloom (`OBJ-024`):** any active field touching it triggers a refill to 3000 milli-notes if its 60-tick (3.0 s) cooldown is 0; does not require affinity.
- **Echo Mote (`OBJ-025`):** auto-collected when Melody's centre is within 0.6 u; grants once per stage ID; 10 Echo Dust first time; no physics.
- **Coda Perch (`OBJ-029`):** when Melody interacts within 1.2 u and `cooldownRemaining == 0`, if the Coda slot is filled, set `playing = true`, `durationRemaining = 240`, `pulseTimer = 0`; if the Coda slot is empty, emit `CodaSlotEmpty` and change nothing. While playing, Coda emits the Coda-slot instrument's field from the anchor every tick (or a Pulse every 40 ticks) using the normal shape/accent rules; `durationRemaining -= 1` per tick. At 0, set `playing = false`, `durationRemaining = 0`, `cooldownRemaining = 40` (ticks), and decrement cooldown to 0. Re-activation before the cooldown ends is ignored with a soft UI tick. Reset clears `playing`, `durationRemaining` and cooldown; the Coda-slot design itself is never consumed or moved.

## 6. Resource flows, feedback loops and failure behaviour

- **Breath loop:** Play costs 1000 → channel/Pulse → idle 10 ticks/0.5 s → regen 1000 per 16 ticks/0.8 s → cap 3000. Tuner shortens idle to 8 ticks and regen to 13 ticks. Breath Bloom refills to 3000 with 60-tick cooldown. No dead state: regen always eventually fills to 3000.
- **Receiver loop:** matching contact accumulates → activates → active timer refreshed while contact continues → lingers → expires. Wrong-affinity contact resets contact progress and emits dead echo. Latched receivers never expire. Ensemble groups share one refreshed window; a missed window resets only non-latched group members, never the attempt.
- **Motion loop:** receiver activation drives bounded kinematic tweens; all tweens have a fixed tick length and end state; blocked tweens refuse before starting, so no jitter or infinite push loops exist.
- **Failure behaviour:** no health/score fail. Invalid stage data (unreachable Play Pad, unknown object, missing solution, non-integer index) fails validation before build. In-domain arithmetic cap: all positions are clamped to stage bounds ± overlay; overflow is an impossible case guarded by `int` bounds and asserted in tests. Out-of-bounds Melody → Coda Lift. Timer underflow clamped at 0. Conflicting answers: read-only queries return first match by stable receiver ID order; mutation steps run in ID order, so results do not depend on scene object order.

## 7. Balancing parameters and calibration

Every value below is `ASM` unless marked; calibration method is listed. PARAM IDs are referenced by tests and tuning notes.

| PARAM ID | Parameter | Value | Source / owner | Calibration method |
|---|---|---|---|---|
| `PARAM-001` | Tick rate | 20 Hz (50 ms) | `ASM-010` | Determinism test; CPU profile |
| `PARAM-002` | Position precision | 1/1000 u (mu) | `ASM-010` | Boundary tests |
| `PARAM-003` | Walk / climb speed | 4.2 / 2.8 u/s | `mechanics.md` | Playtest traversal timing |
| `PARAM-004` | Breath max / Play cost | 3 notes / 1 note | `mechanics.md` | Playtest spam/relief observation |
| `PARAM-005` | Breath regen | 1 note / 16 ticks (0.8 s) after 10 ticks (0.5 s) idle | `mechanics.md` | Playtest; Tuner tests |
| `PARAM-006` | Tuner regen | 1 note / 13 ticks (0.64 s) after 8 ticks (0.4 s) idle | `mechanics.md` | EditMode test |
| `PARAM-007` | Channel min / max | 0.35 s / 2.5 s (Tuner 3.0 s) | `mechanics.md` | Input tests; feel test |
| `PARAM-008` | Pulse cooldown / wave speed | 0.5 s / 14 u/s | `mechanics.md` | EditMode + feel test |
| `PARAM-009` | Flute base | reach 7.0 u, half-angle 17°, force 8.0 u/s², contact 12 ticks, linger 40 ticks | `mechanics.md` | Playtest reach readability |
| `PARAM-010` | Flute core multipliers | Reed 1.00/1.00/1.00; Bellows 0.85/1.40/1.25; Ocarina 1.25/0.60/0.85 | `mechanics.md` | Coverage + playtest |
| `PARAM-011` | Violin base | reach 9.0 u, half-angle 12°, contact 10 ticks, linger 120 ticks (structure) | `mechanics.md` | Playtest bridge crossing |
| `PARAM-012` | Violin core multipliers | Bow 1.00/1.00/1.00; Spinet 0.70/2.10/1.00; Aeolian 1.25/0.65/0.90 | `mechanics.md` | Coverage + playtest |
| `PARAM-013` | Drum base | radius 5.5 u, impulse 6.0 u/s, latch 160 ticks (8 s) | `mechanics.md` | Playtest push/readability |
| `PARAM-014` | Drum core multipliers | Membrane 1.00/1.00/1.00; Hammer reach 7.0 u / 20° / 1.15; Kettle 1.30/0.90 | `mechanics.md` | Coverage + playtest |
| `PARAM-015` | Piano base | radius 6.5 u, contact 8 ticks, restored 240 ticks (12 s) | `mechanics.md` | Playtest window comfort |
| `PARAM-016` | Piano core variants | Chime 6.5 u aura; Arpeggio 7.5 u / 22° fan; Dulcimer centre +4.0 u, radius 5.0 u | `mechanics.md` | Coverage + playtest |
| `PARAM-017` | Accent multipliers | Amplifier reach ×1.15; Sustainer duration ×1.30; Tuner channel ×1.20 + regen 13 ticks; Focuser potency ×1.20, reach/area ×0.90 | `mechanics.md` | Catalog tests |
| `PARAM-018` | Tune reach | +6% per tier; max Tier III = ×1.18 | `economy.md` | Catalog tests; not required for any lock |
| `PARAM-019` | Play Pad max receiver distance | ≤ 5.0 u, unobstructed | `mechanics.md` | Validator |
| `PARAM-020` | Shortest legal reach | Bellows × Focuser = 5.355 u | `mechanics.md` | Catalog test |
| `PARAM-021` | Ensemble window | 8.0 s tutorial (`LVL-01-03`); 6.0 s default; 10.0 s for `LVL-02-04`, `LVL-03-03`; 12.0 s for `LVL-04-02`/finales | `mechanics.md` | Playtest Round 2 |
| `PARAM-022` | Coda Perch | 12.0 s duration; pulse every 2.0 s; 2.0 s reactivation cooldown; plays only the Coda-slot design | `mechanics.md` | Playtest `LVL-03-03`/`04-02` |
| `PARAM-023` | Ore Cube | 1.5 × 1.5 u; slide 1.5 u in 10 ticks; settle 6 ticks | `mechanics.md` | EditMode; no-overlap tests |
| `PARAM-024` | Hollow Log | roll 2.0 u in 10 ticks; settle 6 ticks; bridge latches on gap alignment | `mechanics.md` | EditMode |
| `PARAM-025` | Sleepbell unfold | 12 ticks (0.6 s); platform width 2.0 u | `mechanics.md` | EditMode + playtest |
| `PARAM-026` | Glider Kite lift | 3.0 u rail at 2.0 u/s (100 mu/tick); latch top | `mechanics.md` | EditMode |
| `PARAM-027` | Echo Fog linger | 2.0 s after channel; opaque while closed | `mechanics.md` | EditMode |
| `PARAM-028` | Coda Lift threshold | 7 ticks unsupported or y < −2.0 u; lift 8 ticks | `mechanics.md` | Playtest fairness |
| `PARAM-029` | Snapshot ring | every 5 ticks; 32 entries; Rewind 100 ticks (5.0 s) | `mechanics.md` | Snapshot tests |
| `PARAM-030` | Chain window | 80 ticks (4.0 s); max 4 steps | `mechanics.md` | Feel test; feedback only |
| `PARAM-031` | Interaction radius / debounce | 1.2 u / 0.3 s (6 ticks at UI layer) | `mechanics.md` | UI + playtest |
| `PARAM-032` | Echo Mote collect radius / dust | 0.6 u / 10 Echo Dust | `economy.md` | Ledger tests |
| `PARAM-033` | Stage first-clear / Study reward | 80 / 60 Echo Dust | `economy.md` | Ledger tests |
| `PARAM-034` | Region finale bonus | 60 Echo Dust after `LVL-01-04`, `02-04`, `03-03` | `economy.md` | Ledger tests |
| `PARAM-035` | Tune / cosmetic costs | Tune 10/20/30 Echo Dust; cosmetics 40/60/80/80/100/120 | `economy.md` | Economy simulator / ledger tests |
| `PARAM-036` | Coda Perch pulse | every 40 ticks (2.0 s) | `mechanics.md` | EditMode |
| `PARAM-037` | Snapshot hash seed | FNV-1a offset basis 2166136261, prime 16777619 over fixed field order | `technical-plan.md` | Replay hash tests |
| `PARAM-038` | Stage/Panel reference | 16 u × 9 u camera view; 1 u = 1 m; max 6 panels per stage | `levels.md`, `ASM-027` | Level validator; camera test |
| `PARAM-039` | Melody collision radius | 0.30 u; cube 1.5 u; wall thickness 0.4–1.0 u | `mechanics.md` | Movement tests |
| `PARAM-040` | Chain pitch ladder | major pentatonic C4–E5, 3 steps above base at full chain | `reward-map.md` | Audio/feel test |

**Calibration method:** EditMode unit tests lock exact values; host replay checks sample stages; prototype and Round 2 playtests calibrate readability and feel. No value is treated as measured until evidence exists.

## 8. Save, checkpoint and simulation continuation

- **Runtime persistence:** the full domain state is kept in memory during a stage; pausing stops ticks. Mid-stage saves occur at **each latched Chord Seal**: the domain writes a checkpoint containing `stageId`, `sealMask`, `moteMask`, `echoDustGrantedMask`, and a canonical reset state for dynamics (Melody at the stage's checkpoint entry point, Breath 3, all non-latched objects initial). Temporary windows, active timers, cubes, perched instruments and chain state are **not** saved; they reset cleanly. This prevents mid-tween corruption and gives a fair resume.
- **Stage resume:** loading a checkpoint restores latched seals (their linked receivers are treated as latched), collected motes, opened permanent gates and checkpoint entry position; all other dynamics restart from stage data. A resumed stage has a fresh `attemptId`.
- **Snapshots:** 32-slot ring in memory only; never written to disk. Rewind scope is the current room attempt since the last checkpoint plus the checkpoint entry; it can restore any snapshot in the last 8 s, defaulting to 5 s.
- **Interruption:** app kill, alt-F4 or power loss leaves the last atomic save; up to the current room's unsaved work is replayed; no Echo Dust is granted until Movement Complete, so no currency can be duplicated or lost.
- **Save schema:** see `technical-plan.md` §4; simulation payload is versioned under `stageCheckpoint.v1`.

## 9. Validation scenarios and expected ranges

Each scenario is executed by EditMode tests in `Game.Tests` and by the host solver `tools/replay_stage.py` for sample stages. Tolerance is zero ticks/hash equality unless stated.

| Val ID | Scenario | Setup | Expected result | Failure signal |
|---|---|---|---|---|
| `VAL-SIM-01` | Gust cone wake | Melody at Play Pad 4.8 u from `OBJ-007` Sleepbell, Flute/Wood, aim at bell, hold Play for 40 ticks | Contact completes on tick 12, receiver ACTIVE, Sleepbell solid by tick 24; state hash matches seed fixture | Activates early/late by ≥1 tick; false positive outside 17°; no activation inside 5.0 u. |
| `VAL-SIM-02` | Affinity negation | Same as VAL-SIM-01 but Flute/Brass (Clockwork) on Sleepbell (Verdant) | 0 activation, 1 dead-echo event per continuous contact, contactTicks reset; Breath spent once | Any activation, repeated dead-echo spam >1 per 0.35 s, or Breath refund. |
| `VAL-SIM-03` | Line-of-sight wall | Flute/Wood at 4.5 u with `OBJ-028` Wave Wall between; then move around | Blocked case: no activation. Clear case: activates on tick 12 | Wall ignored or clear path blocked. |
| `VAL-SIM-04` | Pulse cube two-hit plate | Drum/Brass on Ore Cube; pulse from west twice with 0.5 s cooldown | Cube moves 1.5 u each hit, settles on tick 10 and 6 after; plate latches once; no overlap | Cube overlaps wall/ledge; double plate grant; slide longer than 1.5 u. |
| `VAL-SIM-05` | Resonance bridge + linger | Violin/Brass on Spectral Scaffold from 4.9 u, hold 20 ticks, release | Active on tick 10; stays active 120 ticks after release; crossing during window succeeds; after expiry becomes non-solid | expires early; stays solid forever; validator accepts scaffold with Play Pad >5.0 u. |
| `VAL-SIM-06` | Ensemble window refresh and expiry | Two Bloom targets linked, window 120 ticks (6 s); activate A at t0, B at t+80, then let lapse after refresh | Group starts, refreshes at B, satisfies when both active; a separate run with B at t+130 expires A and resets group without Breath loss | Window not refreshed; expiry latches seal; any penalty ledger change. |
| `VAL-SIM-07` | Snapshot/Rewind determinism | Play 300 ticks with cube move and channel, then Rewind 5 s; compare to snapshot hash | Restored state hash equals snapshot at tick 200; Breath and positions exact; next 100 ticks identical to original run | Hash mismatch; channel/pulse survives Rewind; reward/ledger changed. |
| `VAL-SIM-08` | Coda Perch four-signature finale | `LVL-04-02` layout; Melody Satchel `[Whistlewood Bellows Flute, Lumen Quartz Bow Violin, Brass Membrane Drum]`, Coda slot `[Velvet Reed Chime Piano]`; run the 8-step canonical seed using the two Coda Perches | Coda's fixed-anchor Bloom refreshes each Keepsake while active; Melody's three instruments activate the remaining locks inside the 12.0 s shared window; S1-S3 latch; Crown completes; Coda consumes no Breath | Perch consumes Breath; Coda-slot design playable by Melody; window impossible despite seed; pulse cadence drifts. |
| `VAL-SIM-09` | Optional stress for repeatability | 100 repeated runs of the `LVL-01-03` and `LVL-02-04` seeds on two device classes | All 100 state hashes identical per seed; 0 asynchronous divergences | Any differing hash or timing. |

**Test count note:** `VAL-SIM-09` is the repeatability gate (100 runs × 2 seeds × 2 device classes). The Standard preset does not require economy simulators; the ledger balance is verified by deterministic totals and unit tests in `economy.md` and `test-notes.md`.
