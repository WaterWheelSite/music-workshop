# Music Workshop — The Symphony of a Silent World

> *"When the world forgot how to sing, one little inventor discovered that every broken thing could make a beautiful sound."*

A story-driven **2.5D musical crafting adventure** in which **Melody**, a little clockwork inventor, rebuilds her missing grandfather's workshop and creates unique instruments whose sounds physically reshape a world that has forgotten music.

- **Genre:** creative crafting / puzzle adventure / narrative
- **Audience:** family-friendly, 9+
- **Platform:** Windows 10/11 PC via Steam; Steam Deck Verified target
- **Business model:** premium one-time purchase; no ads, no IAP, no analytics, no daily loop
- **Preset:** Standard — complete design and implementation-plan package

## Design and implementation package

The full package lives in [`.docs/gameplan/`](.docs/gameplan/). Start with the master document:

- **[GAME-DESIGN.md](.docs/gameplan/GAME-DESIGN.md)** — complete master design and implementation plan
- [PROGRESS.md](.docs/gameplan/PROGRESS.md) — gate status, open counts, validation evidence and next actions
- [profile.md](.docs/gameplan/profile.md) — Game Profile, needs, classification and falsifiable Experience Hypothesis
- [mechanics.md](.docs/gameplan/mechanics.md) — instrument grammar, controls, four Verbs, 29 objects, Ensemble Locks and Coda Perch
- [levels.md](.docs/gameplan/levels.md) — 4 regions, 14 story stages, 6 Echo Studies and 10 fully specified samples
- [narrative.md](.docs/gameplan/narrative.md) — cast, 60 story beats, four mystery boxes and two endings
- [economy.md](.docs/gameplan/economy.md) — Echo Dust ledger, unlocks, Tune tiers and free-completion proof
- [simulation.md](.docs/gameplan/simulation.md) — deterministic 20 Hz sound-field domain
- [screens-and-ui.md](.docs/gameplan/screens-and-ui.md) — 27 screens, 2.5D UI system, tokens and Unity UI plan
- [art-assets.md](.docs/gameplan/art-assets.md) — art direction, 2.5D representation and asset contracts
- [animation-audio.md](.docs/gameplan/animation-audio.md) — 170 animations, 121 SFX bases / 222 variants, 30 music stems
- [technical-plan.md](.docs/gameplan/technical-plan.md) — Unity 6 LTS architecture, save system, budgets, CI and release plan
- [accessibility-localization.md](.docs/gameplan/accessibility-localization.md) — measurable accessibility rules `A11Y-01`–`20`
- [test-notes.md](.docs/gameplan/test-notes.md) — 127 test cases, playtest protocols and honest Gate 4/6 status
- [release-legal.md](.docs/gameplan/release-legal.md) — production plan, store, legal, licences and sign-off checklist
- [asset-engine.md](.docs/gameplan/asset-engine.md) — 529 standalone asset prompts + 175 source-only rows
- [registers/](.docs/gameplan/registers/) — requirements, assumptions, decisions, open questions, risks, policy, IDs and traceability

## Status

**Design package complete.** Prototype testing and release verification are intentionally **HOLD**:

- **Gate 4 — Prototype:** `HOLD — awaiting prototype test results` (`OQ-004`)
- **Gate 6 — Release readiness:** `HOLD — verification pending` (`OQ-014`)

No playable Unity build exists in this repository yet. Host-side checks on the design data pass:

```powershell
python tools/validate_package.py
python tools/validate_stage.py
python tools/replay_stage.py
python tools/economy_sim.py
```

- Package validator: **PASS — 0 errors** (`tools/validation_result.txt`)
- Stage validator: **PASS 10/10** sample stages
- Host canonical replay: **COMPLETE 10/10** (design-data check; Unity runtime replay `HOLD`)
- Economy simulator: **PASS** — 10,000 runs × 3 cohorts, 0 negative balances, 0 blocked stages
- Asset prompt coverage: **529 generated prompts / 175 source-only rows / 0 missing**

## Repository layout

```text
.docs/gameplan/          Design and implementation package (master doc, sections, registers, data, asset-engine)
tools/                   Reproducible generators, host stage validator/replay, economy simulator, package validator
README.md                This file
```

## Next step

Build the Unity 2.5D greybox prototype (`LVL-01-01` + adapted `LVL-01-03` with the Field Bench and 12 `TEMP-ASSET` placeholders) and run the 5-player Round 1 playtest described in `test-notes.md` §6.2 to move Gate 4 from `HOLD`.
