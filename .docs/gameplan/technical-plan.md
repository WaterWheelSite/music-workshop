# Technical Plan — Music Workshop: The Symphony of a Silent World

Owner of the Unity baseline, system architecture, save format, determinism policy, performance budgets, platform adaptation, build/CI/rollback and debug-strip plan. General engineering standards live in `references/unity-production-standards.md`; exact simulation formulas live in `simulation.md`; tests live in `test-notes.md`.

## 1. Technical baseline

| Item | Decision | Exact version or rule | Reason | Owner |
|---|---|---|---|---|
| Unity version | Unity 6 LTS | **6000.0.x LTS**; pin the exact patch in `ProjectSettings/ProjectVersion.txt` at project start and record it in the build notes | Stability and LTS support through production | Tech lead |
| Render pipeline | **URP** (3D Forward+ renderer; 2D UI canvas separate) | URP 17.x package matching Unity 6000.0 LTS; verify exact URP version in `Packages/manifest.json` and lock it | 2.5D plane-constrained 3D + 2D layered cards + UI; PC/Deck performance | Tech lead |
| Scripting backend | **IL2CPP**, x86-64 | Managed stripping level Low/Medium for Windows; no Mono release build | Performance, stability, Steam Deck Proton/SteamOS compatibility | Tech lead |
| Minimum OS | Windows 10 21H2+ 64-bit; SteamOS 3 / Steam Deck | Verify current Steam requirements (`POL-003`) at submission | PC + Deck launch | Producer |
| Input | **Unity Input System** | 1.11.x or current LTS-compatible; `InputActionAsset` with generated actions; full rebinding | Keyboard/mouse + XInput gamepad + remapping | Tech lead |
| UI text | **TextMeshPro** + Unity UI | Package matching Unity 6 LTS; font assets generated from Fraunces and Atkinson Hyperlegible | Crisp text, fallback, 150% scaling | UI lead |
| Localisation | **Unity Localization** | 1.5.x or current LTS-compatible; keyed string tables | English launch, keyed strings, pseudo-localisation | UI lead |
| 2D/3D tools | URP 3D + Cinemachine 3 + Addressables 2.x | Pin exact versions in `Packages/manifest.json`; no physics for puzzle outcomes | 2.5D staging, camera follow, per-region loading | Tech lead |
| Data format | ScriptableObjects for authored content + JSON `music-stage/1` import/export; JSON save | Stable IDs; schema validation before build | Designer workflow, testable content, replay | Tech lead |
| Testing | **Unity Test Framework** EditMode + PlayMode | Package matching Unity 6 LTS; host Python tools `replay_stage.py`, `economy_sim.py`, `validate_package.py` | Deterministic domain, content replay, package audit | QA lead |
| Version control | Git + Git LFS | LFS for `.fbx`, `.psd`, `.png`, `.wav`, `.ogg`, `.mp4`; lock large binaries on edit | Team workflow and repo size | Tech lead |
| Build targets | StandaloneWindows64 (Steam) + Steam Deck compatibility | Steamworks upload via `unity-publishing-pipeline` configured for Music Workshop | Launch platform scope | Producer |

**Vendor naming rule:** no ad SDK, ad network, IAP service, analytics service or notification provider is used (`N/A — none exist in v1.0`). Optional platform functions are limited to Steam overlay/Steam Input/Steam Deck compatibility; no online service, account, cloud save or crash uploader is integrated.

## 2. Architecture and key systems

