# Game Profile — Music Workshop: The Symphony of a Silent World

Schema: `schemas/game-profile.schema.json`
Profile version: 1.0 (Gate 1) · Date: 2026-12-30
Output root: `C:\Work\Game-dev\music-workshop\.docs\gameplan\`

## Identity
- Working title: **Music Workshop — The Symphony of a Silent World**
- Slug: `music-workshop`
- One-line concept: A story-driven 2.5D musical crafting adventure in which **Melody**, a little clockwork inventor, rebuilds her missing grandfather's workshop and assembles unique instruments whose sounds physically reshape a world that has forgotten music.
- Source material / reference: User brief "Music Workshop — The Symphony of a Silent World" (FACT-USER, 2026-12-30). No other source material supplied.
- Repository: `WaterWheelSite/music-workshop` (public, created 2026-12-30 — DEC-002, DEC-003). The literal `waterwheel` GitHub org exists but the authenticated account has no membership or write access; `WaterWheelSite` is the accessible WaterWheel organization used by the portfolio (FACT-PROJECT).
- Status: Gate 1 profile complete; Gates 2–6 assessed in this one-go package; prototype build pending (`OQ-004`).

## Experience

### Player Needs Profile (owner: `references/player-experience-principles.md`)
- Primary player types: **builder/creator** (assemble and name instruments, watch parts become a personal machine) and **puzzle explorer** (read a room's sound signatures, find the order that wakes it).
- Secondary player types: **relaxer** (calm, untimed, no-fail diorama worlds), **narrative-immersed player** (Melody, Coda, Aurel and the people whose music returns), **music-curious player** (layered instrument timbres and adaptive score).
- Top three needs served:
  1. **Autonomy and self-expression** — the workshop is a safe laboratory; crafting and dismantling are free, every valid part combination makes a distinct-looking and distinct-sounding instrument, and there is no single "correct" core or accent for a lock.
  2. **Competence and insight** — rooms are readable cause-and-effect systems: a sound has a Verb, an Affinity and a shape, and seeing two or three of those forces work together produces a fair "aha" (Research: self-determination; Heuristic: flow/sawtooth difficulty).
  3. **Relatedness and curiosity** — Melody's search for Aurel, Coda's fussy companionship, and the visible return of colour, motion and sound to each region give the crafting an emotional reason (Limited/Heuristic: narrative transportation; Heuristic: curiosity gap).
- Needs intentionally not targeted: competitive comparison, leaderboards, social pressure, urgency/FOMO, daily streaks, spending-driven status, gambling-style variable rewards.
- Why this player chooses this game: the brief's central promise — *music is not only heard, it is used* — is made literal in a crafting grammar the player can hold in their hands, then watch a village, a factory, a bridge or a forgotten stage answer with movement, light and a new musical layer.
- Thank You Test sentence: *"The player will be glad tomorrow that they played because the instruments they built were theirs, the rooms respected their thinking, the world visibly came back to life around them, and they could stop at a clean, saved ending without being hurried, shamed, or sold anything."* (Re-checked in `ethics-audit.md`.)

### Core experience
- Player fantasy: You are Melody, a small clockwork inventor with a keyhole heart and a workshop full of broken instruments — the one person who still believes every broken thing can make a beautiful sound.
- Player promise: *"Every broken part can become an instrument, and every instrument you build changes how the world answers you."*
- Tagline: *"When the world forgot how to sing, one little inventor discovered that every broken thing could make a beautiful sound."* (FACT-USER)
- Core action: In a side-view 2.5D diorama, **read** the room's sound signatures, **craft and tune** instruments at the workshop, then **aim and play** three Melody instruments plus (from `LVL-03-02` onward) one Coda-slot instrument played at Coda Perches so their sonic forces move, reveal, push and restore the environment.
- Core rule: Every instrument is assembled from a **Body** (which sets one of four sonic Verbs: Gust, Resonance, Pulse, Bloom), a **Material** (which sets one of four Affinities: Verdant, Clockwork, Memory, Heart), a **Core** (which shapes delivery: reach, arc, force, duration) and an optional **Accent** (a comfort modifier). A world receiver responds only when it receives its required Verb from an instrument whose Affinity matches the receiver family; Ensemble Locks require two to four signatures within a visible time window, and any Core or Accent of the correct Body and Material can satisfy a lock (ASM-009, DEC-007).
- Core loop: **Explore** the room → **read** signature plaques and see which objects are asleep or broken → **choose or recall** to the workshop → **assemble / tune / equip** three Melody instruments and, from `LVL-03-02`, one Coda-slot instrument → **aim and play** to wake a receiver → **watch** the world respond (wind lifts, ghost iron holds, waves push, memory blooms) → **chain** forces to latch a Chord Seal → walk through the opened path to the Chord Crown → **afterglow** (Movement Complete, Echo Motes, story beat, return or continue).
- Win condition: **Stage** — latch every required Chord Seal, then reach the stage's Chord Crown. **Region** — complete its story stages, restore its Region Chord and hear its Living Voice. **Game** — collect all four Living Voices, reach the Quiet Spire's Last Score, choose one of two finales and complete it.
- Fail condition: **None by design** (`ASM-007`, `ASM-018`, DEC-009). There is no health, damage, timer, enemy, lives or fail screen. Leaving safe ground triggers a gentle Coda Lift to the last safe spot. **Rewind 5 s** and **Reset Room** are always free and do not affect saved progress.
- Session length (target): 25–40 minutes = one stage (8–20 min), a short workshop visit (3–8 min), story beats and map review (`ASM-006`).
- Intended emotional / cognitive experience: tactile curiosity → absorbed tinkering → the "aha" of a sound force waking an object → delight at a multi-force chain → warm closure at a Movement Complete; across regions, gentle mystery about Aurel and the Great Silence resolving into pride, connection and a bittersweet, hopeful finale.
- Natural stopping point: every stage ends at `SCR-COMPLETE-01` (Movement Complete) with an honest summary, autosave, and a clear choice to return to the workshop/map or quit; every region ends at `SCR-COMPLETE-02` (Region Chord Restored) with a Living Voice and a clean save. The workshop hub is likewise a safe stopping point.

## Classification (keep axes separate)

| Axis | Value | Source |
|---|---|---|
| Experience / genre (primary) | creative crafting / puzzle adventure | FACT-USER ("Story-driven musical adventure / Creative crafting") |
| Secondary genre influences | narrative adventure, sandbox workshop, music toy | FACT-USER |
| Session model | level session grouped by region; workshop hub between stages | ASM-006 |
| Content structure | 4 regions, 14 handcrafted story stages, 6 optional Echo Studies, one workshop hub | ASM-005, DEC-010 |
| Dimension | **2.5D** — 3D models constrained to the X–Y gameplay plane, layered painted backdrops and foreground cards, 2.5D soft-depth UI | ASM-008, DEC-006 |
| Camera | side-view perspective diorama; fixed play plane at Z=0, gentle horizontal follow, no free camera | ASM-027, DEC-006 |
| Art style | handcrafted clockwork storybook: tactile, warm, luminous, painterly-metal; soft toys with visible mechanisms | ASM-008, DEC-006 |
| Asset representation | hybrid: modular 3D meshes for characters, instruments, objects and foreground props; painted 2D far/mid/near backdrop layers; 2D 2.5D-look UI | ASM-008, DEC-019 |
| Interaction model | move, climb, aim, hold/tap play, switch instrument, interact, craft/assemble (drag/select), tune, choose dialogue | DEC-007, DEC-009 |
| Narrative model | character-led linear story with one final binary choice and two complete endings; environmental restoration and collectible Echo Letters | ASM-011, DEC-011 |
| Complexity | layered — instrument grammar → four verbs → four affinities → world receivers → timed Ensemble Locks → Coda Perch four-instrument ensembles | ASM-009, DEC-013 |
| Platform | Windows 10/11 PC via Steam; Steam Deck verified target | ASM-002, DEC-005 |
| Input | keyboard + mouse; XInput gamepad; full remapping | ASM-002, ASM-020 |
| Business model | premium one-time purchase (USD 19.99 base, `ASM-003`); no ads, IAP, subscription, battle pass or live ops | ASM-003, DEC-004 |
| Production scale | small team (6–7 people), 10–12 months, USD 220k–300k assumption | ASM-014 |
| Audience | family-friendly players aged 9+; reading age 9+; cozy, creative and music-curious players of all ages | ASM-004 |
| Preset (Prototype / Standard / Full) | **Standard** | ASM-001, DEC-001 |

## Audience and constraints
- Intended audience / age band: **9+**, family-friendly, reading age 9+ (`ASM-004`). The story touches on a missing grandparent, collective silence and repairing a family mistake; there is no violence, gore, combat, horror, gambling or adult content. Copy is warm, concrete and short.
- Age / safety considerations: the game is not child-directed advertising and collects no personal data. No ads, purchases, external links, chat or user-generated content exist in the product. A static privacy notice is available from the store page and in the local manual; no parental gate is needed because no purchase, data sharing, external link or online feature exists inside the game.
- Accessibility needs: full play with sound off through a visual Sound Language (shaped ribbons, rings and sigils per Verb; shape + pattern for Affinity), reduced-motion mode, high-contrast mode, colourblind-safe palette plus shape/icon/pattern backups, 150% text, remappable keyboard and gamepad controls, hold-free toggle options, captions for all meaningful audio cues, no more than 3 flashes per second, no full-screen white flash, pause anywhere and autosave. Measurable rules are owned by `accessibility-localization.md`.
- Team / skills: 6–7 people — 1 designer/producer, 2 Unity developers (domain/simulation and presentation/UI/tools), 1–2 3D artists (modular instruments, characters, props), 1 2D/UI artist (backdrops, icons, UI), 1 contract composer/sound designer, QA shared part-time (`ASM-014`).
- Time / budget constraints: 10–12 months to launch, USD 220k–300k cash assumption including contract audio, art and QA (`ASM-014`, `ASM-025`; validate with vendors). Standard scope is 14 story stages plus 6 optional studies; Echo Studies are the first cut list.
- Technical constraints: Unity 6 LTS with URP, 2.5D plane-constrained play, deterministic 20 Hz sound-field domain (no dynamic Unity physics for puzzle outcomes), data-driven instruments/objects/stages with schema validation and replay solver, local save only, PC/Steam Deck budgets (`ASM-019`).
- Reuse opportunities (FACT-PROJECT): the WaterWheel organization hosts `WaterWheelSite/unity-publishing-pipeline` (build-once, publish-everywhere pipeline; top-level `pubpipe`, `profiles`, `unity`, `tests`) and `WaterWheelSite/game-dev-unity-skills` (shared Unity skills and patterns; top-level `gameplay-skill`, `handbook`, `standards`, `requirements`). The `music-workshop` repository is empty at creation; no prior game project or art asset exists for this title. Gate 2 records both org repositories as `CONFIGURE` tooling/reference reuse only; all runtime game systems and assets are `NEW`.

## Experience Hypothesis
> "For curious, creative players aged 9+ who enjoy tactile building, cozy worlds and fair puzzles, Music Workshop delivers the fantasy of a little clockwork inventor whose handmade instruments physically reshape a world that has forgotten music, through assembling instruments from modular parts and aiming their Gust, Resonance, Pulse and Bloom forces at matching world receivers; and it succeeds if, in a moderated prototype playtest with 5 target players, at least 4 of 5 understand the goal of each of the first two prototype rooms unaided, at least 4 of 5 can explain unprompted that Body and Material choices mattered, at least 4 of 5 want to build another instrument, median enjoyment is at least 4/5, median perceived fairness is at least 4/5, and there are zero crashes or P0 blockers."

## Risks and unknowns
- The one thing that must be fun: **expressive instrument play that visibly and audibly reshapes the room** — the moment a sound you built wakes a flower, reveals a ghost bridge or shoves an ore cube, and the next sound chains onto it.
- Largest design risk: the workshop collapses into a menu-matching chore ("find the icon, craft the counter") and loses the tactile joy of invention; or Ensemble Locks become fiddly switch-fests (`RSK-001`, `RSK-002`, `RSK-007`).
- Largest technical risk: 1,200 instrument configurations (192 part combinations × 5 tunings, with 5 accent states including none) staying visually coherent and audibly pleasant while running at 60 FPS on the minimum PC and Steam Deck, alongside a deterministic multi-force sound-field simulation (`RSK-003`, `RSK-004`, `RSK-010`).
- Assumptions (`ASM`): `ASM-001`–`ASM-030` in `registers/assumptions.md`.
- Open questions (`OQ`): `OQ-001`–`OQ-014` in `registers/open-questions.md`.

Key assumptions summary:
- `ASM-001` Standard preset (default selection rule). `ASM-002` Windows/Steam + Steam Deck. `ASM-003` premium USD 19.99, no ads/IAP. `ASM-004` audience 9+, family-friendly. `ASM-005` 4 regions × (4+4+3+3) = 14 story stages + 6 Echo Studies. `ASM-006` 25–40 min sessions. `ASM-007` no fail state. `ASM-008` 2.5D = plane-constrained 3D + painted layers. `ASM-009` 1,200 instrument configurations. `ASM-010` deterministic 20 Hz domain. `ASM-011` two-ending final choice. `ASM-012` no full voice-over. `ASM-013` English-only launch, keyed strings. `ASM-014` 6–7 person team, 10–12 months. `ASM-015` original adaptive score. `ASM-016` free unlimited hints. `ASM-017` Echo Dust economy totals. `ASM-018` no fail condition. `ASM-019` PC/Deck performance budgets. `ASM-020` accessibility baseline. `ASM-021` three local save slots. `ASM-022` no runtime telemetry. `ASM-023` difficulty targets. `ASM-024` human-final art with prompt-pack concept support. `ASM-025` price/budget. `ASM-026` no committed post-launch content. `ASM-027` camera framing. `ASM-028` workshop recall from stage checkpoints. `ASM-029` 6–8 hour main path. `ASM-030` Coda hint companion.

## Smallest prototype
- Smallest prototype that tests the fun and the two risks: a Unity 2.5D greybox vertical slice of **2 rooms (about 12–16 minutes)** plus the **Crafting Bench** with two bodies and two materials:
  - **Room P1 — "The Unlocked Door"** (`LVL-01-01` layout): pre-built Practice Flute (Gust + Verdant); wake two Sleepbells, raise a leaf step, collect one Echo Mote, enter the Chord Crown. Tests movement, aiming, channeling, Breath, receiver readability and the visual/audio response of a matching sound.
  - **Room P2 — "The Sleepy Festival Stage"** (`LVL-01-03` layout adapted): the player unlocks Piano, Lumen Quartz and Chime at a mid-room parts crate, returns to the bench (or uses a prototype "Bench" overlay), assembles a Crystal Piano (Bloom + Memory), restores two Forgotten Places inside an 8-second Ensemble window and combines that with the Practice Flute on a Sleepbell to latch the final seal. Tests whether Body + Material choice is understood, whether crafting feels like invention rather than a menu errand, and whether chaining two forces is fun.
  - Includes the full minimal flow: title → workshop-bench overlay → pre-stage briefing → room load → aim/play → wake/reveal/push → Chord Seal latch → Movement Complete → save → quit/resume; free Rewind and Reset; pause; settings with reduced motion and sound-off.
  - Placeholder list: `TEMP-ASSET-001`–`TEMP-ASSET-012` (greybox capsule Melody, capsule Coda, placeholder flute and piano modules, placeholder sleepbell/forgotten stage/mote/crown meshes, flat-colour backdrops, three UI panels, nine greybox SFX, one placeholder music loop). All are recorded in `test-notes.md` and replaced by the assets in `asset-engine.md`.
- Success criteria (see `references/quality-gates-and-validation.md` Gate 4; all thresholds are `ASM`):
  - At least 4 of 5 target players understand the goal of P1 unaided (observed, not prompted).
  - At least 4 of 5 target players want to play the next room.
  - Median enjoyment at least 4/5; median perceived fairness at least 4/5.
  - At least 4 of 5 can explain unprompted that Body (Verb) and Material (Affinity) choices mattered in P2.
  - Median time to assemble the first instrument at the bench is at most 90 seconds; at least 4 of 5 describe crafting as "building" or "inventing" rather than "shopping" or "matching".
  - Zero crashes or P0 blockers; input-to-feedback at most 100 ms on the minimum target PC.
- Test method: moderated think-aloud playtest with 5 target players (9+ with guardian consent for minors; adult consent otherwise), observation notes, 5-point enjoyment/fairness items, short free-recall questions about why the instrument worked, stored without personal data (`test-notes.md` §6).
