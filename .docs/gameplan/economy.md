# Progression and Economy — Music Workshop: The Symphony of a Silent World

Owner of unlocks, Echo Dust, Tune tiers, the Instrument Vault, Satchel/Coda loadouts and pure-cosmetic Workshop restorations. Stage rewards live in `levels.md`; part stats live in `mechanics.md` §3.2; UI for the bench/Satchel/Vault/cosmetics lives in `screens-and-ui.md`.

## 1. Progression goals and player choices

- **Core promise:** progression must never tax creativity. Crafting, dismantling, swapping parts, renaming, saving loadouts and resetting Tune tiers are **free**. The only currency, **Echo Dust (`CUR-01`)**, buys **optional comfort** (Tune tiers, +6% reach each, never required by any lock) and **pure cosmetics** (six Workshop restorations with no gameplay effect).
- **Real choices:** which of up to 24 Vault instruments to keep; which three designs go in the Melody Satchel and which one goes in the Coda slot (from `LVL-03-02` clear); which instruments to Tune (a refillable choice, because resetting a Tune refunds 100%); whether to spend Echo Dust on Tunes or cosmetics. No choice locks the player out of content.
- **No paid progression, no consumables, no energy, no timers, no daily rewards, no loot boxes, no random rewards, no repeatable currency farming.** Every Echo Dust grant is tied to a unique first-time completion ID.
- **Free completion:** every story stage, Living Voice, ending, part unlock and Coda Perch is reachable with **0 Echo Dust spent**. Dust is never required to craft or finish any stage.

## 2. Currency and resources

| Currency / resource ID | Name | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale (need, principle, evidence strength) |
|---|---|---|---|---|---|---|---|
| `CUR-01` | Echo Dust | Optional Tune tiers and cosmetics | First-time story-stage clear (80 × 14), Echo Motes (10 × 42), Echo Studies first clear (60 × 6), Region finale bonus (60 × 3) | Tune tiers (10 / 20 / 30 per instrument), six cosmetics (40 / 60 / 80 / 80 / 100 / 120) | 0 | 9,999 (max obtainable 2,080, so cap is never hit) | Competence/ownership: visible, fair rewards for exploration and completion; optional spending is a self-expression choice, not a gate (Heuristic). |
| `VAULT` | Instrument Vault slots | Store player-made instrument designs | 24 slots from the start (includes the starter Practice Flute) | Occupied by each saved design; Dismantle frees a slot and refunds any Tune dust | 1 used (Practice Flute) | 24 | Ownership/autonomy: a shelf of self-made things (Heuristic). |
| `SATCHEL` | Melody Satchel slots | Instruments Melody can play in a stage | 3 slots from the start; pre-stage briefing and workshop allow assignment | None; swapping is free | 1 used (Practice Flute) | 3 | Autonomy/planning: meaningful loadout choice without inventory grind (Heuristic). |
| `CODA-SLOT` | Coda's instrument slot | Fourth instrument, played only at Coda Perches | Unlocked when `LVL-03-02` is completed; assignment is free | None; swapping is free | Empty | 1 | Relatedness/mastery: lets a three-slot Satchel answer a four-signature finale (Heuristic). |
| `PARTS` | Unlocked part families | Crafting vocabulary | 4 Body + 12 Core + 4 Material + 4 Accent families unlock through story/pickups (schedule §4) | None; never consumed | Flute, Reed, Wood | 24 families (1 Body/1 Core/1 Material owned at start) | Competence/autonomy: a growing toolbox (Heuristic). |
| `MOTES` | Echo Motes | Optional exploration collectible in each story stage | 3 per story stage, 42 total; each grants 10 dust once | None | 0 | 42 | Curiosity/completion: a reason to look around without a fail condition (Heuristic). |
| `VOICES` | Living Voices | Story and finale keys | `LVL-01-04`, `02-04`, `03-03`, `04-02` | Used at `LVL-04-02` Crown; never spent | 0 | 4 | Relatedness/closure (Limited/Heuristic: narrative transportation). |

**Non-currency sink note:** Tune tiers and cosmetics are the only things Echo Dust buys. There are no materials-as-currency, no paid hints, no ad refills, no boosters and no store.

## 3. Whole-game balance

**Totals:** sources **2,080 Echo Dust**; optional sinks **1,920 Echo Dust**; surplus when every source is collected and every sink is bought = **160**. Core path cost = **0**.

### 3.1 Source table

