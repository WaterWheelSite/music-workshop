#!/usr/bin/env python3
"""Generate requirements.md, test-notes.md, traceability.csv and id-registry.md."""
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spec_tests import REQS, TESTS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, ".docs", "gameplan")
REG = os.path.join(DOCS, "registers")
os.makedirs(REG, exist_ok=True)


def md(x):
    return str(x).replace("|", "/").replace("\n", " ").strip()


REQ_META = {
    "REQ-001": ("MECH-001; MECH-007; CTRL-03; CTRL-12", "SYS-002; SYS-010; SYS-011", "GAME-002; GAME-004; GAME-008", "BODY-*; CORE-*; MAT-*; ACC-*; PARAM-009..018; AST-INS-*; SFX-INS-*"),
    "REQ-002": ("MECH-002; CTRL-01..05; CTRL-14", "SYS-001; SYS-003", "GAME-001; GAME-003", "PARAM-003..008; ANM-CH-001..010; SFX-INS-001..004"),
    "REQ-003": ("MECH-003..008; MECH-015", "SYS-003; SYS-004", "GAME-001; GAME-003", "PARAM-009..022; VAL-SIM-01..06; OBJ-007..023; AST-VFX-001..004"),
    "REQ-004": ("MECH-007; OBJ-003", "SYS-003; SYS-004", "GAME-003", "OBJ-007..023; AST-UI-015; AST-UI-016; DM-004"),
    "REQ-005": ("OBJ-001..029; MECH-008", "SYS-004", "GAME-001; GAME-005", "PARAM-023..028; ANM-GP-003..029; ANM-GP-103..129; SFX-GP-003..029"),
    "REQ-006": ("MECH-009; MECH-012; CTRL-08; CTRL-09", "SYS-004; SYS-008", "GAME-005; GAME-007", "PARAM-028; PARAM-029; OBJ-004..006; DM-015; SCR-COMPLETE-01"),
    "REQ-007": ("MECH-010; MECH-011; CTRL-06", "SYS-004; SYS-012", "GAME-005; GAME-010", "PARAM-021; PARAM-022; OBJ-029; LVL-03-03; LVL-04-02; DM-010..012"),
    "REQ-008": ("MECH-013; SCR-PLAY-04", "SYS-008", "GAME-008", "SCR-PLAY-04; DM-023; ANM-FX-012; SFX-CH-008"),
    "REQ-009": ("MECH-016; SCR-STORY-01", "SYS-008", "GAME-008", "LVL-01-01..04; LVL-02-01..04; LVL-03-01..02; AST-UI-023"),
    "REQ-010": ("LVL-01-01..04-03B; LVL-X-01..06; REG-01..04", "SYS-005; SYS-016", "GAME-005; TOOL-01", "data/levels/*.json; PARAM-021; LVL-*"),
    "REQ-011": ("STB-001..060; CH-01..CH-10; EL-01..EL-04; RESTORE-01..04", "SYS-008; SYS-009", "GAME-008; GAME-009", "SCR-STORY-01; SCR-JOURNAL-01; AST-UI-023; AST-UI-024; ANM-CH-*; SFX-CH-001..032; AST-CH-*"),
    "REQ-012": ("STB-048..060; LVL-04-03A; LVL-04-03B; VOICE-04", "SYS-005; SYS-008", "GAME-005; GAME-008", "SCR-FINALE-01; SCR-END-01; AST-UI-025; AST-END-001..006; MUS-008A; MUS-008B"),
    "REQ-013": ("SCR-HUB-01..05; CTRL-06; CTRL-12", "SYS-015; SYS-006; SYS-008", "GAME-006; GAME-008", "AST-ENV-WKS-*; AST-ENV-COS-01..06; COS-01..06; PARAM-022; PARAM-031"),
    "REQ-014": ("CUR-01; SRC-01..04; SNK-01..09; UNL-01..15; COS-01..06", "SYS-006; SYS-007", "GAME-006", "PARAM-018; PARAM-032..035; economy_sim.py; SCR-HUB-04; SCR-HUB-05"),
    "REQ-015": ("SCR-BOOT-01..SCR-CONFIRM-01; CTRL-13", "SYS-008; SYS-014", "GAME-008", "AST-UI-001..030; ANM-UI-001..020; ANM-SCR-001..012; SFX-UI-001..020"),
    "REQ-016": ("AST-*; ASSETS-01; ASSETS-02", "SYS-005; SYS-014", "ASSETS-01; ASSETS-02", "AST-ENV-*; AST-CH-*; AST-INS-*; AST-OBJ-*; AST-VFX-*; AST-UI-*; AST-END-*; data/asset-register.csv"),
    "REQ-017": ("ANM-UI-001..020; ANM-SCR-001..012; ANM-CH-001..036; ANM-GP-003..029; ANM-GP-103..129; ANM-FX-001..012; ANM-AMB-001..036; DM-*", "SYS-011", "GAME-011", "ANM-*; ANM-FX-001..012; animation-audio.md"),
    "REQ-018": ("SFX-INS-001..020; SFX-GP-003..029; SFX-CH-001..032; SFX-UI-001..020; SFX-AMB-001..008; SFX-RWD-001..014; MUS-001..008B; HAP-001..008", "SYS-009; SYS-010", "GAME-004; GAME-009", "AUDIO-01; SFX-*; MUS-*; HAP-*; asset-engine.md"),
    "REQ-019": ("SYS-001..018; PKG-*", "SYS-001..018", "GAME-001..011; TOOL-01; TOOL-02", "ENG-ENGINE-01; PKG-INPUT-01; PKG-TMP-01; PKG-LOC-01; PKG-ADDR-01; PKG-CM-01; PKG-TEST-01; technical-plan.md"),
    "REQ-020": ("SYS-007; SCR-ERROR-01; SCR-CONFIRM-01", "SYS-007; SYS-017", "GAME-007", "stageCheckpoint.v1; save schema; data/levels/*.json"),
    "REQ-021": ("SYS-016; PARAM budgets", "SYS-016", "TOOL-02", "technical-plan.md budgets; PERF tests"),
    "REQ-022": ("A11Y-01; A11Y-02; A11Y-10; A11Y-11; A11Y-16", "SYS-013; SYS-014", "GAME-008", "AST-UI-015; AST-UI-016; AST-UI-026; DM-001..009"),
    "REQ-023": ("A11Y-03; A11Y-04; A11Y-13; sound-off map", "SYS-010; SYS-011; SYS-013", "GAME-004; GAME-011", "SFX-*; ANM-FX-001..004; SFX-GP-003..029; captions"),
    "REQ-024": ("A11Y-05; A11Y-12", "SYS-011; SYS-013", "GAME-011", "ANM-* reduced-motion columns; ANM-FX-001..012; AST-VFX-*"),
    "REQ-025": ("A11Y-06..09; A11Y-14..18; CTRL-01..14", "SYS-001; SYS-008; SYS-013", "GAME-008", "SCR-SETTINGS-01; SCR-CONTROLS-01; AST-UI-001..030; AST-FONT-001; AST-FONT-002"),
    "REQ-026": ("A11Y-20; English launch", "SYS-013", "GAME-008", "AST-FONT-001; AST-FONT-002; AST-UI-028; string tables"),
    "REQ-027": ("TC-*; playtests", "SYS-016", "TOOL-01; TOOL-02", "test-notes.md; tools/economy_sim.py; tools/validate_stage.py; tools/replay_stage.py"),
    "REQ-028": ("release-legal.md; POL-*; LIC-*", "SYS-016", "ORG-PIPE-01", "AST-STORE-001..014; POL-001..012; LIC-001..011"),
    "REQ-029": ("ETH-001..056; EQ-01..21", "All systems", "All components", "ethics-audit.md; SFX-RWD-*; DM-*; SCR-FINALE-01"),
    "REQ-030": ("asset-engine.md; data/asset-register.csv", "SYS-016", "TOOL-02", "AST-*; ANM-FX-001..012; SFX-*-v*; MUS-001..008B; AST-STORE-001..007; AST-FONT-001..002"),
    "REQ-031": ("PARAM-001..040; VAL-SIM-01..09", "SYS-003; SYS-004", "GAME-001; GAME-005", "simulation.md; state-hash fixtures"),
    "REQ-032": ("POL-001..012", "SYS-016", "ORG-PIPE-01", "policy-register.md"),
    "REQ-033": ("CH-02; MECH-011..013; ANM-CH-011..016; SFX-CH-007..010", "SYS-012; SYS-004; SYS-008", "GAME-010; GAME-005", "OBJ-002; OBJ-029; DM-023; SCR-PLAY-01"),
    "REQ-034": ("music-stage/1; 10 sample levels", "SYS-005; SYS-016", "TOOL-01", "data/levels/*.json; validate_stage.py; replay_stage.py"),
}


