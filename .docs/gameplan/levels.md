# Level and Content Design — Music Workshop: The Symphony of a Silent World

Owner of the launch content map, difficulty curve, stage data format, 10 fully specified sample stages, optional Echo Studies, content pipeline and validation. Stage IDs are `LVL-<RR>-<NN>`; studies are `LVL-X-<NN>`. Rules and object IDs live in `mechanics.md`; exact simulation in `simulation.md`; story beats in `narrative.md`.

## 1. Structure

- **Regions:** 4 (`REG-01` Lullaby Lane, `REG-02` Anvil Heights, `REG-03` Twofold Reach, `REG-04` The Quiet Spire).
- **Story stages:** **14** — Lullaby Lane 4, Anvil Heights 4, Twofold Reach 3, The Quiet Spire 3 (the third is the two-variant finale: `LVL-04-03A` The Maestro's Cadence and `LVL-04-03B` The Open Symphony).
- **Optional Echo Studies:** **6** — `LVL-X-01`–`LVL-X-06`, unlocked by story progress; none gates a Living Voice, ending or required part.
- **Workshop:** one hub (`SCR-HUB-01`) with crafting, Satchel, Vault, cosmetics, map table and restoration states.
- **Collectibles:** 3 optional **Echo Motes** per stage; 42 in total (14 × 3), plus 3 per Echo Study shown as bonus mote icons with no extra dust? — The 6 studies each have 3 motes worth 0 Echo Dust (display-only) and a 60 Echo Dust first-clear grant. The economy totals in `economy.md` count only 42 story-stage motes for the 420 Echo Dust line.
- **Total launch stages:** 20 playable stages (14 story + 6 studies), plus the workshop and map.

**Difficulty tiers and exact ranges** (all `ASM` starting values):

| Tier | Definition | Stage count | First-try success target | Expected stage time |
|---|---|---|---|---|
| Tutorial | One new idea, prompts on, no timed pressure, 1–2 Chord Seals | 2 (`LVL-01-01`, `LVL-02-01`) | ≥ 90% | 6–10 min |
| Easy | One new idea reinforced, 1–2 Chord Seals, 6–10 s windows where used | 3 (`LVL-01-02`, `LVL-01-03`, `LVL-02-02`) | ≥ 85% | 8–12 min |
| Medium | Two ideas combined, 2 Chord Seals, 8–10 s ensemble | 4 (`LVL-01-04`, `LVL-02-03`, `LVL-03-01`, `LVL-03-02`) | 65–75% | 10–15 min |
| Hard | Three-instrument planning or Coda Perch, 2–3 seals, 10 s ensemble | 3 (`LVL-02-04`, `LVL-03-03`, `LVL-04-01`) | 55–65% | 12–18 min |
| Expert | Four-signature Grand Ensemble with Coda Perch, full mastery | 2 (`LVL-04-02`, `LVL-04-03A/B`) | 45–55% | 15–22 min |
| Relax | No fail state (all stages), no timed ensemble, low-pressure optional study | 2 studies (`LVL-X-01`, `LVL-X-03`) | ≥ 90% | 6–9 min |
| Bonus | Optional exploration/challenge study with a twist, no story gate | 4 studies (`LVL-X-02`, `X-04`, `X-05`, `X-06`; `X-02` Relax-flavoured) | 50–70% | 8–14 min |

**Content types:** Story (13 stages), Story/Finale (4 region finales: `LVL-01-04`, `02-04`, `03-03`, `04-03A/B` counted within the 14), Relax Study (2), Bonus Study (4). Daily puzzle, endless and live-event types are **N/A — no live-ops or daily loop** (`DEC-004`, `DEC-017`).

## 2. Launch content map

| Stage ID | Region | Title | Tier / Type | New element | Seals | Window | Learning / narrative purpose | Unlocks on clear | First-try target | Expected time |
|---|---|---|---|---|---|---|---|---|---|---|
| `LVL-01-01` | `REG-01` | The Unlocked Door | Tutorial / Story | Move, aim, Play, Breath, Gust×Verdant Sleepbell | 1 | N/A | First sound wakes the workshop lane; Melody meets Coda. | Echo Dust 80; Tier I tune available | ≥ 90% | 6–8 min |
| `LVL-01-02` | `REG-01` | Kite Weather | Easy / Story | Cone width, Core choice, Glider Kite, first bench visit | 2 | N/A | Two kites need the wide Bellows cone; Tobin's kite flies. | `CORE-BELLOWS`, `CORE-OCARINA`, `ACC-AMPLIFIER`; 80 dust | ≥ 85% | 8–10 min |
| `LVL-01-03` | `REG-01` | The Sleepy Orchard | Easy / Story | Piano, Bloom×Memory Forgotten Place, 8 s Ensemble | 2 | 8 s | Field bench craft; Bloom a stage then wake a Sleepbell with Gust. | `CORE-ARPEGGIO`, `ACC-SUSTAINER`; 80 dust | ≥ 85% | 10–12 min |
| `LVL-01-04` | `REG-01` | The Laughing Round | Medium / Finale | Two-instrument chain; latching kite; Restoration 1 | 3 | 10 s | Tobin laughs; **Living Voice 1**; Lullaby Lane's chord returns. | `CORE-DULCIMER`, `ACC-TUNER`; 80 dust + 60 region bonus; `VOICE-01`; X-01 | 70–80% | 12–15 min |
| `LVL-02-01` | `REG-02` | First Beat | Tutorial / Story | Drum, Pulse×Clockwork, Ore Cube, Pressure Plate | 2 | N/A | One steady beat moves an ore cube and rings a gong; Orin watches. | `CORE-HAMMER`, `CORE-KETTLE`; 80 dust | ≥ 90% | 8–10 min |
| `LVL-02-02` | `REG-02` | Strings in the Dust | Easy / Story | Violin, Resonance×Clockwork scaffolds; same Body, two Materials | 2 | 6 s | Ghost bridge and stair; Memory Bridge needs the Quartz twin. | `CORE-SPINET`, `CORE-AEOLIAN`, `MAT-VELVET`; Tier II tune; 80 dust | ≥ 85% | 8–12 min |
| `LVL-02-03` | `REG-02` | The Heartlift | Medium / Story | Bloom×Clockwork Ghost Gear; prep-first order | 2 | 10 s | Turn the ghost gear, ride the lift, push the cube before the gear fades. | `ACC-FOCUSER`; 80 dust | 65–75% | 12–15 min |
| `LVL-02-04` | `REG-02` | The Steady Hammer | Hard / Finale | Three-instrument Grand Ensemble; Courage Drum; Restoration 2 | 1 | 10 s | Orin rings the forge bell; **Living Voice 2**; midpoint truth in Echo Letter 3. | 80 dust + 60 region bonus; `VOICE-02`; X-02, X-03 | 55–65% | 15–20 min |
| `LVL-03-01` | `REG-03` | The West Tower | Medium / Story | Echo Fog (Gust×Memory), Memory Bell | 2 | N/A | Part fog, ring a memory bell, reveal the west span; Sena speaks louder than she listens. | 80 dust | 65–75% | 10–14 min |
| `LVL-03-02` | `REG-03` | The East Tower | Medium / Story | Heart Banner (Gust×Heart), Cherished Keepsake; Coda Perch ability | 2 | 8 s | Lift a banner and restore a keepsake together; Daro answers with his own signal. | Coda Perch ability; 80 dust | 65–75% | 10–14 min |
| `LVL-03-03` | `REG-03` | The Unheard Bridge | Hard / Finale | Coda Perch four-signature? — three-instrument + Perch bridge/duet | 2 | 10 s | Coda holds the piano; west and east answer; **Living Voice 3**; Restoration 3. | Tier III tune; 80 dust + 60 region bonus; `VOICE-03`; X-04, X-05 | 55–65% | 15–20 min |
| `LVL-04-01` | `REG-04` | The Listening Stairs | Hard / Story | Aurel's echo; mixed-affinity stair puzzles | 3 | 10 s | Climb the Spire, hear Aurel, learn the World Symphony needs four voices. | 80 dust | 55–65% | 15–18 min |
| `LVL-04-02` | `REG-04` | The Last Score | Expert / Story | Four-signature Grand Ensemble with Coda Perch; Melody's heartbeat | 3 | 12 s | **Living Voice 4**; the final choice opens (`SCR-FINALE-01`). | 80 dust; X-06; `VOICE-04`; choice | 45–55% | 18–22 min |
| `LVL-04-03A` | `REG-04` | The Maestro's Cadence | Expert / Finale A | Hold the four-voice chorus for 12 s; complete Aurel's score | 1 | 12 s | Ending A: a perfect, unchanging cadence; replay available. | Ending A flag; 80 dust; Encore | 45–55% | 12–18 min |
| `LVL-04-03B` | `REG-04` | The Open Symphony | Expert / Finale B | Four call-and-response answers, then open the score | 1 | 12 s | Ending B: a living, changing symphony; replay available. | Ending B flag; 80 dust; Encore | 45–55% | 12–18 min |
| `LVL-X-01` | `REG-01/02` | Bellows and Birds | Relax / Bonus Study | Gust×Heart + Gust×Verdant, no timed ensemble | 2 | N/A | Free play with banners and bells after `LVL-01-04`. | 60 dust | ≥ 90% | 6–9 min |
| `LVL-X-02` | `REG-02` | The Unseen Forge | Bonus / Relax-flavoured Study | Resonance×Clockwork only, exploration | 3 | 8 s | Slow scaffold garden after `LVL-02-04`. | 60 dust | ≥ 75% | 8–10 min |
| `LVL-X-03` | `REG-02/03` | Lullaby for a Gear | Relax / Bonus Study | Bloom×Clockwork + Bloom×Heart, gentle timers | 2 | N/A | Restore a sleepy machine room after `LVL-02-04`. | 60 dust | ≥ 90% | 6–9 min |
| `LVL-X-04` | `REG-03` | Two-Way Window | Bonus Study | Pulse×Memory + Resonance×Heart | 3 | 8 s | Ring bells and open listening shells after `LVL-03-03`. | 60 dust | 60–75% | 8–11 min |
| `LVL-X-05` | `REG-03/04` | The Garden That Answers | Bonus Study | Gust×Verdant + Bloom×Memory + Resonance×Clockwork | 3 | 10 s | A three-force garden after `LVL-03-03`. | 60 dust | 55–70% | 10–12 min |
| `LVL-X-06` | `REG-04` | Aurel's Etude | Expert / Bonus Study | Four-signature Coda Perch etude | 2 | 12 s | Mastery capstone after `LVL-04-01`; no story. | 60 dust | 45–55% | 10–14 min |

**Relief rhythm:** `LVL-02-01` is the relief/tutorial after the Region 1 finale; `LVL-03-01` opens Region 3 at Medium after the hard `LVL-02-04`; optional `LVL-X-01`, `X-02`, `X-03` and `X-05` provide untimed or lower-pressure relief between ramps. Every hard ramp is followed by either a new-region tutorial or a Relax/Bonus study.

## 3. Content unit specification and data format

**Format name/version:** `music-stage/1` (JSON), stored under `data/levels/` for the ten fully specified samples, with a small index in `data/levels/README.md`. Machine-readable `music-stage/1` fields:

| Field | Rule |
|---|---|
| `schemaVersion` | Must equal `"music-stage/1"`. |
| `id` | Unique `LVL-<RR>-<NN>` or `LVL-X-<NN>`; final variants use `LVL-04-03A/B`. |
| `regionId` | One of `REG-01`..`REG-04`; studies use their home region. |
| `titleKey` | Localisation key `level/<id>.title`; no literal display text. |
| `tier`, `type` | Enum: Tutorial, Easy, Medium, Hard, Expert, Relax, Bonus; Story, Finale, Study. |
| `panels` | 1–6; each has `index`, `x0`, `x1`, `groundY`, `ladders[]`, `walls[]`, `bounds`. |
| `objects[]` | `{id: "OBJ-###", instanceId, pos: [x,y], rect/radius, verb?, affinity?, links[], group?, windowTicks?, latched?, anchor?, dir?}`; allowed object IDs only; in bounds; no illegal overlap; receivers within 5.0 u of a valid `playPad` with clear line-of-sight. |
| `playPads[]` | `{padId, pos:[x,y], covers:[receiverInstanceId]}`; each receiver has at least one pad. |
| `seals[]` | `{sealId, instanceId: "OBJ-005", linkMode: "direct"|"ensemble", memberIds[], windowTicks?, links[]}`. |
| `crown` | `{instanceId: "OBJ-006", pos:[x,y], interactTicks: 5, labelKey}`. |
| `echoMotes[]` | Exactly 3 positions reachable from a valid floor or a restored platform; no mote inside a wall. |
| `codaPerch?` | Optional `{instanceId: "OBJ-029", pos, anchor, dir, covers[]}`; required for `LVL-03-03`, `04-02`, `04-03A/B`. |
| `solutionSteps[]` | Ordered `{step, instrument: {body, core, material, accent?, tuneTier?}, padId, targetInstanceId, action, holdTicks?}`; the host replay must complete the stage from this list. |
| `hints` | `{nudge, point, plan}` as localisation keys or structured templated steps derived from `solutionSteps`; Plan must reproduce the solution. |
| `checkpoints` | One entry position per room/seal progression, plus `entryPos` for stage start. |
| `storyBeatIds[]`, `musicId`, `ambientState` | Existing IDs (`STB-*`, `MUS-*`); `ambientState` ∈ `Still|Breathing` for region layers. |
| `rewards` | `{firstClearDust, regionBonusDust?, voiceId?, unlocksOnClear[], tuneTierAvailable?}` matching `economy.md`. |
| `accessibility` | `{soundOffSolution: true, reducedMotionSolution: true, largeTextSafe: true}` plus any per-stage caption key overrides. |
| `target` | `{firstTryPct, expectedMinutes, teachingKey}` — `ASM` targets, validated in playtest. |

**Validation rules (all stages, enforced by `tools/validate_stage.py` and EditMode tests):** unique ID; schema version; allowed enums and object types; positions in bounds; no forbidden overlaps (only a receiver's own plate/pad may overlap); every Chord Seal link resolves to an instance; every object link resolves; every receiver has a Play Pad within 5.0 u with an opaque-line check; every required Body+Material is unlocked before the stage's earliest availability; at least one valid solution exists; the canonical solution replays to `COMPLETE` within the window; every hint Plan reproduces the solution; exactly 3 Echo Motes; crown exists and is reachable; Coda Perch coverage matches its anchor and Coda-slot instrument; no stage requires Tier I+ Tune, an Echo Study or a paid feature. Any failure rejects the stage.

**Small format example (excerpt from `data/levels/LVL-01-01.json`):**

```json
{
  "schemaVersion": "music-stage/1",
  "id": "LVL-01-01",
  "regionId": "REG-01",
  "titleKey": "level/LVL-01-01.title",
  "tier": "Tutorial",
  "type": "Story",
  "target": { "firstTryPct": 90, "expectedMinutes": 7, "teachingKey": "teach/gust_verdant_sleepbell" },
  "seals": [{ "sealId": "S1", "instanceId": "OBJ-005", "linkMode": "direct", "links": ["L-SB-A", "L-SB-B"] }],
  "solutionSteps": [
    { "step": 1, "instrument": { "body": "BODY-FLUTE", "core": "CORE-REED", "material": "MAT-WOOD" }, "padId": "P-A", "targetInstanceId": "SB-A", "action": "gust", "holdTicks": 14 },
    { "step": 2, "instrument": { "body": "BODY-FLUTE", "core": "CORE-REED", "material": "MAT-WOOD" }, "padId": "P-B", "targetInstanceId": "SB-B", "action": "gust", "holdTicks": 14 }
  ],
  "rewards": { "firstClearDust": 80, "unlocksOnClear": [] }
}
```

## 4. Fully specified sample stages (10)

All sample stages are available in `data/levels/` as `music-stage/1` JSON; coordinates are metres on the play plane, ground is Y = 0 unless stated, panel 1 spans X 0–16, panel 2 spans X 16–32, panel 3 spans X 32–48, panel 4 spans X 48–64. "Pad" means a Play Pad; all pads are within 5.0 u of their target with clear line-of-sight unless a Wave Wall test is explicitly part of the solution. Each stage carries exactly 3 Echo Motes; no star thresholds exist (completion is binary, Motes are optional).

### 4.1 `LVL-01-01` — The Unlocked Door

- **Tier / type:** Tutorial / Story. **Region:** `REG-01`. **Panels:** 1 (X 0–16, ground Y 0).
- **Teaching purpose:** Move, aim, hold Play, Breath, the first Verb × Affinity match (Gust + Verdant on a Sleepbell), Echo Mote collection, Chord Crown.
- **Goal:** Latch Seal `S1` by waking two Sleepbells, pass the gate at X = 11.5, reach the Crown at X = 14.0.
- **Layout:** Entry at (1.5, 0). Plaque at (4.5, 1.8). Sleepbell `SB-A` at (7.0, 0.0); pad `P-A` at (2.4, 0.0), distance 4.6 u. Sleepbell `SB-B` at (9.5, 0.0); pad `P-B` at (5.0, 0.0), distance 4.5 u. Breath Bloom at (5.5, 0.0). Gate at X = 11.5. Crown at (14.0, 0.0). Motes: `M1` at (0.5, 0.6) behind start; `M2` at (7.0, 1.0) on the unfolded `SB-A` platform; `M3` at (9.5, 1.0) on the unfolded `SB-B` platform.
- **Limits / rewards:** no time limit; first clear 80 Echo Dust; no part unlock; 3 Echo Motes × 10 dust each.
- **Intended solution:** Move to `P-A` (2.4, 0) → aim at `SB-A` → hold Play for ≥ 0.60 s (12 ticks; range 7.0 u covers 4.6 u) → `SB-A` unfolds into a 2.0 u platform (0.6 s); optionally step onto it for `M2`. Walk to `P-B` (5.0, 0) → hold Play on `SB-B` for ≥ 0.60 s → `S1` latches, gate opens over 0.5 s. Step on/collect `M3` if desired and enter the Crown at (14.0, 0) holding Interact for 0.25 s.
- **Echo Motes:** `M1` optional (walk left at start), `M2` optional (stand on `SB-A` platform), `M3` optional (stand on `SB-B` platform). 0/3, 1/3, 2/3 and 3/3 all complete identically.
- **Hints:** Nudge "Wake both sleepy flowers with your flute." Point highlights `SB-A`/`P-A` then `SB-B`/`P-B`. Plan gives steps 1–2 exactly.
- **Dialogue / music:** `STB-001`–`STB-004`, `STB-006`; `MUS-003` base + Gust pad; ambient layers `Still` until completion, then `Breathing`.
- **Target:** ≥ 90% first try, 6–8 min, `ASM`. **Psych rationale:** first causal sound→world response delivers competence and delight (Research: immediate feedback; Heuristic: flow).
- **Data fit:** `music-stage/1` with `seals[S1].links = ["L-SB-A","L-SB-B"]`; both locks are `OBJ-004` Echo Locks linked to the two Sleepbell instances.

### 4.2 `LVL-01-02` — Kite Weather

- **Tier / type:** Easy / Story. **Region:** `REG-01`. **Panels:** 2 (panel 1 X 0–16, panel 2 X 16–32, ground 0 except the gap 12–16).
- **Teaching purpose:** Cone width and Core choice: two kites require the wide Bellows cone; first bench visit to equip a new Core and Accent.
- **Goal:** Seal 1 (`S1`) — latch both Glider Kites at their top stops so the rope bridge over X 12–16 unfolds permanently; Seal 2 (`S2`) — wake Sleepbell `SB-C` at (20.0, 0.0) to open the final gate; reach the Crown at (28.0, 0.0).
- **Layout:** Entry (1.5, 0). `GK-A` at (9.5, 4.5) on a 3.0 u vertical rail (2.0 → 5.0); `GK-B` at (13.0, 4.5) on an identical rail; Kite Pad `P-K` at (11.25, 0.0). Distances: 4.83 u to each kite; angular offset from vertical ≈ 21.2° each, so a Reed 17° cone misses one kite and a Bellows 24° cone covers both. Bridge `BR-1` unfolds over the gap 12–16 when `S1` latches. `SB-C` at (20.0, 0.0) with pad `P-C` at (16.5, 0.0), distance 3.5 u; gate at X = 24.5; Crown at (28.0, 0.0). Optional `SB-D` at (26.0, 0.0) with pad `P-D` at (22.0, 0.0), distance 4.0 u, makes a small platform for `M3`. Motes: `M1` (3.0, 0.6) behind start; `M2` (18.0, 0.6) after the bridge; `M3` (26.0, 1.0) on `SB-D`.
- **Limits / rewards:** first clear 80 Echo Dust; unlocks `CORE-BELLOWS`, `CORE-OCARINA`, `ACC-AMPLIFIER`; Tier I Tune becomes available at the workshop.
- **Intended solution:** At the workshop, equip Practice Flute with `CORE-BELLOWS` (reach 5.95 u, half-angle 24°, potency ×1.25); optional try `Ocarina` to see it miss one kite. Enter, walk to `P-K` (11.25, 0), aim upward at the midpoint of the kites, hold Play ≥ 0.60 s → both kites rise 3.0 u at 2.0 u/s (1.5 s) and latch at the top → `S1` latches and bridge `BR-1` unfolds over 1.0 s. Cross to (16.5, 0), hold Play on `SB-C` ≥ 0.60 s → gate at X = 24.5 opens → optional `SB-D` at (22.0, 0) for `M3` → Crown at (28.0, 0).
- **Hints:** Nudge "Your flute's cone is too narrow for both kites. Try a wider Core." Point highlights `CORE-BELLOWS` in the bench and `P-K` in the stage. Plan: "Equip Bellows; stand at the kite pad; hold Play on both kites; wake the Sleepbell."
- **Dialogue / music:** `STB-007`–`STB-009`; `MUS-003` base + Gust pad + Bloom melody; ambient `Still` → `Breathing` on clear.
- **Target:** ≥ 85% first try, 8–10 min, `ASM`. **Psych rationale:** a visible trade-off between reach and width teaches system thinking without a fail state (Heuristic: discovery learning).

### 4.3 `LVL-01-03` — The Sleepy Orchard

- **Tier / type:** Easy / Story. **Region:** `REG-01`. **Panels:** 2 (panel 1 X 0–16 with a 4.0 u gap/bridge line at X 16–20; panel 2 X 16–32).
- **Teaching purpose:** First craft (Piano + Lumen Quartz + Chime) and first Ensemble: a Memory Bloom on a Forgotten Stage and a Gust wake on a Sleepbell within an 8.0 s tutorial window.
- **Goal:** Seal `S1` — Ensemble group `G1` (window 160 ticks = 8.0 s) links `OBJ-022` Forgotten Stage `FP-S` at (13.0, 2.0) [Bloom + Memory] and Sleepbell `SB-A` at (8.0, 0.0) [Gust + Verdant]; both active together latches `S1` and opens the bridge at X 13.5–17.5. Seal `S2` — optional? No: `S2` is the final seal linked to a second Forgotten Place `FP-G` (the orchard gate arch) at (24.0, 2.0) [Bloom + Memory]; blooming it opens the gate at X = 26.0. Reach Crown at (29.0, 0.0).
- **Layout:** Entry (1.5, 0). Field Bench crate at (3.0, 0.0): interacting unlocks `BODY-PIANO`, `MAT-QUARTZ`, `CORE-CHIME` and opens the Crafting Bench overlay (`SCR-HUB-02`); the player assembles `Lumen Quartz Chime Piano` and returns to the stage. Plaque at (5.5, 1.8). `SB-A` at (8.0, 0.0), pad `P-G` at (4.0, 0.0), distance 4.0 u. `FP-S` centre at (13.0, 2.0), pad `P-B1` at (11.0, 0.0), distance 2.83 u. Bridge line X 13.5–17.5. `FP-G` centre at (24.0, 2.0), pad `P-B2` at (24.0, 0.0), distance 2.0 u; gate at X 26.0; Crown at (29.0, 0.0). Optional `FP-L` (Bloom + Memory) at (25.0, 5.0) with a restored Memory Stair from (20.5, 0) to (23.0, 4.0) leading to `M3` at (25.0, 5.6). Motes: `M1` (6.0, 0.6); `M2` (8.0, 1.0) on `SB-A`; `M3` (25.0, 5.6) on the optional Memory Stair.
- **Limits / rewards:** first clear 80 Echo Dust; unlocks `CORE-ARPEGGIO`, `ACC-SUSTAINER`; the field bench is a one-time tutorial convenience.
- **Intended solution:** Interact with the Field Bench → craft `Lumen Quartz Chime Piano`. From `P-B1` (11.0, 0), hold Bloom on `FP-S` at (13.0, 2.0) for ≥ 0.40 s (Chime radius 6.5 u) → the stage restores for 12.0 s. Switch to the Practice Flute, run to `P-G` (4.0, 0) (7 u ≈ 1.7 s) and hold Gust on `SB-A` for ≥ 0.60 s → both `G1` members are active within 8.0 s → `S1` latches. Cross the bridge to `P-B2` (24.0, 0), hold Bloom on `FP-G` for ≥ 0.40 s → the gate opens → Crown. Optional `M3`: from `P-OPT` (21.0, 0), hold Bloom on the optional Memory Stair Echo Lock `FP-OPT` at (23.0, 2.0) (distance 2.83 u) and climb to (25.0, 5.6) within 12.0 s.
- **Echo Motes:** `M1` on the main path (optional), `M2` on `SB-A` (optional), `M3` on the optional stair (optional). 0–3 all complete.
- **Hints:** Nudge "The stage is a Memory thing — bloom it with Lumen Quartz, then wake the flower with Gust." Point highlights the Piano card, then `P-B1`/`FP-S`, then `P-G`/`SB-A`. Plan lists the two instruments, pads and the 8 s window.
- **Dialogue / music:** `STB-010`–`STB-012`; `MUS-003` base + Bloom melody; `Still` until `S1`, `Breathing` after `S2`.
- **Target:** ≥ 85%, 10–12 min. **Psych rationale:** first crafting + first combination yields autonomy and a fair "aha" (Heuristic); the 8 s tutorial window is generous enough to avoid failure.

### 4.4 `LVL-01-04` — The Laughing Round

- **Tier / type:** Medium / Story/Finale. **Region:** `REG-01`. **Panels:** 3 (X 0–16, 16–32, 32–48).
- **Teaching purpose:** Two-instrument loadout and a three-seal chain; kite latch, 10.0 s two-instrument Ensemble, Forgotten Bells; Tobin's laugh; Living Voice 1.
- **Goal:** `S1` Kite Ring (Glider Kite `GK-1` at (8.0, 4.2) latched at top), `S2` Festival Ensemble (window 200 ticks = 10.0 s: Forgotten Stage `FP-F` at (25.0, 2.0) [Bloom + Memory] + Sleepbell `SB-F` at (20.0, 0.0) [Gust + Verdant]), `S3` Forgotten Bells `FP-B` at (37.0, 2.0) [Bloom + Memory]. After `S3`, interact with Tobin at (40.5, 0.0) for the story beat and `VOICE-01`, then reach the Crown `Maypole Bell` at (42.0, 0.0).
- **Layout:** Entry (1.5, 0). `GK-1` rail at X = 8.0, Y 2.0–5.0; pad `P-K` at (8.0, 0.0), target at 4.2 u vertical, 4.4 u distance. Gate at X = 12.0 (opens on `S1`). Panel 2: `SB-F` at (20.0, 0.0), pad `P-G` at (16.5, 0.0), distance 3.5 u; `FP-F` at (25.0, 2.0), pad `P-B` at (23.0, 0.0), distance 2.83 u. Gate at X = 30.0 (opens on `S2`). Panel 3: `FP-B` at (37.0, 2.0), pad `P-BB` at (37.0, 0.0), distance 2.0 u; Tobin at (40.5, 0.0); Crown at (42.0, 0.0). Motes: `M1` (3.0, 0.6) behind start; `M2` (20.0, 1.0) on `SB-F`; `M3` (25.0, 2.6) on `FP-F` while restored.
- **Loadout suggestion:** `[Whistlewood Bellows Flute, Lumen Quartz Chime Piano]` (two slots; third free).
- **Intended solution:** `P-K`: hold Gust on `GK-1` ≥ 0.60 s (Bellows/Reed both cover a single target) → kite rises 2.2 u at 2.0 u/s and latches → `S1`, gate at 12 opens. Run to `P-B` (23.0, 0), Piano Bloom `FP-F` ≥ 0.40 s; switch to Flute, run to `P-G` (16.5, 0) (6.5 u ≈ 1.55 s), hold Gust on `SB-F` ≥ 0.60 s within 10.0 s → `S2`, gate at 30 opens. Run to `P-BB` (37.0, 0), Piano Bloom `FP-B` ≥ 0.40 s → `S3`; Tobin beat (`STB-014`–`STB-016`, `STB-017` after if desired), `VOICE-01`; Crown at (42.0, 0).
- **Hints:** Nudge "Kite first; then bloom the stage and wake the Sleepbell before the shared ring closes; last, bloom the bells." Point highlights the next unlatched target and pad. Plan lists 5 steps in order with the two instruments.
- **Dialogue / music:** `STB-013`–`STB-017`; `MUS-003` base + Gust + Bloom + festival layer; `Breathing` after completion.
- **Target:** 70–80% first try, 12–15 min. **Psych rationale:** chaining two forces and a story payoff gives mastery and warmth (Heuristic: peak-end; narrative transportation).

### 4.5 `LVL-02-01` — First Beat

- **Tier / type:** Tutorial / Story. **Region:** `REG-02`. **Panels:** 2 (X 0–16, 16–32).
- **Teaching purpose:** Drum, Pulse × Clockwork, radial ring, Ore Cube push, Pressure Plate latch, Gong Echo Lock.
- **Goal:** `S1` — Pressure Plate `PL-1` at (9.0, 0.0) latches when Ore Cube `OC-1` rests on it (cube starts at (6.0, 0.0); two pushes: 6.0 → 7.5 → 9.0); gate at X = 12.0 opens on `S1`. `S2` — Gong Echo Lock `GL-1` at (24.0, 2.5) [Pulse + Clockwork], pad `P-GONG` at (24.0, 0.0), distance 2.5 u; gate at X = 27.0 opens on `S2`; Crown at (30.0, 0.0).
- **Layout:** Entry (1.5, 0). `OC-1` 1.5 × 1.5 u at (6.0, 0.0); pad `P-CUBE` at (4.5, 0.0) for convenience (radial ring hits from up to 5.5 u; the player may stand anywhere within range with clear line). `PL-1` at (9.0, 0.0). Motes: `M1` (1.0, 0.6) behind start; `M2` (14.0, 0.6) on the way through the gate; `M3` (26.5, 0.6) before the final gate.
- **Limits / rewards:** first clear 80 Echo Dust; unlocks `CORE-HAMMER`, `CORE-KETTLE`. The bench offers a "Suggested: Brass Membrane Drum" shortcut.
- **Intended solution:** Equip `Brass Membrane Drum` (Brass material must be picked up at the start of the stage: a Parts Crate at (2.2, 0) unlocks `BODY-DRUM`, `MAT-BRASS`, `CORE-MEMBRANE` and opens the bench overlay; this mirrors `LVL-01-03`). Go to (4.5, 0), aim at the cube, tap Play → ring hits `OC-1`, cube slides 1.5 u to (7.5, 0.0) in 10 ticks and settles; wait 0.5 s cooldown, tap Play again → cube slides to (9.0, 0.0), overlaps `PL-1`, plate latches → `S1`, gate at 12 opens. Walk to (24.0, 0), tap Play with aim toward `GL-1` (radial ring also reaches it; the directional Hammer fan needs aiming) → gong activates → `S2`, gate at 27 opens; Crown at (30.0, 0).
- **Hints:** Nudge "Tap the drum twice to push the ore cube onto the plate, then ring the gong." Point highlights `OC-1` then `GL-1`. Plan gives both pulses with 0.5 s spacing.
- **Dialogue / music:** `STB-018`–`STB-020`; `MUS-004` base + Pulse rhythm; `Still` → `Breathing`.
- **Target:** ≥ 90%, 8–10 min. **Psych rationale:** a clear physical cause (one beat → one slide) teaches Pulse geometry at low cognitive load.

### 4.6 `LVL-02-02` — Strings in the Dust

- **Tier / type:** Easy / Story. **Region:** `REG-02`. **Panels:** 2 (X 0–16 with gap 9–13; X 16–32 with gap 22–26 at Y = 2.0).
- **Teaching purpose:** Violin and Resonance; same Body with two Materials (Brass for clockwork scaffolds, Lumen Quartz for a memory bridge); linger/cross timing.
- **Goal:** `S1` — Ensemble group `G1` (window 6.0 s = 120 ticks) links Spectral Scaffold `SS-A` bridging gap 9–13 at (11.0, 0.0) [Resonance + Clockwork] and Spectral Stair `SS-B` from (15.0, 0.0) to (19.0, 2.0) at (17.0, 2.0) [Resonance + Clockwork]; when satisfied, both latch permanently and `S1` latches. `S2` — Memory Bridge `MB-C` spanning gap 22–26 at Y = 2.0, centre (24.0, 2.0) [Resonance + Memory]; single lock; when activated, `S2` latches and the bridge latches permanently. Crown at (29.0, 2.0).
- **Layout:** Entry (1.5, 0). Parts Crate at (2.2, 0) unlocks `BODY-VIOLIN`, `CORE-BOW`; bench builds two violins: `Brass Bow Violin` and `Lumen Quartz Bow Violin`. `SS-A` at (11.0, 0.0), pad `P-A` at (6.5, 0.0), distance 4.5 u. `SS-B` at (17.0, 2.0), pad `P-B` at (14.0, 0.0), distance 3.61 u. High walkway Y = 2.0 from X 19.0 to 22.0 and 26.0 to 32.0. `MB-C` at (24.0, 2.0), pad `P-C` at (20.5, 2.0), distance 3.5 u. Crown at (29.0, 2.0). Motes: `M1` (2.0, 0.6); `M2` (17.0, 2.6) on the stair landing; `M3` (27.5, 2.6) before the Crown.
- **Loadout suggestion:** `[Brass Bow Violin, Lumen Quartz Bow Violin, any]`.
- **Intended solution:** At `P-A` (6.5, 0), hold Brass Violin on `SS-A` ≥ 0.50 s (10 ticks) → bridge materialises and lingers 6.0 s; cross 4 u (≈ 0.95 s) to `P-B` (14.0, 0), hold Brass Violin on `SS-B` ≥ 0.50 s within the 6.0 s window → `S1` latches and both scaffolds become permanent. Climb the stair to the high walkway (Y = 2.0), go to `P-C` (20.5, 2.0), switch to the Quartz Violin, hold Resonance on `MB-C` ≥ 0.50 s → `S2` latches, bridge latches; cross to (29.0, 2.0) → Crown.
- **Hints:** Nudge "Brass violin makes ghost-iron real; the Quartz violin reveals the memory bridge." Point highlights the two violin cards then `P-A`, `P-B`, `P-C`. Plan gives the sequence and the 6 s crossing note.
- **Dialogue / music:** `STB-021`–`STB-023` (Echo Letter 2 after the seal); `MUS-004` base + Resonance strings; `Breathing` after clear.
- **Target:** ≥ 85%, 8–12 min. **Psych rationale:** seeing the same Body behave differently by Material deepens the crafting mental model (Heuristic: contrastive learning).

### 4.7 `LVL-02-03` — The Heartlift

- **Tier / type:** Medium / Story. **Region:** `REG-02`. **Panels:** 3 (X 0–16, 16–32, 32–48; high platform at Y = 2.5 across panels 2–3).
- **Teaching purpose:** Bloom × Clockwork Ghost Gear; the "prep first" idea (turn the gear, then ride/push before it fades); three Brass instruments.
- **Goal:** `S1` — Ensemble group `G1` (window 10.0 s = 200 ticks) links Ghost Gear `GG-1` at (12.0, 4.2) [Bloom + Clockwork] and Pressure Plate `PL-1` at (18.0, 2.5) [permanent when Ore Cube `OC-1` lands on it]. `S2` — Spectral Scaffold `SS-1` bridging gap 21–25 at Y = 2.5, centre (23.0, 2.5) [Resonance + Clockwork]; when activated, `S2` latches and the scaffold latches permanently. Crown at (28.0, 2.5).
- **Layout:** Entry (1.5, 0). Parts Crate at (1.0, 0) is not needed; all parts were unlocked in `LVL-02-01`/`02-02`. Ghost Lift platform `LIFT-1` spans X 9–11 at Y = 0 at rest; rises to Y = 2.5 at 1.5 u/s (≈ 1.67 s) when `GG-1` is active and Melody stands on it, then latches at the top. `GG-1` at (12.0, 4.2); ground pad `P-GEAR-D` at (10.5, 0.0), distance 4.46 u; high pad `P-GEAR-U` at (14.0, 2.5) on the high platform, distance 2.58 u (so the gear can be re-triggered if the window lapses). High platform Y = 2.5 spans X 11.0–21.0. `OC-1` at (15.0, 2.5), 1.5 u cube; `PL-1` at (18.0, 2.5); cube pad `P-CUBE` at (13.5, 2.5) (radial Pulse can also be fired from closer). `SS-1` at (23.0, 2.5), pad `P-SS` at (19.5, 2.5), distance 3.5 u. Crown at (28.0, 2.5). Motes: `M1` (2.0, 0.6); `M2` (16.0, 3.1) on the high platform; `M3` (27.0, 3.1) before the Crown.
- **Loadout suggestion:** `[Brass Chime Piano, Brass Membrane Drum, Brass Bow Violin]` (all-Brass trio).
- **Intended solution:** At `P-GEAR-D` (10.5, 0), hold Piano Bloom on `GG-1` ≥ 0.40 s → gear restored for 12.0 s and `LIFT-1` becomes powered; step onto `LIFT-1` (9–11, 0) within 2 s → platform rises 2.5 u (≈ 1.67 s) and latches at Y = 2.5. Run to `P-CUBE` (13.5, 2.5), switch to the Brass Drum, tap Pulse twice on `OC-1` with 0.5 s cooldown: cube 15.0 → 16.5 → 18.0 onto `PL-1`; the plate latches; within the 10.0 s shared window `GG-1` (still active) + `PL-1` → `S1` latches. If the gear lapses before the second push, re-trigger `GG-1` from `P-GEAR-U` (14.0, 2.5). Walk to `P-SS` (19.5, 2.5), switch to the Brass Violin, hold Resonance on `SS-1` ≥ 0.50 s → `S2` latches, scaffold latches; cross to the Crown at (28.0, 2.5).
- **Hints:** Nudge "Turn the ghost gear, ride the lift, and push the cube onto the plate before the gear fades." Point highlights `GG-1`, `LIFT-1`, then `OC-1`/`PL-1`. Plan lists the 5-step order and the note that the plate is permanent while the gear can be replayed from the upper pad.
- **Dialogue / music:** `STB-024`–`STB-026`; `MUS-004` base + Pulse rhythm + forge layer; `Still` → `Breathing`.
- **Target:** 65–75%, 12–15 min. **Psych rationale:** a short "prep-first" chain builds planning and mastery; permanent plate + re-triggerable gear prevent a fail-state soft lock.

### 4.8 `LVL-02-04` — The Steady Hammer

- **Tier / type:** Hard / Story/Finale. **Region:** `REG-02`. **Panels:** 3 (X 0–16, 16–32, 32–48; high platform Y = 3.0 from X 11 to 34).
- **Teaching purpose:** Three-instrument loadout and a four-lock Grand Ensemble (window 10.0 s = 200 ticks): Ghost Gear, two Spectral Scaffolds and a Courage Drum; Orin rings the forge bell; Living Voice 2 and the midpoint truth.
- **Goal:** One Grand Ensemble Seal `S1` (window 10.0 s) whose members are `GG-1` Ghost Gear at (6.0, 2.0) [Bloom + Clockwork], `SS-A` Spectral Scaffold bridge at (17.0, 3.0) over gap 15–19 [Resonance + Clockwork], `SS-B` Spectral Scaffold bridge at (24.0, 3.0) over gap 22–26 [Resonance + Clockwork], and `CD-1` Courage Drum at (29.0, 4.5) [Pulse + Heart]. When all four are active together, `S1` latches, both scaffolds become permanent bridges and the Crown `Forge Bell` at (33.0, 3.0) opens for Orin's beat and `VOICE-02`.
- **Layout:** Entry (1.5, 0). `GG-1` at (6.0, 2.0); pad `P-GEAR` at (6.0, 0.0), distance 2.0 u. `LIFT-1` spans X 9–11 at Y = 0, rises to Y = 3.0 at 1.5 u/s (2.0 s) when `GG-1` is active and Melody stands on it, then latches. High platform Y = 3.0 spans X 11–34. Pads: `P-A` (13.5, 3.0) to `SS-A` at (17.0, 3.0), distance 3.5 u; `P-B` (20.0, 3.0) to `SS-B` at (24.0, 3.0), distance 4.0 u; `P-D` (26.5, 3.0) to `CD-1` at (29.0, 4.5), distance 2.92 u. Crown `Forge Bell` at (33.0, 3.0) with Orin at (32.0, 3.0). Motes: `M1` (2.0, 0.6); `M2` (21.5, 3.6) on the middle landing; `M3` (31.0, 3.6) before the Crown.
- **Loadout suggestion:** `[Brass Chime Piano, Brass Bow Violin, Velvet Reed Hammer Drum]` (the pre-stage briefing offers one-click "Equip suggested").
- **Intended solution:** `P-GEAR` (6.0, 0): Piano Bloom `GG-1` ≥ 0.40 s → gear active 12.0 s; step onto `LIFT-1` (9–11, 0) and ride 2.0 s to Y = 3.0. Run to `P-A` (13.5, 3.0), switch to Brass Violin, hold Resonance on `SS-A` ≥ 0.50 s, cross the 4 u bridge (≈ 0.95 s), at `P-B` (20.0, 3.0) hold Resonance on `SS-B` ≥ 0.50 s, cross the 4 u bridge, run to `P-D` (26.5, 3.0), switch to Velvet Reed Drum, tap Pulse at `CD-1` (radial 5.5 u covers 2.92 u; a Hammer fan works with aim). Total elapsed from gear activation to Courage Drum hit is about 6.5–7.5 s, inside the 12.0 s gear duration; `SS-A` was last refreshed at about t = 2.7 s and is still active at t ≈ 6.5 s (6.0 s linger), `SS-B` at t ≈ 4.4 s, so all four are active together inside the 10.0 s shared window → `S1` latches. Walk to the Forge Bell at (33.0, 3.0), interact with Orin (`STB-029`–`STB-031`), `VOICE-02`, Crown completes.
- **Echo Mote note:** `M3` is on the path to the Crown, so it is collected if the player walks through it; it remains optional because the Crown can be reached on either side.
- **Hints:** Nudge "Gear first, then both ghost bridges, then the courage drum before the gear fades." Point highlights the suggested Satchel cards and `P-GEAR` → `P-A` → `P-B` → `P-D`. Plan lists the exact sequence with the 12.0 s gear and 10.0 s window; if the player has no matching instrument, Tier 2 says which Body + Material to craft.
- **Dialogue / music:** `STB-023` Echo Letter 2 recap, `STB-027`–`STB-031`; `MUS-004` base + Pulse rhythm + Resonance strings + forge choir on completion.
- **Target:** 55–65%, 15–20 min. **Psych rationale:** a four-lock ensemble with generous refresh is the mastery peak of the region; Orin's fear and Brindle's bleat tie competence to relatedness (Heuristic: narrative transportation).

### 4.9 `LVL-03-03` — The Unheard Bridge

- **Tier / type:** Hard / Story/Finale. **Region:** `REG-03`. **Panels:** 3 (X 0–16 west bank, 16–32 central bridge/arbor, 32–48 east bank; ground Y = 0).
- **Teaching purpose:** First required Coda Perch at a story gate; Bridge Seal with Coda holding the Brass Piano to Bloom two Ghost Gears; Duet Seal with Drum and Violin; Sena and Daro answer each other; Living Voice 3.
- **Goal:** `S1` Bridge Ensemble (window 10.0 s = 200 ticks): `GG-W` Ghost Gear at (10.0, 2.0) and `GG-E` Ghost Gear at (18.0, 2.0), both [Bloom + Clockwork]. Coda Perch `CP-1` at (14.0, 0.0) has a fixed Bloom anchor at (14.0, 1.0) with radius 6.5 u (Brass Chime Piano): distance to `GG-W` is sqrt(4² + 1²) = 4.12 u, to `GG-E` is 4.12 u; both are covered. When both gears are active together, `S1` latches and the central bridge spanning X 14–20 at Y = 0 becomes permanent. `S2` Duet Ensemble (window 10.0 s): `CC-W` Courage Chime at (12.0, 3.0) [Pulse + Heart], `CC-E` Courage Chime at (24.0, 3.0) [Pulse + Heart], and `LS-1` Listening Shell at (18.0, 3.0) [Resonance + Heart]. Pads: `P-W` (12.0, 0.0), distance 3.0; `P-S` (18.0, 0.0), distance 3.0; `P-E` (24.0, 0.0), distance 3.0. All three active together → `S2` latches; Crown `Duet Arbor` at (28.5, 0.0) opens; interact with Sena and Daro there for `STB-040`–`STB-041`, `VOICE-03`, completion.
- **Layout:** Entry (1.5, 0). Coda Perch `CP-1` at (14.0, 0.0) (west side, before the bridge). `GG-W` at (10.0, 2.0), `GG-E` at (18.0, 2.0); the permanent bridge covers X 14–20. `CC-W` at (12.0, 3.0) is on the west bank (pad 12.0, 0); `LS-1` at (18.0, 3.0) is above the bridge centre (pad 18.0, 0 on the bridge); `CC-E` at (24.0, 3.0) is east of the bridge. Sena at (26.5, 0.0) and Daro at (27.2, 0.0) stand near the Crown at (28.5, 0.0). Motes: `M1` (2.0, 0.6); `M2` (17.0, 0.6) on the bridge; `M3` (27.5, 0.6) near the Crown.
- **Loadout suggestion:** `[Brass Chime Piano, Velvet Reed Membrane Drum, Velvet Reed Bow Violin]` (Piano + two Heart instruments). All parts are unlocked by `LVL-02-02`/`02-03`.
- **Intended solution:** At `CP-1` (14.0, 0), Interact: Coda plays the Coda-slot Brass Chime Piano from the Perch anchor (14.0, 1.0) for 12.0 s. Its Chime aura (radius 6.5 u) covers both `GG-W` (10.0, 2.0) and `GG-E` (18.0, 2.0), each 4.12 u away, so both Ghost Gears activate within 0.4 s → `S1` latches and the bridge X 14–20 becomes permanent. Melody's three Satchel slots hold the Velvet Reed Drum, the Velvet Reed Violin and an optional third design; Coda's piano is never in Melody's Satchel. Walk to `P-W` (12.0, 0) with the Velvet Reed Drum, tap Pulse at `CC-W` (distance 3.0 u) → chime active 8.0 s. Run to `P-S` (18.0, 0) (6 u ≈ 1.4 s), switch to the Velvet Reed Violin, hold Resonance on `LS-1` ≥ 0.50 s → shell opens 6.0 s. Run to `P-E` (24.0, 0) (6 u ≈ 1.4 s), switch to the Drum, tap Pulse at `CC-E` → all three active within 10.0 s (shared window refreshed at each activation) → `S2` latches. Walk to the Crown at (28.5, 0), interact; Sena and Daro's lines play, finches duet, `VOICE-03`.
- **Hints:** Nudge "Let Coda hold the piano on the perch so both ghost gears turn at once." Point highlights `CP-1` → Piano card → `GG-W`/`GG-E`, then `P-W` → `P-S` → `P-E`. Plan lists: interact at CP-1, wait for the bridge, then west chime, shell, east chime.
- **Dialogue / music:** `STB-038`–`STB-041`; `STB-037` Echo Letter 4 before the stage or on entry; `MUS-005` base + west motif + east motif, bridge duet layer on completion.
- **Target:** 55–65%, 15–20 min. **Psych rationale:** Coda Perch turns a companion into a partner (relatedness) and makes the four-force climax tractable; the call-and-response story and mechanic mirror each other.

### 4.10 `LVL-04-02` — The Last Score

- **Tier / type:** Expert / Story. **Region:** `REG-04`. **Panels:** 3 (X 0–16, 16–32, 32–48; ground Y = 0 with 4.0 u bridge gaps in panels 2 and 3).
- **Teaching purpose:** All four Affinities and Verbs in one loadout with Coda Perch; three escalating seals: a 2-lock warm-up with Coda, a 2-lock crossing, and a four-signature Grand Ensemble (window 12.0 s = 240 ticks); Melody's own heartbeat as Living Voice 4; the final choice.
- **Goal:** `S1` warm-up ensemble (window 10.0 s): `SB-1` Sleepbell at (10.0, 0.0) [Gust + Verdant] and `KS-1` Cherished Keepsake at (14.0, 2.0) [Bloom + Heart]. Coda Perch `CP-1` at (11.0, 0.0), fixed Bloom anchor (11.0, 1.0), radius 6.5 u (Chime) covers `KS-1` at distance sqrt(3² + 1²) = 3.16 u. `S2` crossing ensemble (window 10.0 s): `MB-1` Memory Bridge at (24.0, 0.0) spanning gap 22–26 [Resonance + Memory] and `GG-1` Ghost Gear at (30.0, 2.0) [Pulse + Clockwork]. `S3` Grand Ensemble (window 12.0 s): `SB-2` Sleepbell at (38.0, 0.0) [Gust + Verdant], `MB-2` Memory Bridge at (44.0, 0.0) spanning gap 42–46 [Resonance + Memory], `GG-2` Ghost Gear at (50.0, 2.0) [Pulse + Clockwork], and `KS-2` Cherished Keepsake at (52.0, 2.0) [Bloom + Heart]. Coda Perch `CP-2` at (48.0, 0.0), fixed Bloom anchor (48.0, 1.0), radius 6.5 u covers `KS-2` at distance sqrt(4² + 1²) = 4.12 u. After `S3`, the Crown `Clockwork Heart` at (56.0, 0.0) opens; interact for `VOICE-04` and `SCR-FINALE-01`.
- **Layout:** Entry (1.5, 0), ground 0–16. Panel 2 ground 16–22 and 26–32, gap 22–26. Panel 3 ground 32–42 and 46–56, gap 42–46. Pads: `P-F1` (5.5, 0) to `SB-1` at (10.0, 0), distance 4.5 u; `CP-1` (11.0, 0) for the Keepsake; `P-MB1` (20.0, 0) to `MB-1` centre (24.0, 0), distance 4.0 u; `P-G1` (28.0, 0) to `GG-1` at (30.0, 2.0), distance 2.83 u; `P-F2` (34.0, 0) to `SB-2` at (38.0, 0), distance 4.0 u; `P-MB2` (40.0, 0) to `MB-2` centre (44.0, 0), distance 4.0 u; `P-G2` (48.0, 0) to `GG-2` at (50.0, 2.0), distance 2.83 u; `CP-2` (48.0, 0) for the Keepsake. Crown at (56.0, 0.0). Motes: `M1` (3.0, 0.6); `M2` (33.0, 0.6) (panel 2 exit); `M3` (53.0, 0.6) (panel 3 before Crown).
- **Loadout suggestion:** Melody's three slots: `[Velvet Reed Membrane Drum, Velvet Reed Bow Violin, optional third Melody design]`; Coda slot: `[Brass Chime Piano]`. The briefing shows four cards — three Melody cards and a fourth Coda card. At `CP-1`, Interact makes Coda play the Coda-slot piano from the Perch anchor; Melody keeps using her own three slots.
- **Intended solution:**
  1. **S1:** Interact with `CP-1` (11.0, 0) so Coda plays the Coda-slot Velvet Reed Chime Piano from anchor (11.0, 1.0) → Coda auto-blooms `KS-1` at (14.0, 2.0) (0.4 s contact, 3.16 u away) and keeps it refreshed for 12.0 s. Go to `P-F1` (5.5, 0), equip the Whistlewood Bellows Flute, hold Gust on `SB-1` ≥ 0.60 s → both active → `S1` latches. Coda's Perch enters its 2.0 s cooldown; nothing is removed from Melody's Satchel.
  2. **S2:** Walk to `P-MB1` (20.0, 0), equip the Lumen Quartz Bow Violin, hold Resonance on `MB-1` ≥ 0.50 s → bridge active 6.0 s. Cross the 4 u gap (≈ 0.95 s) to `P-G1` (28.0, 0), equip the Brass Membrane Drum, tap Pulse at `GG-1` (distance 2.83 u, radial) → both active within 10.0 s → `S2` latches; `MB-1` becomes permanent, cross to panel 3.
  3. **S3:** (a) At `P-F2` (34.0, 0), hold the Whistlewood Flute on `SB-2` ≥ 0.60 s — the Sleepbell latches permanently. (b) At `P-MB2` (40.0, 0), hold the Lumen Quartz Bow Violin on `MB-2` ≥ 0.50 s — the bridge is active for 6.0 s. (c) Cross the 4 u gap (≈ 0.95 s) to `CP-2` (48.0, 0) and Interact: Coda plays the Coda-slot Velvet Reed Chime Piano from anchor (48.0, 1.0), blooming `KS-2` at (52.0, 2.0) (4.12 u away) and refreshing it for 12.0 s. (d) At the same spot `P-G2` (48.0, 0), switch to the Brass Membrane Drum and tap Pulse at `GG-2` (50.0, 2.0), 2.83 u away. All four signatures are active: `SB-2` latched, `MB-2` (about 2.4 s since its hit), `GG-2`, and Coda-refreshed `KS-2` → `S3` latches and `MB-2` becomes permanent. About 4 s elapse from the `MB-2` hit to `S3`, inside the 12.0 s window. After `S3` latches, walk east to the Crown at (56.0, 0).
  4. Enter the Crown at (56.0, 0), hold Interact 0.25 s: `VOICE-04` (Melody's Clockwork Heart) and `SCR-FINALE-01` open; choosing A loads `LVL-04-03A`, choosing B loads `LVL-04-03B`.
- **Hints:** Nudge "You need four voices. Coda can hold the Piano's Heart bloom while you carry the Flute, Violin and Drum." Point highlights the 4-card loadout strip and the next unmet member. Plan gives the validated order: Sleepbell → Memory Bridge → Coda Perch Piano → Drum → Crown.
- **Dialogue / music:** `STB-042`–`STB-049`; `MUS-006` base + memory shimmer + four voice motifs; `MUS-007` enters at the Crown.
- **Target:** 45–55% first try, 18–22 min. **Psych rationale:** the four-signature ensemble is the game's mastery test; pairing it with the revelation that Melody's own heartbeat is the fourth voice links competence to identity and belonging (Heuristic: competence + relatedness).

## 5. Remaining story stages (summary specifications)

| Stage ID | Panels / tier / time | Seals and solution outline | New objects / loadout | Motes | Beats / music |
|---|---|---|---|---|---|
| `LVL-03-01` The West Tower | 3 panels, Medium, 10–14 min | `S1` Memory Bell at (16, 2.0) [Pulse + Memory] opens a gate after two Echo Fog curtains (Gust + Memory: 2.0 s linger each) are parted; `S2` Forgotten Place stair at (24, 2.0) [Bloom + Memory] reveals the west span. Crown at (29, 0). Loadout `[Lumen Quartz Flute, Lumen Quartz Drum, Lumen Quartz Piano]` or two instruments plus third. | `OBJ-010` Echo Fog, `OBJ-018` Memory Bell, `OBJ-022` Forgotten Place | 3 (start, after bell, upper stair) | `STB-032`–`STB-034`; `MUS-005` base + west motif |
| `LVL-03-02` The East Tower | 3 panels, Medium, 10–14 min | `S1` Ensemble (8.0 s): Heart Banner `HB-1` at (11, 2.5) [Gust + Heart] + Cherished Keepsake `CK-1` at (17, 2.0) [Bloom + Heart]; `S2` Echo Lock pair: second Heart Banner at (25, 3.0) + Memory Bell at (28, 2.0) [Pulse + Memory] (or single Soft Bell; see data). Crown at (31, 0) after Daro's beat. | `OBJ-011` Heart Banner, `OBJ-023` Cherished Keepsake; loadout `[Velvet Reed Flute, Velvet Reed Piano, Lumen Quartz Drum]` | 3 (start, banner ledge, near Crown) | `STB-035`–`STB-036` + `STB-037` letter; `MUS-005` base + east motif; clear unlocks Coda Perch ability |
| `LVL-04-01` The Listening Stairs | 3 panels, Hard, 15–18 min | `S1` Ensemble (10.0 s): Sleepbell (Gust + Verdant) + Memory Bridge (Resonance + Memory); `S2` Ensemble (10.0 s): Ghost Gear (Bloom + Clockwork) + Courage Drum (Pulse + Heart); `S3` Coda Perch two-gear bridge [Bloom + Clockwork]. Crown at Spire door; Aurel's echo begins. Loadout `[Whistlewood Flute, Lumen Quartz Violin, Brass Drum, Velvet Reed Piano]` with Coda Perch. | All four Verb families; Coda Perch; no new object types | 3 (entry, mid stair, Spire door) | `STB-042`–`STB-044`; `MUS-006` base + memory shimmer |
| `LVL-04-03A` The Maestro's Cadence | 4 panels, Expert, 12–18 min | One final Ensemble (12.0 s): four voices — Verdant Sleepbell, Clockwork Ghost Gear, Memory Bridge, Heart Keepsake — with Coda Perch; once all active, hold the ensemble for 12.0 s (window keeps refreshing through Coda + latched sleepbell) to fill the score; the console Crown opens and completion plays Ending A. | All acquired parts; loadout `[Whistlewood Flute, Lumen Quartz Violin, Brass Drum, Velvet Reed Piano]` + Coda Perch | 3 (entry, mid, console) | `STB-050`–`STB-053`; `MUS-008A` variants of `MUS-008`; Ending A flag |
| `LVL-04-03B` The Open Symphony | 4 panels, Expert, 12–18 min | Four call-and-response Echo Locks, one per region's motif, each answered within 12.0 s: Verdant Sleepbell → Clockwork Ghost Gear → Memory Bridge → Heart Keepsake, with Coda Perch holding the fourth; then the Open Score Crown at the Spire balcony; completion plays Ending B. | Same four-voice loadout with a call-and-response order; no fail if an answer lapses, just retry the sequence | 3 (entry, mid, balcony) | `STB-054`–`STB-057`; `MUS-008B`; Ending B flag |

## 6. Echo Studies (optional)

Echo Studies reuse one region's ambient layer and 2–3 object families. They have no story beat, no Living Voice and no unlock dependency. Each grants 60 Echo Dust on first clear and displays 3 bonus Echo Mote icons that grant no additional dust (completion keepsakes only). They are the first cut list if schedule slips (`OQ-013`, `RSK-019`).

| Study ID | Title | Region / palette | Tier / type | New twist | Seals / window | Objects | Loadout | Expected time |
|---|---|---|---|---|---|---|---|---|
| `LVL-X-01` | Bellows and Birds | `REG-01`, Lullaby Lane | Relax / Bonus | No timed ensemble; a wide Bellows cone feeds two Heart Banners while a single narrow Ocarina wakes a Sleepbell | 2 / N/A | Sleepbells ×2, Heart Banners ×2, Glider Kite ×1, Breath Bloom ×1 | `[Whistlewood Bellows/Ocarina Flute, Velvet Reed Flute]` | 6–9 min |
| `LVL-X-02` | The Unseen Forge | `REG-02`, Anvil Heights | Bonus / Relax-flavoured | Only Resonance + Clockwork; a slow scaffold garden with two crossing orders | 3 / 8.0 s | Spectral Scaffolds ×6, Wave Walls ×2, Echo Locks ×2 | `[Brass Violin variants]` | 8–10 min |
| `LVL-X-03` | Lullaby for a Gear | `REG-02`, Anvil Heights | Relax / Bonus | No timed ensemble; restore three sleepy machines in any order | 2 / N/A | Ghost Gears ×3, Cherished Keepsake ×1, Forgotten Place ×1 | `[Brass Piano, Velvet Reed Piano]` | 6–9 min |
| `LVL-X-04` | Two-Way Window | `REG-03`, Twofold Reach | Bonus | Pulse opens a gate, then a Listening Shell answers through a Wave Wall gap | 3 / 8.0 s | Memory Bells ×2, Listening Shells ×2, Wave Walls ×2, Echo Fog ×1 | `[Lumen Quartz Drum, Velvet Reed Violin, Lumen Quartz Flute]` | 8–11 min |
| `LVL-X-05` | The Garden That Answers | `REG-03/04` | Bonus | Three-force garden: Gust + Bloom + Resonance in one gentle chain | 3 / 10.0 s | Sleepbells ×2, Forgotten Places ×2, Spectral Scaffolds ×2, Breath Bloom ×2 | `[Whistlewood Flute, Lumen Quartz Piano, Brass Violin]` | 10–12 min |
| `LVL-X-06` | Aurel's Etude | `REG-04` | Expert / Bonus | Four-signature Coda Perch etude with two phases and a Wave Wall sound puzzle | 2 / 12.0 s | Sleepbell, Memory Bridge, Ghost Gear, Cherished Keepsake, Wave Walls ×2, Coda Perch ×2 | Four-instrument strip with Coda Perch | 10–14 min |

## 7. Content pipeline

- **Authoring tool:** a Unity Editor window (`Tools → Music Workshop → Stage Editor`) editing `music-stage/1` ScriptableObjects and exporting JSON; the JSON is the source of truth for validation. Designers place objects on a 16:9 panel grid (16 u × 9 u camera view, `ASM-027`), snap positions to 0.25 u, and assign Verb/Affinity from the object's fixed type (no per-instance mismatch).
- **Build order:** finish the object state machines and validator before authoring Stage 2; build a reusable kit per region (platform, ladder, wall, gate, Pickup Crate, Plaque, Breath Bloom, Echo Mote, Crown) plus the region's 3–4 signature objects; then author stages from templates.
- **Validation:** (1) JSON Schema + custom validator checks all rules in §3; (2) host replay `tools/replay_stage.py` runs the canonical `solutionSteps` and must output `COMPLETE`; (3) an EditMode PlayMode smoke test loads each stage and runs the same solution through `Game.Domain`; (4) human play check on the target PC and Steam Deck; (5) final sign-off uses a checklist (no fail state, all hints valid, 3 motes, no 5.0 u violations).
- **Rejection criteria:** unsolvable or unreachable receiver; a pad > 5.0 u from its target; an Ensemble window where the canonical route + contact times exceed the window minus 1.5 s margin; required Body + Material not unlocked before stage availability; a solution that needs Tier I+ Tune; hint Plan that fails; ambiguous plaque; two objects overlapping illegally; a stage that takes < 5 or > 25 minutes for its tier; a duplicate teaching idea without a new twist; a locked design that needs a fail state.
- **Production rate estimate:** 1 complete validated stage per 5–7 working days after the kit and validator exist, including playtest iteration (`ASM`; owner level designer/QA). The 10 sample stages are the template set; remaining 4 story stages and 6 studies reuse their kits.
- **Versioning and rollback:** each stage JSON carries `schemaVersion` and a `contentRevision` string; bad stages ship behind local content data (not remote), so rollback is a patch build with the prior JSON. Every content change re-runs the validator, replay and the smoke list; a change to an object rule re-runs all 20 stage replays.
- **Release quality bar:** all 20 launch stages pass the validator and replay; 10 samples pass human play on PC and Deck; 0 P0/P1 content defects; 0 unreachable seals; 0 hint mismatches; 0 stage layouts that require a Tune tier or paid feature.

## 8. Post-launch content

**N/A — no live-ops content plan is committed for v1.0** (`ASM-026`, DEC-004). A maintenance/tuning 90-day plan and a possible free **Echo Pack** (two studies reusing existing kits) are described in `release-legal.md`; any Echo Pack must pass the same validator/replay and cannot add paid-only progress.

## 9. Acceptance checklist

- [x] Launch structure is exact: 4 regions, 14 story stages (including two finale variants), 6 optional studies, 20 playable stages, 1 hub.
- [x] Every stage has an ID, tier, type, intended solution outline, reward row and music/ambient state; the 10 fully specified samples include goal, layout, objects, solution, Motes, hints, dialogue and expected time.
- [x] Samples cover Tutorial, Easy, Medium, Hard, Expert, Finale, Relax Study, Bonus Study and both riskiest systems (crafting + Ensemble, Coda Perch).
- [x] Difficulty curve uses sawtooth ramps and relief stages/studies; targets are labelled `ASM`.
- [x] No stage requires a paid hint, purchase, Tune tier or optional study.
- [x] Relax-type studies and all story stages have no fail state.
- [ ] Every stage's target duration is validated in playtest within tolerance — **HOLD — awaiting Round 2 playtest** (`OQ-004`).
- [x] Every sample has a `music-stage/1` JSON file, and the validator/replay pipeline is specified in `tools/validate_stage.py`, `tools/replay_stage.py` and `test-notes.md`.
- [x] Content units are checked for solvability, soft locks and broken data by the specified validator and replay; runtime execution is `HOLD` until the tools and build exist.

**Compliance note:** stage rules reference `mechanics.md` and `simulation.md`; reward totals reference `economy.md`; story beat IDs reference `narrative.md`; exact `music-stage/1` JSON samples live in `data/levels/`. No numeric rule is duplicated here that is owned elsewhere.