| Source ID | Source | Amount each | Count | Total | First-time rule |
|---|---|---|---|---|---|
| `SRC-01` | Story stage first clear | 80 | 14 | 1,120 | Granted once per `LVL-*` ID on Movement Complete |
| `SRC-02` | Echo Mote | 10 | 42 (3 × 14 story stages) | 420 | Granted once per stage/mote ID; replayed motes do not pay again |
| `SRC-03` | Echo Study first clear | 60 | 6 | 360 | Granted once per `LVL-X-*` ID |
| `SRC-04` | Region finale bonus | 60 | 3 (`LVL-01-04`, `02-04`, `03-03`) | 180 | Granted once when that finale first completes |
| | **Total** | | | **2,080** | |

### 3.2 Sink table

| Sink ID | Sink | Cost | Max purchases | Total | Core required? |
|---|---|---|---|---|---|
| `SNK-01` | Tune Tier I (reach +6%) | 10 | Up to 24 instruments | 240 | No — optional comfort |
| `SNK-02` | Tune Tier II (reach +12% total) | 20 | Up to 24 instruments | 480 | No — optional comfort |
| `SNK-03` | Tune Tier III (reach +18% total) | 30 | Up to 24 instruments | 720 | No — optional comfort |
| `SNK-04` | `COS-01` Lantern Garland | 40 | 1 | 40 | No — pure cosmetic |
| `SNK-05` | `COS-02` Woven Echo Rug | 60 | 1 | 60 | No — pure cosmetic |
| `SNK-06` | `COS-03` Blueprint Wall | 80 | 1 | 80 | No — pure cosmetic |
| `SNK-07` | `COS-04` Window Garden | 80 | 1 | 80 | No — pure cosmetic |
| `SNK-08` | `COS-05` Melody's Music Box Shelf | 100 | 1 | 100 | No — pure cosmetic |
| `SNK-09` | `COS-06` Aurora Skylight | 120 | 1 | 120 | No — pure cosmetic |
| | **Total** | | | **1,920** | |

Tune tiers are per instrument (each instrument has a `tuneTier` 0–3). Tiers must be bought in order; resetting a Tune returns 100% of its Echo Dust at any time. Dismantling an instrument refunds its Tune Echo Dust automatically and frees its Vault slot. Tune Tier availability follows story progress: Tier I after `LVL-01-02`, Tier II after `LVL-02-02`, Tier III after `LVL-03-03`. No stage requires Tier I or higher (the stage validator rejects any solution needing it).

### 3.3 Stage-by-stage pacing (all sources, including optional Motes)

| Stage | First clear | Max Motes | Region bonus | Max cumulative (story only) | Max cumulative (with studies) | Unlocks / sinks available | Expected stage time |
|---|---|---|---|---|---|---|---|
| Start | 0 | 0 | 0 | 0 | 0 | Practice Flute; free crafting; bench from `LVL-01-02` | — |
| `LVL-01-01` | 80 | 30 | 0 | 110 | 110 | Vault, Satchel, bench not yet needed; `CUR-01` starts | 6–8 min |
| `LVL-01-02` | 80 | 30 | 0 | 220 | 220 | Bellows/Ocarina/Amplifier; Tune Tier I becomes available | 8–10 min |
| `LVL-01-03` | 80 | 30 | 0 | 330 | 330 | Arpeggio, Sustainer | 10–12 min |
| `LVL-01-04` | 80 | 30 | 60 | 500 | 500 | Dulcimer, Tuner; `COS-01`, `COS-02`; X-01 (optional +60) | 12–15 min |
| `LVL-02-01` | 80 | 30 | 0 | 610 | 610 | Hammer, Kettle | 8–10 min |
| `LVL-02-02` | 80 | 30 | 0 | 720 | 720 | Spinet, Aeolian, Velvet Reed; Tune Tier II | 8–12 min |
| `LVL-02-03` | 80 | 30 | 0 | 830 | 830 | Focuser | 12–15 min |
| `LVL-02-04` | 80 | 30 | 60 | 1,000 | 1,000 + 120 (X-02, X-03) = 1,120 | `COS-03`, `COS-04`; X-02, X-03 (optional +120) | 15–20 min |
| `LVL-03-01` | 80 | 30 | 0 | 1,110 | 1,230 | — | 10–14 min |
| `LVL-03-02` | 80 | 30 | 0 | 1,220 | 1,340 | Coda slot unlock | 10–14 min |
| `LVL-03-03` | 80 | 30 | 60 | 1,390 | 1,510 + 120 (X-04, X-05) = 1,630 | Tune Tier III; `COS-05`; X-04, X-05 (optional +120) | 15–20 min |
| `LVL-04-01` | 80 | 30 | 0 | 1,500 | 1,740 | X-06 (optional +60) | 15–18 min |
| `LVL-04-02` | 80 | 30 | 0 | 1,610 | 1,850 | Final choice opens | 18–22 min |
| `LVL-04-03A` or `B` | 80 | 30 | 0 | 1,720 | 2,080 (all 6 studies) | `COS-06` after completion; Encore; post-game | 12–18 min |
| **Total** | **1,120** | **420** | **180** | **1,720** | **2,080** | **Sinks 1,920; surplus 160** | **~3.5–5 h story + ~2 h workshop/story** |

