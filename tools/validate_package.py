#!/usr/bin/env python3
"""Validate the Music Workshop design package: deliverables, registers, stage data, prompt coverage and ID references."""
import csv
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, ".docs", "gameplan")
sys.path.insert(0, HERE)
import spec_tests  # noqa: E402
import validate_stage  # noqa: E402

errors = []
warnings = []
info = []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


REQUIRED = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "deliverable-manifest.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "levels.md", "narrative.md", "economy.md", "simulation.md",
    "screens-and-ui.md", "art-assets.md", "animation-audio.md", "technical-plan.md", "accessibility-localization.md",
    "test-notes.md", "release-legal.md", "asset-engine.md",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md", "registers/decision-log.md",
    "registers/open-questions.md", "registers/risk-register.md", "registers/policy-register.md", "registers/traceability.csv",
    "data/asset-register.csv", "data/levels/README.md",
]
NA_ABSENT = ["ai-procedural.md", "monetization.md", "retention.md", "analytics-privacy.md"]

# 1. Deliverable presence
for rel in REQUIRED:
    if not os.path.isfile(os.path.join(DOCS, rel)):
        err(f"missing required deliverable: {rel}")
for rel in NA_ABSENT:
    if os.path.exists(os.path.join(DOCS, rel)):
        err(f"N/A deliverable should not exist: {rel}")
info.append(f"deliverables checked: {len(REQUIRED)} present/expected, {len(NA_ABSENT)} N/A files absent")

# 2. Stage JSON validation
stage_files = sorted(glob.glob(os.path.join(DOCS, "data", "levels", "LVL-*.json")))
if len(stage_files) != 10:
    err(f"expected 10 sample stage JSON files, found {len(stage_files)}")
for path in stage_files:
    try:
        data, errs, _ = validate_stage.validate_file(path)
        if errs:
            for e in errs:
                err(f"stage {os.path.basename(path)}: {e}")
    except Exception as exc:  # noqa: BLE001
        err(f"stage {os.path.basename(path)} failed to parse: {exc}")
info.append(f"stage JSON checked: {len(stage_files)} files")

# 3. Requirements / tests / traceability
reqs = spec_tests.REQS
tests = spec_tests.TESTS
req_ids = [r["id"] for r in reqs]
test_ids = [t["id"] for t in tests]
if len(req_ids) != len(set(req_ids)):
    err("duplicate REQ ids")
if len(test_ids) != len(set(test_ids)):
    err("duplicate TC ids")
if len(reqs) != 34:
    warn(f"expected 34 requirements, found {len(reqs)}")
for r in reqs:
    linked = [t["id"] for t in tests if r["id"] in t["reqs"]]
    if not linked:
        err(f"requirement without test: {r['id']}")
for t in tests:
    for rid in t["reqs"]:
        if rid not in req_ids:
            err(f"{t['id']} references unknown requirement {rid}")

trace_path = os.path.join(DOCS, "registers", "traceability.csv")
if os.path.isfile(trace_path):
    rows = list(csv.reader(open(trace_path, encoding="utf-8")))
    header = rows[0] if rows else []
    expected_header = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"]
    if header != expected_header:
        err("traceability.csv header does not match template")
    tr_reqs = {r[2].split(";")[0].strip() for r in rows[1:] if r and r[0] == "Requirement"}
    for rid in req_ids:
        if rid not in tr_reqs:
            err(f"traceability missing requirement anchor {rid}")
    tr_tests = {r[7] for r in rows[1:] if len(r) > 7}
    for tid in test_ids:
        if tid not in tr_tests:
            err(f"traceability missing test row {tid}")
    info.append(f"traceability rows: {len(rows) - 1}")
req_md = read(os.path.join(DOCS, "registers", "requirements.md"))
for rid in req_ids:
    if f"`{rid}`" not in req_md:
        err(f"requirements.md missing {rid}")
info.append(f"requirements: {len(reqs)}; tests: {len(tests)}")