def tests_for(req_id):
    return [t["id"] for t in TESTS if req_id in t["reqs"]]


# ---------------- requirements.md ----------------
def write_requirements():
    lines = []
    a = lines.append
    a("# Requirements Register — Music Workshop: The Symphony of a Silent World\n")
    a("Version 1.0.0 · 34 atomic requirements (`REQ-001`–`REQ-034`). All are **Specified** with linked tests; **runtime verification is `HOLD`** until a Unity build and playtests exist (`OQ-004`, `OQ-014`). Every requirement is linked in `registers/traceability.csv` and `test-notes.md`.\n")
    a("| REQ ID | Statement | Area | Priority | Source | Acceptance criterion | Verification method | Test IDs | Status |")
    a("|---|---|---|---|---|---|---|---|---|")
    for r in REQS:
        ts = tests_for(r["id"])
        a(f"| `{r['id']}` | {md(r['statement'])} | {r['area']} | {r['priority']} | {md(r['source'])} | {md(r['acceptance'])} | {md(r['verification'])} | {', '.join('`' + x + '`' for x in ts)} | Specified — tests linked; execution HOLD |")
    p0 = sum(1 for r in REQS if r["priority"] == "P0")
    p1 = sum(1 for r in REQS if r["priority"] == "P1")
    a("")
    a("## Summary\n")
    a(f"- Requirements: **{len(REQS)}** (P0 **{p0}**, P1 **{p1}**, P2 **0**, P3 **0**).")
    a(f"- Test cases: **{len(TESTS)}**; every requirement has at least one linked test.")
    a("- Status values: Specified (design complete, tests written); no requirement is claimed Tested without build/playtest evidence.")
    a("- Traceability: `registers/traceability.csv` links requirement → design/system → component → asset/data → test; `registers/id-registry.md` lists every ID.")
    with open(os.path.join(REG, "requirements.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


# ---------------- test-notes.md ----------------
def write_test_notes():
    lines = []
    a = lines.append
    a("# Test Notes — Music Workshop: The Symphony of a Silent World\n")
    a("Owner of actual test cases (`TC-*`), coverage map, prototype protocol, playtest rounds, device matrix, smoke list and honest Gate 4/Gate 6 outcomes. Gate definitions and thresholds live in `references/quality-gates-and-validation.md`; test format follows `modules/qa-and-playtesting.md`.\n")
    a("**Evidence status:** 127 test cases are specified; **none has been executed** because this is a design package with no Unity build. All runtime verification, Gate 4 playtest results and Gate 6 release checks are **HOLD**. Host-side design-data checks that did run are recorded in §7.\n")
    a("## 1. Test approach and coverage summary\n")
    a("- **Automation:** EditMode tests for the deterministic domain, catalog, ledger, save migrations and hint-vs-solution checks; PlayMode tests for scene/UI flows, input, focus, reduced motion and stage load; host Python tools for stage schema/validation/replay, economy simulation and package/asset-prompt coverage.")
    a("- **Manual:** feel, audio balance, animation polish, tutorial clarity, visual accessibility, colourblind simulation, Narrator pass, store assets, Deck hardware and moderated playtests.")
    a("- **Techniques:** requirement-based tests, boundary-value analysis (Breath, contact ticks, window ticks, 5.0 u pad limit, dust totals), state-transition tests (receiver, ensemble, save), negative/error-path tests (corrupt saves, invalid stage fixtures, blocked moves), decision tables for unlocks/ledger, 5 exploratory charters (first 30 seconds, bench confusion, hint honesty, sound-off readability, ending-card fairness), compatibility matrix and soak testing.")
    areas = {}
    for t in TESTS:
        areas.setdefault(t["area"].split(" / ")[0], []).append(t)
    a("")
    a("| Area | Test count | P0 count | Automated/mixed count |")
    a("|---|---|---|---|")
    for area, ts in areas.items():
        p0 = sum(1 for t in ts if t["priority"] == "P0")
        auto = sum(1 for t in ts if "automated" in t["ttype"])
        a(f"| {area} | {len(ts)} | {p0} | {auto} |")
    a(f"| **Total** | **{len(TESTS)}** | **{sum(1 for t in TESTS if t['priority']=='P0')}** | **{sum(1 for t in TESTS if 'automated' in t['ttype'])}** |")
    a("")
    a("## 2. Actual test cases\n")
    a("Schema/required fields follow `templates/test-case-template.md`. Platform shorthand: PC = Windows 10/11; Deck = Steam Deck; CI = headless host. Every `TC` ID in this table is registered in `registers/id-registry.md` and linked to its requirement(s).\n")
    a("| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |")
    a("|---|---|---|---|---|---|---|---|---|---|")
    for t in TESTS:
        a(f"| `{t['id']}` | {', '.join('`' + r + '`' for r in t['reqs'])} | {md(t['entities'])} | {md(t['area'])} | {md(t['pre'])} | {md(t['steps'])} | {md(t['expected'])} | {md(t['ttype'])} | {t['priority']} | {md(t['platform'])} |")
    a("")
    a("## 3. Requirement-to-test coverage map\n")
    a("| REQ ID | Area | Priority | Test count | Test IDs |")
    a("|---|---|---|---|---|")
    for r in REQS:
        ts = tests_for(r["id"])
        a(f"| `{r['id']}` | {r['area']} | {r['priority']} | {len(ts)} | {', '.join('`' + x + '`' for x in ts)} |")
    a("")
    a("Every requirement has at least one test; no test references an unknown requirement; no duplicate test IDs (validated by `tools/validate_package.py`).\n")
    a("## 4. Automation, tools and evidence storage\n")
    a("| Tool / suite | Purpose | Runs in | Evidence |")
    a("|---|---|---|---|")
    a("| `tools/validate_package.py` | Deliverable set, ID cross-references, asset-prompt counts, forbidden placeholders and typos | Local / CI | Console summary + exit code saved to `tools/validation_result.txt` |")
    a("| `tools/validate_stage.py` | `music-stage/1` schema, IDs, pads, seals, motes, unlock schedule, solution references | Local / CI | PASS/FAIL per stage (host design-data check only) |")
    a("| `tools/replay_stage.py` | Canonical solution graph replay for 10 sample stages | Local / CI | `COMPLETE` per stage (host design-data check; Unity runtime replay HOLD) |")
    a("| `tools/economy_sim.py` | 10,000 sessions × saver/completionist/casual; totals, no negative, no blocked | Local / CI | `tools/economy_sim_result.json` |")
    a("| Unity EditMode tests (`Game.Tests.EditMode`) | Domain tick, catalog, receivers, ensembles, snapshots, ledger, migrations, hints | CI (planned) | NUnit XML artifact per build |")
    a("| Unity PlayMode tests (`Game.Tests.PlayMode`) | Stage load, input, UI flows, focus/back, reduced motion, save/load, endings | CI/device (planned) | PlayMode result XML + screenshots |")
    a("| Manual session notes | Feel, audio, tutorial, accessibility, Deck, store | M1–M5 | Build/device/date/result record in the shared QA log (no personal data) |")
    a("")
    a("Evidence for every run records build version, commit, device, date, tester code and result. Simulator logs keep seed/config. Playtest notes store no personal data; minors require guardian consent and are never recorded without it.\n")
    a("## 5. Device and resolution matrix\n")
    a("| Class | Representative target | Tests |")
    a("|---|---|---|")
    a("| Minimum PC | Windows 10/11 64-bit, GTX 1050-class GPU, 4-core CPU, 8 GB RAM, 1920×1080 | TC-PERF-001, TC-PERF-003/004/005, TC-SIM-008, TC-UI-018 |")
    a("| Recommended PC | Windows 11, GTX 1660-class GPU, 16 GB RAM, 2560×1440 | TC-UI-018, smoke, save fault tests |")
    a("| Steam Deck | SteamOS 3, 1280×800 handheld, built-in controller | TC-PERF-002/003/004, TC-SIM-008, TC-UI-016/017/018, TC-A11Y-007 |")
    a("| Input modes | Keyboard+mouse, keyboard-only, XInput gamepad, remapped, hold-free | TC-UI-016, TC-UI-017, TC-A11Y-008, TC-A11Y-009, TC-A11Y-015 |")
    a("| Layout | 1920×1080, 2560×1440, 1280×720, 1280×800, 2560×1080, 3440×1440 at 100/125/150% text and 140% pseudo-localisation | TC-UI-018, TC-A11Y-007, TC-A11Y-012 |")
    a("| Accessibility | Sound-off, reduced motion, high contrast, colourblind palette, Narrator, 150% text | TC-A11Y-001..018 |")
    a("")
    a("No mobile/browser matrix is required (N/A — PC/Steam Deck only). At least one Deck and one minimum-spec PC are kept in QA from M2 onward.\n")
    a("## 6. Prototype scope, protocol and playtest rounds\n")
    a("### 6.1 Smallest prototype (Gate 4)\n")
    a("- **Build:** Unity 2.5D greybox, 2 rooms (~12–16 minutes) plus the Crafting Bench: **P1 `LVL-01-01` layout** (pre-built Practice Flute, two Sleepbells, Breath Bloom, Mote, Crown) and **P2 adapted `LVL-01-03` layout** (Field Bench overlay unlocks Piano, Lumen Quartz, Chime; craft Crystal Piano; Bloom Forgotten Stage + Gust Sleepbell inside an 8.0 s Ensemble; Crown). Includes title → bench overlay → pre-stage briefing → room load → play → seal → Movement Complete → save → quit/resume, free Rewind/Reset, Pause, Settings with Reduced Motion and sound-off.")
    a("- **Placeholders (`TEMP-ASSET`):** `TEMP-ASSET-001` greybox Melody capsule; `002` Coda capsule; `003` placeholder Flute; `004` placeholder Piano; `005` placeholder Sleepbell; `006` placeholder Forgotten Stage; `007` placeholder Echo Mote; `008` placeholder Chord Crown; `009` flat-colour backdrop set; `010` greybox UI panels; `011` nine greybox SFX (Play, activate, seal, Mote, complete, UI tick, dead echo, hint, Bloom refill); `012` one placeholder music loop. None of these may ship in beta/release.")
    a("- **What it tests:** the one thing that must be fun (a built instrument visibly/audibly reshaping the room), the largest design risk (crafting feels like invention, not icon matching) and the largest technical risk (modular composition + layered instrument audio + deterministic field simulation within latency and frame budgets).")
    a("")
    a("### 6.2 Round 1 — prototype protocol (5 target players)\n")
    a("| Element | Specification |")
    a("|---|---|")
    a("| Participants | 5 target players matching the Player Needs Profile (curious/creative, 9+ reading age; include at least 1 younger or low-skill player and 1 accessibility-aware player if available) |")
    a("| Consent | Written adult consent; guardian consent plus age-appropriate assent for minors; no recording of minors without guardian consent; notes anonymised (`OQ`/privacy rules) |")
    a("| Session length | 35–45 minutes moderated, think-aloud, one participant at a time |")
    a("| Tasks | (1) First 30 seconds: what do you think you do? (2) P1 unaided: wake both Sleepbells and reach the Crown; (3) Bench: craft a Crystal Piano with no recipe list; (4) P2: bloom the stage and wake the Sleepbell inside the ring; (5) Pause/hint/Reset; (6) Settings: toggle Reduced Motion and mute audio; (7) free recall: why did the instrument work? |")
    a("| Measures | Unprompted goal understanding P1; want-to-play-next-room yes/no; enjoyment 1–5; perceived fairness 1–5; explicit Body+Material explanation yes/no; median bench time to first assembled instrument (s); description of crafting as building/inventing vs shopping/matching; crashes or P0 blockers; observed input-to-feedback latency |")
    a("| Pass thresholds (ASM) | >=4/5 understand P1 goal unaided; >=4/5 want next room; median enjoyment >=4; median fairness >=4; >=4/5 explain Body+Material mattered; median bench time <=90 s; >=4/5 describe crafting as building/inventing; 0 crashes/P0; input-to-feedback <=100 ms |")
    a("| Outcomes | `PASS` / `REVISE` / `HOLD` / `CANCEL` per Gate 4; any failed threshold gets a design fix and a retest with at least 3 new or returning testers |")
    a("")
    a("### 6.3 Round 2 — vertical-slice / content round (5–8 players)\n")
    a("| Element | Specification |")
    a("|---|---|")
    a("| Participants | 5–8 target players including at least 2 accessibility or low-skill testers; guardian consent for minors |")
    a("| Build | M4 content-complete or late M3 vertical slice with final-quality first region, at least two other regions, bench/Satchel/Vault, Coda Perch preview, both Settings accessibility paths |")
    a("| Tasks | First 30 seconds; tutorial LVL-01-01..01-03; one new mechanic from Region 2; one dead echo and recovery; one Ensemble; one reward moment; one stage ending; one session ending; settings and sound-off/reduced-motion check |")
    a("| Measures | First-try stage success vs targets; stage duration vs `ASM` targets; session length; hints per stage; resets before win; enjoyment 1–5; fairness 1–5; want-to-play-more yes/no; Thank You Test yes/no; comprehension of Body+Material; accessibility task success |")
    a("| Thresholds (ASM) | >=4/5 understand tutorial; >=4/5 want more; medians >=4; body+material explanation >=4/5; stage times within ±25% of tier targets or re-tiered; no repeated confusion; 0 P0/P1 |")
    a("| Iteration | Any failed threshold -> design fix, `DEC` entry if rule changes, retest with >=3 new/returning testers before launch |")
    a("")
    a("### 6.4 Playtest record template (to be filled with real results; no fabricated results)\n")
    a("| Round | Date | Build | Participant code | Segment | Task success | Time to first action | Bench time (s) | Enjoyment 1–5 | Fairness 1–5 | Want more? | Thank You? | Notes |")
    a("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    a("| 1 (prototype) | HOLD | — | P01..P05 | to be recruited | HOLD | HOLD | HOLD | HOLD | HOLD | HOLD | HOLD | HOLD — awaiting real test results (`OQ-004`) |")
    a("| 2 (vertical slice) | HOLD | — | P01..P08 | to be recruited | HOLD | HOLD | HOLD | HOLD | HOLD | HOLD | HOLD | HOLD — planned M4 |")
    a("")
    a("### 6.5 Gate 4 and Gate 6 outcome\n")
    a("- **Gate 4 — Prototype result:** **`HOLD — awaiting prototype test results`** (`OQ-004`). No prototype build or playtest has been run; no PASS is claimed. The protocol, tasks, measures, thresholds and placeholder list are complete and ready to execute at M1.")
    a("- **Gate 6 — Release readiness:** **`HOLD — verification pending`** (`OQ-014`). No build, hardware run, accessibility audit, store/legal sign-off or release-candidate Ethics re-audit exists yet. The design-stage package is complete; readiness is not claimed.")
    a("")
    a("## 7. Host-side checks already executed (design-data evidence, not runtime tests)\n")
    a("| Check | Command | Result | Scope limitation |")
    a("|---|---|---|---|")
    a("| Stage schema/validator | `python tools/validate_stage.py` | **PASS 10/10** sample stages | Validates design data only; not Unity runtime or full tick simulation |")
    a("| Canonical replay (host) | `python tools/replay_stage.py` | **COMPLETE 10/10** (10/10 seals, crowns reachable) | Verifies solution graph by Verb/Affinity/pads; Unity runtime replay and timing HOLD |")
    a("| Economy simulator | `python tools/economy_sim.py` | **PASS**: 10,000 runs × 3 cohorts, 0 negative, 0 blocked; saver min 1,440/median 1,580; completionist 160; casual median 1,550 | Ledger model only; not player pacing or telemetry |")
    a("| Prompt coverage | `python tools/validate_package.py` | **PASS** (529 generated / 175 source-only / 0 missing) | Verifies IDs/counts/fields, not art/audio quality |")
    a("")
    a("These checks are **not** counted as passing runtime test cases; their test IDs in §2 remain `HOLD` for Unity/device execution.\n")
    a("## 8. Regression smoke list (run on every build)\n")
    a("| # | Smoke case | Purpose |")
    a("|---|---|---|")
    smoke = [
        ("TC-UI-001", "Launch to main menu; Continue loads latest save"),
        ("TC-UI-002", "Save Select new/delete with 300 ms confirm debounce"),
        ("TC-UI-003", "Back stack and Pause behavior"),
        ("TC-CORE-007", "Gust wakes a Sleepbell at the correct contact tick"),
        ("TC-CORE-008", "Wrong affinity produces dead echo only"),
        ("TC-CORE-011", "All 16 Resonance Matrix mappings"),
        ("TC-CORE-018", "Chord Seal + Crown completion"),
        ("TC-CORE-020", "Coda Lift / Rewind / Reset / checkpoint recovery"),
        ("TC-CORE-021", "Ensemble window start, refresh, expiry"),
        ("TC-SAVE-004", "Stage checkpoint resume after quit"),
        ("TC-A11Y-003", "Sound-off play of LVL-01-01 and LVL-01-03"),
        ("TC-ETH-002", "No purchase/ad/gambling/urgency surface exists"),
    ]
    for i, (tc, desc) in enumerate(smoke, 1):
        a(f"| {i} | `{tc}` | {desc} |")
    a("")
    a("## 9. Acceptance checklist\n")
    a("- [x] Every requirement has priority, measurable acceptance criterion, verification method and at least one linked test case.")
    a("- [x] Coverage meets the Standard preset: all core requirements linked; test cases exist for UI, gameplay, levels, economy, save, narrative, animation/audio, accessibility, ethics, performance, assets, release and playtests.")
    a("- [x] Every applicable test area has actual steps and expected results, not only headings; absent features (ads/IAP/notifications/analytics) are documented as N/A and covered by `TC-ETH-002`.")
    a("- [x] Economy simulator has explicit pass criteria and recorded 10,000-run-per-cohort result; playtests have rounds, participants, tasks, measures, consent, privacy and iteration rules.")
    a("- [x] Device matrix and evidence-storage rules are defined; 12-case smoke list exists.")
    a("- [x] Gate 4 and Gate 6 outcomes are honest `HOLD`; no test or playtest is claimed executed without evidence.")
    a("- [ ] Execution of runtime tests, hardware benchmarks, accessibility audits, playtests, store/legal checks and Gate 4/6 — **HOLD — pending build and recruitment**.\n")
    a("**Compliance note:** this file owns test cases, coverage, prototype protocol and Gate 4/6 evidence status. Requirements are in `registers/requirements.md`; thresholds in `references/quality-gates-and-validation.md`; stage schema in `levels.md` and `data/levels/`.")
    with open(os.path.join(DOCS, "test-notes.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


# ---------------- traceability.csv ----------------
def write_traceability():
    path = os.path.join(REG, "traceability.csv")
    header = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"]
    rows = []
    for r in REQS:
        design, system, comp, data = REQ_META.get(r["id"], ("", "", "", ""))
        ts = tests_for(r["id"])
        rows.append(["Requirement", r["id"], r["id"], design, system, comp, data, "; ".join(ts), "Specified - runtime verification HOLD",
                     f"registers/requirements.md::{r['id']}; test-notes.md::coverage map; {r['area']}"])
    for t in TESTS:
        all_design, all_sys, all_comp, all_data = [], [], [], []
        for rid in t["reqs"]:
            d, s, c, a = REQ_META.get(rid, ("", "", "", ""))
            all_design.append(d); all_sys.append(s); all_comp.append(c); all_data.append(a)
        rows.append([t["area"], t["id"], "; ".join(t["reqs"]), "; ".join(dict.fromkeys(all_design)), "; ".join(dict.fromkeys(all_sys)),
                     "; ".join(dict.fromkeys(all_comp)), "; ".join(dict.fromkeys(all_data)), t["id"], "Specified - runtime verification HOLD",
                     f"test-notes.md::{t['id']}; registers/requirements.md::" + "; ".join(t["reqs"])])
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return len(rows)


# ---------------- id-registry.md ----------------
PREFIX_OWNERS = {
    "REQ": "registers/requirements.md", "ASM": "registers/assumptions.md", "DEC": "registers/decision-log.md",
    "OQ": "registers/open-questions.md", "RSK": "registers/risk-register.md", "POL": "registers/policy-register.md",
    "ETH": "ethics-audit.md", "DM": "reward-map.md", "TC": "test-notes.md", "CTRL": "mechanics.md",
    "MECH": "mechanics.md", "OBJ": "mechanics.md", "BODY": "mechanics.md", "CORE": "mechanics.md", "MAT": "mechanics.md",
    "ACC": "mechanics.md", "TUNE": "mechanics.md", "TIER": "mechanics.md", "PARAM": "simulation.md", "VAL": "simulation.md",
    "AST": "asset-engine.md / data/asset-register.csv", "ANM": "animation-audio.md / asset-engine.md",
    "SFX": "animation-audio.md / asset-engine.md", "MUS": "animation-audio.md / asset-engine.md", "HAP": "animation-audio.md",
    "A11Y": "accessibility-localization.md", "SCR": "screens-and-ui.md", "LVL": "levels.md", "REG": "levels.md",
    "STB": "narrative.md", "CH": "narrative.md", "VOICE": "narrative.md", "EL": "narrative.md",
    "SYS": "technical-plan.md", "CUR": "economy.md", "SRC": "economy.md", "SNK": "economy.md", "UNL": "economy.md",
    "COS": "economy.md", "LIC": "release-legal.md", "DEL": "deliverable-manifest.md", "RESTORE": "narrative.md",
}
PREFIXES = sorted(set(list(PREFIX_OWNERS.keys()) + ["GAME", "ORG", "PKG", "TOOL", "ASSETS", "AUDIO", "ENG"]), key=len, reverse=True)
TOKEN_RE = re.compile(r"\b(" + "|".join(PREFIXES) + r")(?:-[A-Z0-9]+)+\b")


def collect_ids():
    files = []
    for base, _dirs, names in os.walk(DOCS):
        for n in sorted(names):
            if n.endswith((".md", ".csv", ".json")):
                files.append(os.path.join(base, n))
    for extra in ("README.md", "PROGRESS.md"):
        p = os.path.join(ROOT, extra)
        if os.path.exists(p):
            files.append(p)
    found = {}
    for path in files:
        rel = os.path.relpath(path, DOCS if path.startswith(DOCS) else ROOT).replace("\\", "/")
        if rel in ("registers/id-registry.md", "asset-engine.md", "animation-audio.md"):
            # still scan these for IDs not seen elsewhere, but after primary docs
            pass
        try:
            text = open(path, encoding="utf-8").read()
        except Exception:
            continue
        for m in TOKEN_RE.finditer(text):
            tok = m.group(0)
            if "NN" in tok or "XX" in tok or tok.endswith("-"):
                continue
            # exclude obvious non-ID tokens
            if tok.startswith("CH-") and not re.fullmatch(r"CH-\d{2}", tok):
                # allow CH-01..CH-10 only
                if not re.fullmatch(r"CH-\d{2}", tok):
                    continue
            if tok not in found:
                found[tok] = rel
    return found


def write_id_registry():
    found = collect_ids()
    # ensure registry doesn't include generated IDs only present in prompt files before specific docs;
    # helper IDs from prompts (AST-STORE-v1 etc.) are valid and kept.
    by_prefix = {}
    for tok, first in found.items():
        prefix = None
        for p in PREFIXES:
            if tok.startswith(p + "-"):
                prefix = p
                break
        if prefix is None:
            continue
        by_prefix.setdefault(prefix, []).append(tok)
    lines = []
    a = lines.append
    a("# ID Registry — Music Workshop: The Symphony of a Silent World\n")
    a(f"Version 1.0.0 · **{len(found)} registered entity IDs** extracted from the package by `tools/build_registers.py` (regex over all package documents, CSV and stage JSON; placeholder patterns containing NN are excluded). Owning file = the section that defines the entity; prompt rows live in `asset-engine.md` and `data/asset-register.csv`. **Status: Specified** unless noted; no runtime entity is Tested until a build exists.\n")
    a("| Prefix | Count | Owning file | IDs |")
    a("|---|---|---|---|")
    for prefix in sorted(by_prefix):
        owner = PREFIX_OWNERS.get(prefix, "reuse-register.csv / technical-plan.md")
        ids = sorted(by_prefix[prefix])
        # Keep table compact: list first 12 <=N then '+N more' if very long, with a full appendix below? Requirement says list every ID.
        # We list every ID in a compact comma-separated cell with backticks; large prefixes get their own sub-tables.
        a(f"| {prefix} | {len(ids)} | {owner} | see prefix section |")
    a("")
    a("## IDs by prefix\n")
    for prefix in sorted(by_prefix):
        owner = PREFIX_OWNERS.get(prefix, "reuse-register.csv / technical-plan.md")
        ids = sorted(by_prefix[prefix])
        a(f"### {prefix} ({len(ids)}) — owner: {owner}\n")
        # chunk IDs into rows of 8
        for i in range(0, len(ids), 8):
            a("| " + " | ".join("`" + x + "`" for x in ids[i:i + 8]) + " |")
            if i == 0:
                # separator needs to appear before first row; handled below by rebuilding
                pass
        a("")
    # The above loop misses table separators; rebuild cleanly below.
    lines2 = lines[:len(lines) - 0]
    # Simpler reconstruction of sections with header rows
    head_end = None
    for i, l in enumerate(lines):
        if l.startswith("## IDs by prefix"):
            head_end = i
            break
    out = lines[:head_end + 1] + [""]
    for prefix in sorted(by_prefix):
        owner = PREFIX_OWNERS.get(prefix, "reuse-register.csv / technical-plan.md")
        ids = sorted(by_prefix[prefix])
        out.append(f"### {prefix} ({len(ids)}) — owner: {owner}\n")
        cols = 6
        out.append("| " + " | ".join(["ID"] * cols) + " |")
        out.append("|" + "---|" * cols)
        for i in range(0, len(ids), cols):
            chunk = ids[i:i + cols] + [""] * (cols - len(ids[i:i + cols]))
            out.append("| " + " | ".join(("`" + x + "`") if x else "" for x in chunk) + " |")
        out.append("")
    out.append("## Notes\n")
    out.append("- Prefixes cover requirement, assumption, decision, question, risk, policy, ethics, reward, test, control, mechanic, object, part, parameter, validation, asset, animation, sound, music, haptic, accessibility, screen, stage, region, story, character, voice, letter, system, economy, licence, deliverable and support IDs.")
    out.append("- `AST-UI-*` master IDs in `screens-and-ui.md` and `art-assets.md` are realised as per-state output IDs in `asset-engine.md` (for example `AST-UI-001-default`, `-focused`, `-pressed`, `-disabled`); both forms are registered.")
    out.append("- No ID may be reused for a different entity. If an ID changes, update every occurrence and re-run `tools/validate_package.py`.")
    with open(os.path.join(REG, "id-registry.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    return len(found)


if __name__ == "__main__":
    write_requirements()
    write_test_notes()
    n_tr = write_traceability()
    n_ids = write_id_registry()
    print("wrote requirements.md, test-notes.md, traceability.csv rows:", n_tr, "registry ids:", n_ids)