**Pacing checks:** no stage costs Echo Dust to enter or finish; no unlock has a dust cost; all parts are free; there is no forced grind and no repeatable dust farming. A player who never spends dust can finish the whole story and both endings and still hold 1,300 dust from guarantees alone (1,720 if every Mote is found). A completionist who collects all 2,080 and buys all 24 instruments' three Tune tiers plus all six cosmetics ends with 160 dust. A player who collects only half the Motes and skips studies still has ample dust for the Tunes and cosmetics they choose; optional completion is not needed for any story, ending, Living Voice or part.

### 3.4 Free-player completion and optional-spender path

- There is **no spender path** because there is no IAP, ad, subscription or paid currency. Every player is a free player in economy terms.
- Free completion is proven structurally (crafting/unlocks cost 0) and by the simulator in §7: 10,000 completionist runs, 10,000 casual runs and 10,000 saver runs all reach the end with 0 negative balances and 0 blocked stages.
- Paid hints, boosters and ad refills do not exist; hints are free and unlimited (`mechanics.md` §6).

## 4. Unlock schedule

| Unlock ID | Feature / part / mode | Unlock condition | Exact cost | What the player sees before unlock | Psych purpose (evidence strength) |
|---|---|---|---|---|---|
| `UNL-01` | `BODY-PIANO`, `MAT-QUARTZ`, `CORE-CHIME`; Crystal Piano craftable | Interact with the Field Bench crate at the start of `LVL-01-03` | 0 | Plaque silhouette, "New parts in the crate" | Curiosity, autonomy (Heuristic) |
| `UNL-02` | `CORE-BELLOWS`, `CORE-OCARINA`, `ACC-AMPLIFIER` | Complete `LVL-01-02` | 0 | Locked bench cards with "Clear Kite Weather" | Competence, goal gradient (Limited/Heuristic) |
| `UNL-03` | `CORE-ARPEGGIO`, `ACC-SUSTAINER` | Complete `LVL-01-03` | 0 | Locked bench cards | Competence |
| `UNL-04` | Tune Tier I; `CORE-DULCIMER`, `ACC-TUNER` | Complete `LVL-01-02` (Tier I); complete `LVL-01-04` (Dulcimer, Tuner) | Tune Tier I 10 dust per instrument | Bench "Tune" tab and dust cost visible; "Optional — never needed to solve a room" | Autonomy; no pressure (Heuristic) |
| `UNL-05` | `BODY-DRUM`, `MAT-BRASS`, `CORE-MEMBRANE` | Interact with the Parts Crate at the start of `LVL-02-01` | 0 | Plaque silhouette and "New parts" prompt | Competence, novelty |
| `UNL-06` | `CORE-HAMMER`, `CORE-KETTLE` | Complete `LVL-02-01` | 0 | Locked bench cards | Autonomy |
| `UNL-07` | `BODY-VIOLIN`, `CORE-BOW` | Parts Crate at the start of `LVL-02-02` | 0 | Plaque and bench card | Novelty |
| `UNL-08` | `CORE-SPINET`, `CORE-AEOLIAN`, `MAT-VELVET`; Tune Tier II | Complete `LVL-02-02` | 0 (Tune Tier II 20 dust per instrument) | Locked cards, region completion card | Competence, ownership |
| `UNL-09` | `ACC-FOCUSER` | Complete `LVL-02-03` | 0 | Locked bench card | Autonomy |
| `UNL-10` | `COS-03`, `COS-04`; Echo Studies `LVL-X-02`, `X-03` | Complete `LVL-02-04` | Cosmetics 80 each; studies free | Cosmetics shelf and map study nodes | Self-expression, curiosity |
| `UNL-11` | Coda slot and Coda Perch ability | Complete `LVL-03-02` | 0 | Tutorial prompt at the start of `LVL-03-03`; fourth card in the Satchel screen | Relatedness, mastery |
| `UNL-12` | Tune Tier III; `COS-05`; Echo Studies `LVL-X-04`, `X-05` | Complete `LVL-03-03` | Tune Tier III 30 dust per instrument; `COS-05` 100 | Cosmetics shelf and map study nodes | Ownership |
| `UNL-13` | Echo Study `LVL-X-06` | Complete `LVL-04-01` | 0 | Map node with "Aurel's Etude" card | Mastery, curiosity |
| `UNL-14` | `COS-06`; Encore ending replay; post-game Workshop | Complete either `LVL-04-03A` or `B` | `COS-06` 120; replay free | Map "Encore — see the other ending"; cosmetics card | Closure, completion |
| `UNL-15` | Echo Study `LVL-X-01` | Complete `LVL-01-04` | 0 | Map study node | Relief, curiosity |