# 4. Asset-engine coverage and counts
ae_path = os.path.join(DOCS, "asset-engine.md")
ae = read(ae_path)
sections = re.split(r"^## ", ae, flags=re.M)
sec_rows = {}
for sec in sections:
    title = sec.splitlines()[0] if sec.splitlines() else ""
    m = re.match(r"(\d+)\.", title)
    if not m:
        continue
    num = int(m.group(1))
    rows = [ln for ln in sec.splitlines() if ln.startswith("| `")]
    # remove header-style rows that are not data: all data rows start with | `ID`
    sec_rows[num] = rows
expected_counts = {1: 258, 2: 12, 3: 222, 4: 30, 5: 7, 6: 175}
for num, exp in expected_counts.items():
    got = len(sec_rows.get(num, []))
    if got != exp:
        err(f"asset-engine section {num}: expected {exp} rows, found {got}")
total_generated = sum(len(sec_rows.get(n, [])) for n in (1, 2, 3, 4, 5))
if total_generated != 529:
    err(f"asset-engine generated rows total {total_generated}, expected 529")
for needle in ["| Total generated outputs | 529 |", "| Visual assets (non-store AST) | 258 |", "| Store and launch generated assets | 7 |",
               "| Animation sheets / generated VFX flipbooks | 12 |", "| Audio SFX variant files | 222 |", "| Music tracks and stems | 30 |",
               "| Source-only / non-generated assets | 175 |", "| Missing assets (must be 0) | 0 |", "| Prompt check failures (must be 0) | 0 |",
               "**Coverage result: PASS - zero missing prompts.**"]:
    if needle not in ae:
        err(f"asset-engine summary missing: {needle}")
if re.search(r"^\| `TEMP-ASSET-", ae, flags=re.M):
    err("asset-engine contains a TEMP-ASSET prompt row")
# unique IDs per section
all_prompt_ids = []
for n in (1, 2, 3, 4, 5):
    for ln in sec_rows.get(n, []):
        m = re.match(r"\| `([^`]+)`", ln)
        if m:
            all_prompt_ids.append(m.group(1))
if len(all_prompt_ids) != len(set(all_prompt_ids)):
    dups = sorted({x for x in all_prompt_ids if all_prompt_ids.count(x) > 1})
    err(f"duplicate prompt IDs: {dups[:10]}")
info.append(f"asset-engine generated prompt rows: {total_generated}; source-only rows: {len(sec_rows.get(6, []))}")

# 5. Cross-document references
md_files = []
for base, _dirs, names in os.walk(DOCS):
    for n in sorted(names):
        if n.endswith(".md") or n.endswith(".csv"):
            md_files.append(os.path.join(base, n))
for extra in ("README.md",):
    p = os.path.join(ROOT, extra)
    if os.path.isfile(p):
        md_files.append(p)
blob = "\n".join(read(p) for p in md_files if not p.endswith("id-registry.md"))
anim_blob = read(os.path.join(DOCS, "animation-audio.md")) + "\n" + ae + "\n" + read(os.path.join(DOCS, "data", "asset-register.csv"))
asset_blob = ae + "\n" + read(os.path.join(DOCS, "data", "asset-register.csv")) + "\n" + anim_blob

# 5a. TC and REQ tokens mentioned anywhere must exist
for m in re.finditer(r"\bTC-(?:UI|CORE|SIM|CONT|ECO|SAVE|NAR|ANM|AUD|A11Y|PERF|ASSET|REL|ETH|PT)-\d{3}\b", blob):
    if m.group(0) not in test_ids:
        err(f"unknown test ID referenced: {m.group(0)}")
for m in re.finditer(r"\bREQ-\d{3}\b", blob):
    if m.group(0) not in req_ids:
        err(f"unknown requirement ID referenced: {m.group(0)}")