**Assembly boundaries:** `Game.Domain` (pure C# deterministic rules, no UnityEngine references), `Game.Application` (use cases and orchestration), `Game.Infrastructure` (save, file system, settings, audio output, Steam adapter), `Game.Presentation` (MonoBehaviours, UI, animation, camera, VFX), `Game.Content` (ScriptableObjects, schema DTOs, validators), `Game.Editor` (stage editor, validators, build checks), `Game.Tests.EditMode`, `Game.Tests.PlayMode`. Dependency direction: Presentation/Infrastructure → Application → Domain; Content referenced by Application/Presentation, never reverse. Domain types are plain classes/structs with no scene dependencies.

| System ID | System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|---|
| `SYS-001` | Input and Intent Router | Map keyboard/mouse/gamepad to intents, remapping, hold-free toggle, focus-loss detection | `InputIntent` events; `Rebind(action, binding)` | Disabled/unplugged device falls back to keyboard; remap conflict resolved locally; no network | Replay intents via `FakeInputSource`; remap and focus tests |
| `SYS-002` | Instrument Assembly and Catalog | Compose Body/Core/Material/Accent/Tuning, stats, names, 1,200 configurations, validation | `Assemble(design) -> InstrumentSpec`; `GetUnlockedParts` | Invalid combinations rejected with reason; missing part unlock does not corrupt Vault | Pure EditMode catalog tests; 24-combination socket audit data |
| `SYS-003` | Resonance Field Simulation | 20 Hz fixed-tick domain: Melody, Breath, field shapes, Pulse waves, LoS, contact, timers, chain mask | `Tick(commands) -> DomainEvents`; `Snapshot`; `Hash` | Deterministic failure guards; invalid data rejected at load; no runtime randomness | `VAL-SIM-01..09`, state-hash fixtures, 100-run repeatability |
| `SYS-004` | World State: Receivers, Ensembles, Seals, Coda Perch | Receiver state machines, Ensemble windows, Chord Seal latches, Crown completion, Coda Perch pulse | `ActivateReceiver`; `TickWindows`; `LatchSeal`; `AssignCodaSlot` | Window expiry resets only non-latched members; latched seals persist; no soft-lock | EditMode state tests; boundary tick tests |
| `SYS-005` | Stage and Content Loader / Validator | Load region scene + stage JSON/ScriptableObject, validate IDs and invariants, enter/exit stage, checkpoints | `LoadStage(stageId)`; `ValidateStage(data)`; `UnloadStage` | Missing/invalid stage shows `SCR-ERROR-01`, returns to map; no partial play | Schema tests, replay bot, all 20 stage validations |
| `SYS-006` | Progression, Vault, Satchel and Echo Dust Ledger | Unlock schedule, 24-slot Vault, 3+1 loadout slots, 4 presets, dust ledger, Tune tiers, cosmetics, idempotent grants | `GrantFirstClear(id)`; `BuyTune(designId)`; `ResetTune`; `Dismantle`; `BuyCosmetic` | Insufficient dust refuses with no change; duplicate claims ignored; refunds exact | Ledger tests; economy simulator 10,000 × 3; save/load mutation tests |
| `SYS-007` | Save / Backup / Migration | Three local slots + global settings; atomic write, `.bak`, checksum, schema version, migration, stage checkpoint | `LoadSlot`; `SaveAtomic`; `LoadBackup`; `Migrate` | Corrupt primary → `.bak` → recovery dialog; never silently deletes; storage error shown in plain language | Fault-injection (kill mid-write, full disk, corrupt), migration chain tests |
| `SYS-008` | UI Screen Stack, Tutorial and Hint Service | Stack navigation, modals, debounce, focus, tutorial prompts, Coda Nudge tiers from validated solution data | `Push(screen)`; `Pop`; `ShowToast`; `GetHintTier`; `CompleteTutorialStep` | Back closes top modal first; hint data missing hides hint with plain message; no dead ends | PlayMode UI tests; hint Plan replay tests; focus/back tests |
| `SYS-009` | Adaptive Audio and Music Director | Region base/layer stems, crossfades, ducks, quiet dips, focus handling, mixer groups | `PlayCue(cueId)`; `SetLayer(name, active)`; `Duck`; `SetMix` | Missing stem fails silently to base; audio device change reinitializes; no network | Audio event recorder adapter; loudness/loop tests; focus tests |
| `SYS-010` | Instrument Synth and Layered Playback | Four-layer instrument performance (body + core + material + accent filter), quantised to region scale, Test Phrase, pooled sources | `PlayInstrument(spec, context)`; `StopAll`; `SetRegionScale` | Voice cap steals lowest priority P3; active reward/body layers protected; sound-off produces no calls | Waveform/screenshot-in-sound-off tests; layer count; latency |
| `SYS-011` | Animation and Feedback Director | Animation state selection, reward step mapping, camera nudge, hit-stop, reduced-motion overrides | `Play(animId)`; `SetReducedMotion`; `FireReward(step)` | Any missing clip falls back to deterministic static pose; never leaves partial state | Animation event log tests; reduced-motion comparison |
| `SYS-012` | Coda Companion and Sensor | Follow/idle, voice and Mote direction hints, Coda Lift, Coda Perch visual/timing hooks | `RequestHint`; `FindNearestVoice`; `StartLift`; `PerchPlayback` | Sensor returns none gracefully; lift always has a safe target | Safe-spot tests; voice sensor range tests |
| `SYS-013` | Localisation and Accessibility Settings | Store/reload settings, keyed string lookup, font fallback, text scale, high contrast, colourblind palette, reduced motion, captions | `GetString(key)`; `ApplySettings`; `OnLocaleChanged` | Missing key shows `[key]` in dev and English fallback in release; no crash | Pseudo-locale scan; 150% layout; missing-key test |
| `SYS-014` | Camera and Presentation Adapter | Side-view follow camera, room bounds, parallax, depth sorting, story-shot framing, stage transitions | `Follow(target)`; `SetRoom(bounds)`; `PlayShot(id)` | Reduced motion cuts camera nudge/slow-mo; camera clamps to bounds | Camera readability tests; aspect matrix; reduced motion |
| `SYS-015` | Workshop Hub and Restoration State | Hub hotspots, restoration overlays, cosmetic application, map table, return-to-workshop checkpoint | `RefreshHub(milestoneMask)`; `OpenHotspot(id)`; `RecallFromStage` | Missing overlay skips gracefully; recall always saves checkpoint first | Hub state tests; restoration overlay matrix |
| `SYS-016` | Build, Content Pipeline and CI Tooling | Compile, EditMode/PlayMode tests, stage validation/replay, asset/prompt audit, package/validate, build artifacts, size check | CLI `validate`, `test`, `build`; `publish` via configured WaterWheel pipeline | CI fails closed: any validation error blocks build; no auto-deploy without artifact check | Pipeline dry-run; checksum/artifact manifest |
| `SYS-017` | Diagnostics and Safe Error Reporting | Local rotating log (no PII), sanitized error classes, error dialog routing, performance markers | `Log(level, code)`; `ShowError(errorClass)` | Logs never include personal data; raw stack traces stay in dev builds only | Log redaction test; error dialog tests |
| `SYS-018` | Debug / QA Console (stripped) | QA-only flags (`MW_DEV`): unlock all, give dust, warp stage, show hitboxes, skip stage, state hash overlay | Editor/development console only; `#if MW_DEV || UNITY_EDITOR` | Entire assembly and prefab excluded from release builds; build validator fails if present | Release build scan; `MW_DEV` undefined check; prefab absence test |

**Platform/service adapters:** Ads, IAP, analytics, consent, notifications and cloud save are **N/A — not present in v1.0** (`DEC-004`, `DEC-017`, `ASM-022`). The Steam adapter is optional and only exposes overlay presence; the game runs fully offline if Steam is unavailable.

**Content data flow:** `data/levels/*.json` (`music-stage/1`) is imported into `Game.Content.StageDefinition` ScriptableObjects at build time; the same JSON is validated by the host validator and replay solver. Instrument parts, objects, unlocks, cosmetics, hints, localization keys, music cue mappings and reward rows are data assets keyed by stable IDs. Scenes: `Boot`, `MainMenu`, `Workshop`, `WorldMap`, `Stage_REG01`–`Stage_REG04`; `Persistent` (systems/UI/audio) loads once and stays additive; previous stage unloads before the next region loads. Addressables groups: `ui-core`, `ui-map`, `region-01`..`region-04`, `workshop`, `characters`, `audio-music`, `audio-sfx`; unload per stage except `ui-core`, `audio-music` bases and Persistent.

## 3. Data-driven content and validation

- **Stable IDs only:** stage IDs, object instance IDs, Seal IDs, hint keys, part IDs, unlock IDs and reward IDs are never array indices or display names. Display text is localized by key (`level/...`, `story/...`, `ui/...`).
- **Content pipeline:** `tools/validate_stage.py` checks every `music-stage/1` file against the rules in `levels.md` §3; `tools/replay_stage.py` runs the canonical `solutionSteps` through a reference domain implementation and must print `COMPLETE`; Unity EditMode tests re-run the same solutions through `Game.Domain`. CI fails if any stage fails validation, replay or hint-plan checks.
- **Hints from data:** the Coda Nudge Plan is generated from `solutionSteps` and a step interpreter; a test replays every Plan and fails the build if it does not progress the canonical solution.
- **Authored content changes:** any change to object rules, seals, cost, unlock or hint requires re-running the affected stage replays, requirement/traceability review and a `DEC` if the rule changed.

## 4. Save, load, versioning and migration

**What is saved per save slot:** `slotId`, `profileName`, `saveVersion`, `createdAt`, `updatedAt`, `playTimeSeconds`, `currentRegionId`, `currentStageId`, `unlockedStageIds[]`, `completedStageIds[]`, `grantedIds[]` (first-clear IDs for stages, motes, studies, region bonuses), `echoDust`, `vaultDesigns[]` (≤24: parts, tuning key, tuneTier, customName, designId), `satchelSlots[3]`, `codaSlot`, `loadoutPresets[4]`, `unlockedParts[]`, `unlockedCosmetics[]`, `ownedCosmeticIds[]`, `tuneTiersAvailable`, `stageCheckpoint` (`stageId`, `sealMask`, `moteMask`, `entryRoom`, `checkpointEntry`), story flags (`voice_1..4`, `chord_restored_1..4`, `letters_read[4]`, `stb_seen[60]`, `stb_skipped[60]`, `choice_final`, `ending_A_seen`, `ending_B_seen`, `postgame_unlocked`), tutorial flags (`tutorialSeen[]`, `hintOfferDismissed`), `endingStamps`. **Global settings** (not per slot): audio volumes, language, subtitles, captions, reduced motion, high contrast, colourblind palette, text scale, assisted aim, aim assist level, hold-free play, tutorial prompts, hint offers, screen shake, ambient motion, key bindings, last slot.

**When saved:** atomically after every stage complete, Chord Seal latch checkpoint, Echo Mote collect (debounced 250 ms), Tune/cosmetic purchase, Vault save/dismantle, part unlock, story beat seen, ending flag, region milestone, and settings change; on Pause → Return to Workshop / Quit; on application pause/focus loss. Debounce rapid writes to at most one write per 250 ms per file.

**Atomic write procedure:** serialize UTF-8 JSON to `slot_N.json.tmp` → flush/fsync (where available) → compute CRC32 checksum and prepend/append in a small envelope `{version, checksum, payload}` → if `slot_N.json` exists, copy it to `slot_N.json.bak` (previous valid save) → replace `slot_N.json` with `.tmp` (atomic rename on same volume) → delete `.tmp`. On load: read primary, verify JSON parse + checksum + version; if invalid, try `.bak`; if both invalid, open `SCR-ERROR-01` and do not overwrite until the player chooses Start New Game (which archives corrupt files as `corrupt_<timestamp>.json`).

**Size and corruption:** typical save ≤ 40 KB; hard cap 512 KB (24 designs + flags); oversized/unknown fields are ignored on load, not trusted. Saves contain no PII, no email, no account, no machine ID. No cloud save and no anti-tamper DRM; checksum detects corruption, not cheating.

**Version and migration chain:** `saveVersion` starts at 1. Migration example: a future v2 adding `endingStamps` maps v1 `ending_A_seen/ending_B_seen` into `endingStamps`, fills `cosmetics` defaults, and preserves `echoDust`/`vaultDesigns`; every migration is a pure function with fixtures for each previous version. A save with a newer version than the build refuses to load and offers "This save was made by a newer version" (no overwrite). Each migration test fixture lives in `tests/fixtures/saves/`.

**Simulation continuation:** stage checkpoint saves only latched seals, collected motes (dust granted at completion, not at mote pickup) and entry position; temporary dynamics reset. No mid-tween or mid-tick state is persisted, so an interrupted app resumes fairly from the last seal. Rewind snapshots are memory-only.

## 5. Determinism and repeatability

- Puzzle outcomes use the custom **20 Hz fixed-tick domain** (`simulation.md`), with fixed-point positions (1/1000 u), integer timers, deterministic update order and no runtime RNG. Unity Rigidbody/Physics is not used for puzzle outcomes and cannot cause cross-device drift.
- State hash: FNV-1a (offset basis 2166136261, prime 16777619) over a fixed field order of the domain state (`PARAM-037`); logged by QA overlay in development only. `VAL-SIM-09` runs 100 repeats × two seeds (`LVL-01-03`, `LVL-02-04`) × two device classes (minimum PC and Steam Deck) and requires identical hashes; EditMode tests cover all `VAL-SIM-01..08`.
- Floating-point use is limited to presentation interpolation (`renderTime`), never domain comparisons. Aim direction is quantised to 1/1000 before entering the domain, so identical input streams produce identical results.
- Stuck/out-of-bounds detection: 7 consecutive unsupported ticks (0.35 s) or Y < −2.0 u triggers Coda Lift; a stage validator rejects unreachable receivers or crowns; the replay solver checks for soft-locks. If a future controller/physics interaction differs by device, the QA policy is tolerance-based outcome validation plus solver-validated critical stages, not silent acceptance.

## 6. Performance budgets

All values `ASM` starting budgets (`ASM-019`); measure with Unity Profiler and platform tools on representative hardware. No mobile or WebGL targets exist at launch (N/A).

| Metric | Minimum PC (GTX 1050 / Ryzen 3 1200 / 8 GB) | Recommended PC (GTX 1660 / Ryzen 5 3600 / 16 GB) | Steam Deck (1280×800, 40-60 Hz) | Notes / validation |
|---|---|---|---|---|
| Resolution / FPS target | 1920×1080, 60 FPS target, never below 30 | 1920×1080 or 2560×1440, 60 FPS | 1280×800 handheld, 60 FPS target / 30 floor | Frame-time capture in the busiest region panels and four-voice finale |
| Draw calls | ≤ 300 in stage; ≤ 180 hub; ≤ 120 menu | ≤ 300 stage | ≤ 250 stage (Deck) | URP batching, shared atlases, LODs; reduce VFX first if exceeded |
| Working memory | ≤ 2.5 GB | ≤ 4.0 GB | ≤ 2.8 GB | Texture/audio streaming per region; unload previous region |
| Texture memory | ≤ 600 MB | ≤ 800 MB | ≤ 550 MB | BC7/BC5 compression; region cards streamed |
| Audio memory | ≤ 80 MB | ≤ 100 MB | ≤ 80 MB | OGG streams for music; 20 resident instrument layers |
| Build size | ≤ 3.5 GB | ≤ 3.5 GB | ≤ 3.5 GB | Art/audio dominated; verify Steam depot size |
| Cold start to menu | ≤ 8 s | ≤ 5 s | ≤ 10 s | No network calls; local save check |
| Stage load | ≤ 3 s | ≤ 2 s | ≤ 4 s | Region scene + Addressables; curtain hides load |
| Reset / stage restart | ≤ 0.8 s | ≤ 0.8 s | ≤ 1.0 s | Domain snapshot, no scene reload |
| Input to visible feedback | ≤ 100 ms | ≤ 100 ms | ≤ 100 ms | Profiler markers; feel test |
| GC allocation in gameplay | ≤ 1 KB/frame | ≤ 1 KB/frame | ≤ 1 KB/frame | Pooled events/sources; no LINQ in Tick |
| 30-minute soak | No leaks, stable FPS, stable memory | Same | Same, plus battery/heat check | Run in `LVL-03-03` and `LVL-04-02`; log memory every 5 min |

**Low-FPS behaviour:** simulation stays at 20 Hz and can catch up a bounded number of ticks (max 4 per rendered frame) without changing outcomes; beyond 1 s stall the game pauses and shows a gentle "Catching up" indicator, then resumes from the next tick. **Memory warning (Deck):** unload previous region's Addressables group and VFX pools first; no gameplay logic is discarded. **30-minute soak** is a release gate; **battery/heat** on Deck is checked with a 30-minute handheld run at target frame rate.

## 7. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ad flow differences | Save / lifecycle notes |
|---|---|---|---|---|---|---|
| Windows 10/11 PC (Steam) | StandaloneWindows64, IL2CPP; build ≤ 3.5 GB; Steam build via configured `unity-publishing-pipeline` | 25–40 min sessions, 6–8 h main path | None | Keyboard+mouse, XInput gamepad; full remap | N/A — no ads or IAP | Three local slots in `%USERPROFILE%/AppData/LocalLow/WaterWheel/MusicWorkshop`; atomic save; alt-tab auto-pause |
| Steam Deck (SteamOS 3) | Same build via Proton/Steam Play; Verified target | 15–30 min handheld sessions; suspend/resume | Reduce VFX density and particle cap; 1280×800 UI preset; 40-60 Hz target | Built-in controller layout; full gamepad; readable text at 7-inch scale | N/A | Suspend/resume mid-stage tested; no launcher, no network; touch keyboard not required |

**Policy register links:** `POL-001`–`POL-004` (Steam store assets/page/Deck/refund), `POL-005` (AI disclosure), `POL-006`/`POL-007` (ESRB/PEGI), `POL-009`–`POL-011` (privacy if ever collected; none is), `POL-012` (WCAG 2.2 AA). Verify current platform policy at store-page, beta and launch.

## 8. Build, CI, release and rollback

- **Versioning:** SemVer `MAJOR.MINOR.PATCH` + build number; artifact names `MusicWorkshop_<version>_Win64_<gitSha7>.zip`; tag `v<version>`; build metadata file includes Unity version, package lock hash, stage-data revision, asset prompt-pack hash.
- **Reproducible build steps:** (1) `python tools/validate_package.py`; (2) `python tools/validate_stage.py data/levels/*.json`; (3) `python tools/replay_stage.py` on the 10 sample stages; (4) `python tools/economy_sim.py` (expected totals/pass); (5) Unity batchmode EditMode tests; (6) PlayMode smoke tests (load every scene, start each sample stage, run UI smoke); (7) Addressables build; (8) StandaloneWindows64 IL2CPP build; (9) debug-symbol/pdb strip check and debug-menu absence scan; (10) size and performance gate; (11) upload artifact and manifest checksum. CI uses the studio pipeline; the steps are scripted in `tools/` so they run locally too.
- **Release:** staged Steam branches (`internal` → `beta` → `default`), test the exact depot on Windows and Steam Deck before promoting; store page review, content survey, age-rating questionnaires and privacy notice before launch (`release-legal.md` §4). **Rollback:** promote the previous known-good Steam build back to `default` within one hour of a P0 regression; content is local so no server rollback is needed; save schema migration is forward-only but every new build must read the previous schema.
- **Kill switches / flags:** no remote feature flags or live-ops service exist. Local internal QA flags (`MW_DEV`) are compile-time and absent from release. If a future patch adds optional content, it ships as a local data/patch build with the same validation gate.
- **Debug/cheat menu (QA only):** `MW_DEV` console lists: `unlock_all` (all stages/parts/studies), `give_dust N`, `set_tier N`, `warp_stage ID`, `skip_stage`, `show_hitboxes`, `show_state_hash`, `dump_state`, `set_time_scale 0.25-2`, `force_ending A/B`, `reset_save`. Access gate: Editor and `MW_DEV` development builds only, launched by command-line flag `-mwdev`; release builds exclude `Game.Editor` and `Game.Debug` assemblies, `UNITY_EDITOR` and `MW_DEV` are undefined, and the release validator scans the artifact for the console prefab name and strings (`MW_DEV_CONSOLE`, `give_dust`) and fails on any hit.
- **Coding standards:** C# nullable enabled in Domain; no `UnityEngine` in Domain; events unsubscribed in `OnDisable`; no per-frame allocations in hot paths; no magic numbers outside `GameConstants`/data assets; structured log codes only (no PII); branch naming `feat/`, `fix/`, `content/`, `docs/`; PR review by a second developer for domain/save/audio changes; architecture decisions recorded in `registers/decision-log.md`; third-party packages only via licence register.

## 9. Technical acceptance checklist

- [x] Unity version, pipeline, packages, project settings and reproducible build steps are recorded (exact patch locked at project start).
- [x] Every system has responsibility, interface/events, failure/offline behaviour and test hooks.
- [x] Ads, purchases, analytics, consent and notifications are explicitly absent behind no runtime dependency; the game runs fully offline.
- [x] Save is atomic with `.bak` backup, checksum, version number and migration chain; clock manipulation is irrelevant because no timer/streak/offline currency exists.
- [x] Determinism approach is honest and testable: custom fixed-tick domain, state hashes, 100-run repeatability on two device classes; Unity physics is not used for puzzle outcomes.
- [x] Performance budgets include 60 FPS target / 30 FPS floor, memory, load time, build size and a 30-minute soak.
- [x] Platform adaptation table covers Windows PC and Steam Deck; policy entries exist and are referenced.
- [x] Debug/cheat menu is listed with access gate and release-strip proof.
- [x] Multiplayer/network is not requested; no networking is designed.
- [ ] Package/CI execution, hardware profiling, Deck verification, save fault-injection and release build scan — **HOLD — verification pending a build**.

**Compliance note:** this file owns technical architecture, save mechanics and build policy. Exact domain rules are in `simulation.md`; stage data rules in `levels.md`; performance targets are repeated nowhere else; tests in `test-notes.md`; release/legal items in `release-legal.md`.