**Day 1 / Day 7 / Day 30 view (no real-time gating; "Day" is expected play horizon):**

| Horizon | Expected play | Typical unlocks | Next visible goal |
|---|---|---|---|
| Day 1 | 45–90 min | `UNL-01`–`UNL-04` (Lullaby Lane), first Crystal Piano, Tune Tier I, `COS-01`/`COS-02` visible | "Anvil Heights — bring a Drum or Violin" preview on the map |
| Day 7 | 3–4 h | `UNL-05`–`UNL-11` (Anvil Heights and early Twofold Reach), all 16 part families, Coda slot, Tune Tier II | "The Unheard Bridge — let Coda hold the piano" preview |
| Day 30 | 6–8 h + post-game | `UNL-12`–`UNL-15`, both endings, all studies, optional Tunes/cosmetics | "Encore: see the other ending"; "Aurel's Etude" and completionist cleanup |

All three horizons are progress-based, not time-locked: a fast player reaches them sooner and a slow player later. Nothing expires, and no daily streak exists.

## 5. Upgrades, collection and restoration tree

| Item / feature | Tiers / count | Cost | Effect | Prerequisite | Max | Time to earn | Visible world change |
|---|---|---|---|---|---|---|---|
| Tune tier (`TUNE` system) | Tier I / II / III per instrument | 10 / 20 / 30 dust | Reach ×1.06 / ×1.12 / ×1.18; no new Verb, no new Affinity, no lock requirement | Tier I after `LVL-01-02`; II after `02-02`; III after `03-03` | 3 per instrument, 72 total | 10–30 dust per tier (one or two Motes / part of a stage clear) | The instrument's tuning keys glow one step brighter and its Test Phrase rises a register |
| `COS-01` Lantern Garland | 1 | 40 | Pure cosmetic string lights across the workshop ceiling | `LVL-01-04` | 1 | ~4 Motes | Warm lanterns appear in the hub |
| `COS-02` Woven Echo Rug | 1 | 60 | Pure cosmetic rug and floor cushions at the bench | `LVL-01-04` | 1 | ~6 Motes | Bench corner gains a teal-and-gold rug |
| `COS-03` Blueprint Wall | 1 | 80 | Pure cosmetic parchment swirls showing old instrument sketches | `LVL-02-04` | 1 | one stage + 2 Motes | Wall gains animated-ink blueprint sheets |
| `COS-04` Window Garden | 1 | 80 | Pure cosmetic window planter with sleeping bells | `LVL-02-04` | 1 | one stage + 2 Motes | Window sill gains swaying plants |
| `COS-05` Melody's Music Box Shelf | 1 | 100 | Pure cosmetic shelf of tiny music boxes that rock in time | `LVL-03-03` | 1 | one finale + 2 Motes | Shelf with three bobbing brass boxes |
| `COS-06` Aurora Skylight | 1 | 120 | Pure cosmetic skylight with soft aurora ribbons (reduced-motion: static aurora card) | Any `LVL-04-03` ending | 1 | one finale + 4 Motes | Skylight opens to soft northern lights |
| Instrument Vault | 24 slots | 0 | Store designs; rename; preview; assign to Satchel or Coda slot | Start | 24 designs | Immediate | Shelf fills with the player's instruments |
| Loadout presets | 4 saved presets | 0 | Save/recall Satchel + Coda slot combinations | Start (Coda slot from `LVL-03-02`) | 4 | Immediate | Named tabs in `SCR-HUB-03` |
| Echo Motes | 42 story + 18 study display icons | 0 dust to collect | Story Motes 10 dust each; study motes display-only | Stage available | 42 paying | One stage each | Mote jar on the workshop shelf fills |

**Trade-offs:** Tune tiers are a pure comfort upgrade with a refundable, resettable choice; there is no "build" that becomes invalid. Cosmetics compete with Tunes for the same dust only in a player's personal priorities; since total sources exceed total sinks by 160, the choice is about pacing, not exclusion. Core/Accessory choices in the bench provide the real expressive trade-offs (reach vs. arc vs. power vs. duration), and they are free to swap. No upgrade raises damage, health, Breath or rewards; there is no power creep.