# 5b. Concrete asset/animation/audio IDs referenced in docs must exist
asset_re = re.compile(r"\b(?:AST|ANM|SFX|MUS|HAP)-[A-Z0-9]+(?:-[A-Z0-9]+)+\b")
missing_refs = {}
for m in asset_re.finditer(blob):
    tok = m.group(0)
    if "NN" in tok or tok.endswith("-"):
        continue
    # normalize ID families that are wildcard prefixes in prose (e.g., SFX-GP, ANM-UI)
    if tok in ("SFX-GP", "SFX-INS", "SFX-CH", "SFX-UI", "SFX-AMB", "SFX-RWD", "ANM-UI", "ANM-SCR", "ANM-CH", "ANM-GP", "ANM-FX", "ANM-AMB",
               "AST-UI", "AST-CH", "AST-INS", "AST-OBJ", "AST-ENV", "AST-VFX", "AST-END", "AST-STORE", "AST-FONT", "HAP", "MUS"):
        continue
    if tok not in asset_blob:
        # some prose uses master IDs for UI that appear as suffixed rows; substring check already handles it
        missing_refs[tok] = missing_refs.get(tok, 0) + 1
if missing_refs:
    for tok, cnt in sorted(missing_refs.items()):
        err(f"asset/audio/animation ID referenced but not defined ({cnt}x): {tok}")

# 5c. Typo / forbidden-placeholder scan in package docs (excluding generated id-registry and prompt tables for word scan? scan all)
for p in md_files:
    rel = os.path.relpath(p, DOCS).replace("\\", "/")
    if rel.startswith("registers/id-registry"):
        continue
    text = read(p)
    if re.search(r"\bREQ_\d", text):
        err(f"{rel}: REQ_ typo present")
    for bad in ("TBD", "TODO"):
        if re.search(r"\b" + bad + r"\b", text):
            err(f"{rel}: forbidden placeholder {bad}")
    if re.search(r"\betc\.", text, flags=re.I):
        err(f"{rel}: uses 'etc.'")
    if re.search(r"\band so on\b", text, flags=re.I):
        err(f"{rel}: uses 'and so on'")
    for stale in ("SFX-AMB-WKS", "AST-ENV-WKS-01", "CORE-PARTS", "FX_PROMPTS", "Piano/Brass?", "lingers/lingers"):
        if stale in text:
            err(f"{rel}: stale token {stale}")

# 5d. Register coverage for core ID families
def ids_in(path, pattern):
    return set(re.findall(pattern, read(path)))

checks = [
    (os.path.join(DOCS, "registers", "assumptions.md"), r"`(ASM-\d{3})`", 30, "ASM"),
    (os.path.join(DOCS, "registers", "decision-log.md"), r"`(DEC-\d{3})`", 24, "DEC"),
    (os.path.join(DOCS, "registers", "open-questions.md"), r"`(OQ-\d{3})`", 14, "OQ"),
    (os.path.join(DOCS, "registers", "risk-register.md"), r"`(RSK-\d{3})`", 20, "RSK"),
    (os.path.join(DOCS, "registers", "policy-register.md"), r"`(POL-\d{3})`", 12, "POL"),
    (os.path.join(DOCS, "ethics-audit.md"), r"`(ETH-\d{3})`", 56, "ETH"),
    (os.path.join(DOCS, "reward-map.md"), r"`(DM-\d{3})`", 30, "DM"),
]
for path, pattern, exp, name in checks:
    ids = ids_in(path, pattern)
    if len(ids) != exp:
        warn(f"{name}: expected {exp} unique IDs, found {len(ids)}")
    info.append(f"{name} IDs defined: {len(ids)}")

# 6. Deliverable manifest presence of statuses
manifest_path = os.path.join(DOCS, "deliverable-manifest.md")
if os.path.isfile(manifest_path):
    man = read(manifest_path)
    if "N/A" not in man:
        err("deliverable-manifest.md has no N/A rationale")
    if "529" not in man:
        warn("deliverable-manifest.md does not mention the 529 prompt count")
    info.append("deliverable manifest present")

# 7. Print summary
print("Music Workshop package validation")
print("=" * 36)
for line in info:
    print("INFO:", line)
for w in warnings:
    print("WARN:", w)
if errors:
    print(f"\nFAIL - {len(errors)} error(s):")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print("\nPASS - 0 errors,", len(warnings), "warning(s).")
print("Scope: design package, registers, stage design data and prompt coverage. Unity runtime tests, playtests and release sign-off remain HOLD.")