## 6. Anti-exploit and integrity

- **Clock manipulation:** no timers, streaks, daily rewards, offline earnings, energy or real-time offers exist, so changing the device clock changes nothing.
- **Idempotent grants:** each story stage, Echo Mote, Echo Study and region bonus is keyed by its ID in a `grantedIds` set; the ledger applies a grant only if the ID is absent, then writes the set and balance atomically with the save. Replaying a stage never pays twice; double-clicks and interrupted saves cannot duplicate a grant.
- **Negative balances:** every purchase checks `balance >= cost` in one integer transaction; on failure nothing changes. Tune reset refunds exactly the sum of tiers bought for that instrument and clears its tier; Dismantle calls the same refund once and frees the slot. Tests cover double reset, double dismantle, double claim and save-kill mid-claim.
- **Caps and overflow:** Echo Dust is capped at 9,999; total obtainable is 2,080 so the cap is never reached; balances are integers with an assertion `0 <= balance <= 9999`.
- **No farming or dominant strategy:** no repeatable source exists; no stage can be completed without its validated solution; no purchase affects rules; no random rewards exist.
- **Save tampering:** the game is offline single-player with no leaderboards, trading or purchases, so save editing is not a security issue. The save contains a checksum to detect corruption; the ledger logic still enforces non-negative balances and valid tier ranges if a save is hand-edited.
- **Offline state:** all content is local; there is no server, cloud save, purchase restore or offline earnings calculation.
- **Vault-full handling:** Assemble is disabled with a clear message and a Dismantle shortcut; the starter Practice Flute cannot be deleted; the Satchel and Coda slot always keep at least one valid instrument.

## 7. Economy simulator results (`MEASURED`)

Tool: `tools/economy_sim.py`; full JSON output saved to `tools/economy_sim_result.json`. Seed **20261230**; **10,000 simulated sessions per policy** (30,000 total), deterministic. No paid cohort exists because the game has no IAP or ads; all cohorts are free-player policies.

| Cohort | Policy | Runs | Min ending dust | Median ending dust | Max ending dust | Negative balances | Blocked stages | Avg Motes | Avg Studies | Avg Tunes | Avg Cosmetics |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `saver` | Completes every story stage, spends nothing, collects half the Motes on average | 10,000 | 1,440 | 1,580 | 1,720 | 0 | 0 | 28.02 | 0 | 0 | 0 |
| `completionist` | Collects all 42 Motes and all 6 studies; buys all 72 Tune tiers and all 6 cosmetics when affordable, with a final sweep after studies | 10,000 | 160 | 160 | 160 | 0 | 0 | 42 | 6 | 72 | 6 |
| `casual` | Completes story, does ~70% of studies, collects 0–3 Motes per stage, buys cosmetics/tunes occasionally | 10,000 | 1,100 | 1,550 | 1,900 | 0 | 0 | 21.03 | 4.2 | 4.56 | 1.8 |

**Simulator pass criteria and result:** exact predicted totals (2,080 sources, 1,920 sinks, 160 completionist surplus), 0 negative balances, 0 blocked stages, all 10,000 runs per cohort complete. **Result: PASS** (`MEASURED` by the recorded script; this is a ledger simulation, not player telemetry). The simulator does not model fun or pacing; those remain playtest questions (`OQ-005`, `ASM-017`).

## 8. Acceptance checklist

- [x] Every currency/resource has an ID, source, sink and a linked test case (`TC-ECO-*` in `test-notes.md`).
- [x] Whole-game balance table is complete through launch end, including all optional studies, Tunes and cosmetics.
- [x] Free-player completion is proven: crafting and unlocks cost 0; simulator shows 0 blocked stages across 30,000 runs.
- [x] Negative balances, double claims, clock manipulation, interrupted claims and Vault-full cases are handled.
- [x] Unlock schedule lists every part, feature and mode and gives Day 1 / Day 7 / Day 30 views (progress-based, no real-time gate).
- [x] Simulator run counts and pass criteria exceed the Standard requirement (10,000 sessions per free-player cohort, recorded PASS).
- [x] Every progression mechanic has a Psych Rationale and evidence strength.
- [x] No rule violates `references/ethics.md` hard rules 1–5: no paid randomness, no pay-to-win, no paywall, no purchase prompts, free completion.

**Compliance note:** this file owns economy values and the ledger. Instrument stats and unlock effects are defined in `mechanics.md`; stage rewards are referenced by ID from `levels.md`; UI presentation is in `screens-and-ui.md`; tests are in `test-notes.md`.
