#!/usr/bin/env python3
"""Validate music-stage/1 sample stage files: schema, IDs, pads, seals, motes, unlock schedule, solution references.

Usage: python tools/validate_stage.py [FILE ...]
With no arguments validates every .docs/gameplan/data/levels/LVL-*.json file.
This is a design-data validator, not the Unity runtime validator.
"""
import glob
import json
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEVELS = os.path.join(ROOT, ".docs", "gameplan", "data", "levels")

BODY_CORES = {
    "BODY-FLUTE": {"CORE-REED", "CORE-BELLOWS", "CORE-OCARINA"},
    "BODY-VIOLIN": {"CORE-BOW", "CORE-SPINET", "CORE-AEOLIAN"},
    "BODY-DRUM": {"CORE-MEMBRANE", "CORE-HAMMER", "CORE-KETTLE"},
    "BODY-PIANO": {"CORE-CHIME", "CORE-ARPEGGIO", "CORE-DULCIMER"},
}
BODY_VERB = {"BODY-FLUTE": "Gust", "BODY-VIOLIN": "Resonance", "BODY-DRUM": "Pulse", "BODY-PIANO": "Bloom"}
MAT_AFF = {"MAT-WOOD": "Verdant", "MAT-QUARTZ": "Memory", "MAT-BRASS": "Clockwork", "MAT-VELVET": "Heart"}
ACCENTS = {"NONE", "ACC-AMPLIFIER", "ACC-SUSTAINER", "ACC-TUNER", "ACC-FOCUSER"}
ALLOWED_OBJECTS = {f"OBJ-{n:03d}" for n in range(3, 30)}
TUNE_TIER_BY_STAGE_OK = True

# Story order for unlock-schedule checks (unlock must be available at or before this stage index).
STAGE_ORDER = ["LVL-01-01", "LVL-01-02", "LVL-01-03", "LVL-01-04", "LVL-02-01", "LVL-02-02", "LVL-02-03", "LVL-02-04",
               "LVL-03-01", "LVL-03-02", "LVL-03-03", "LVL-04-01", "LVL-04-02"]
UNLOCK_IDX = {
    "BODY-FLUTE": 0, "CORE-REED": 0, "MAT-WOOD": 0,
    "CORE-BELLOWS": 1, "CORE-OCARINA": 1, "ACC-AMPLIFIER": 1,
    "BODY-PIANO": 2, "CORE-CHIME": 2, "MAT-QUARTZ": 2,
    "CORE-ARPEGGIO": 2, "ACC-SUSTAINER": 2,
    "CORE-DULCIMER": 3, "ACC-TUNER": 3,
    "BODY-DRUM": 4, "CORE-MEMBRANE": 4, "MAT-BRASS": 4,
    "CORE-HAMMER": 4, "CORE-KETTLE": 4,
    "BODY-VIOLIN": 5, "CORE-BOW": 5,
    "CORE-SPINET": 5, "CORE-AEOLIAN": 5, "MAT-VELVET": 5,
    "ACC-FOCUSER": 6,
}


def validate_stage(data):
    errors = []
    warn = []

    def err(msg):
        errors.append(msg)

    if data.get("schemaVersion") != "music-stage/1":
        err("schemaVersion must be 'music-stage/1'")
    sid = data.get("id", "")
    if not re.fullmatch(r"LVL-(0[1-4]-(0[1-4]|03[AB])|X-0[1-6])", sid):
        err(f"invalid id {sid!r}")
    for key in ("regionId", "titleKey", "tier", "type", "panels", "objects", "playPads", "seals", "crown", "echoMotes", "solutionSteps", "hints", "storyBeatIds", "musicId", "rewards", "accessibility"):
        if key not in data:
            err(f"missing required key {key}")
    if errors:
        return errors, warn
    if data["tier"] not in {"Tutorial", "Easy", "Medium", "Hard", "Expert", "Relax", "Bonus"}:
        err("invalid tier")
    if data["type"] not in {"Story", "Finale", "Study"}:
        err("invalid type")
    if not (1 <= int(data["panels"]) <= 6):
        err("panels must be 1..6")

    objs = {}
    for ob in data["objects"]:
        iid = ob.get("instanceId")
        if not iid:
            err("object missing instanceId")
            continue
        if iid in objs:
            err(f"duplicate instanceId {iid}")
        objs[iid] = ob
        if ob.get("objectId") not in ALLOWED_OBJECTS:
            err(f"{iid}: invalid objectId {ob.get('objectId')}")
        pos = ob.get("pos", [])
        if len(pos) != 2 or not all(isinstance(v, (int, float)) for v in pos):
            err(f"{iid}: invalid pos")
        if ("verb" in ob) != ("affinity" in ob):
            err(f"{iid}: verb and affinity must appear together")
        if ob.get("verb") and ob["verb"] not in {"Gust", "Resonance", "Pulse", "Bloom"}:
            err(f"{iid}: invalid verb")
        if ob.get("affinity") and ob["affinity"] not in {"Verdant", "Clockwork", "Memory", "Heart"}:
            err(f"{iid}: invalid affinity")
    if "CROWN" not in objs:
        err("no CROWN object")

    pads = {}
    for pd in data["playPads"]:
        pid = pd.get("padId")
        if not pid:
            err("pad missing padId")
            continue
        if pid in pads:
            err(f"duplicate padId {pid}")
        pads[pid] = pd
        pos = pd.get("pos", [])
        if len(pos) != 2:
            err(f"{pid}: invalid pos")
        for c in pd.get("covers", []):
            if c not in objs:
                err(f"{pid}: covers unknown receiver {c}")

    if not data["seals"]:
        err("at least one seal required")
    seal_ids = set()
    for s in data["seals"]:
        sealid = s.get("sealId")
        if sealid in seal_ids:
            err(f"duplicate sealId {sealid}")
        seal_ids.add(sealid)
        if s.get("instanceId") not in objs:
            err(f"seal {sealid}: missing seal object")
        links = s.get("links", [])
        if not links:
            err(f"seal {sealid}: no links")
        for l in links:
            if l not in objs:
                err(f"seal {sealid}: link {l} not found")
        if s.get("linkMode") == "ensemble":
            members = s.get("memberIds", [])
            if not (2 <= len(members) <= 4):
                err(f"seal {sealid}: ensemble needs 2-4 members")
            for m in members:
                if m not in links:
                    err(f"seal {sealid}: member {m} not in links")
                if m not in objs:
                    err(f"seal {sealid}: member {m} missing")
            wt = s.get("windowTicks")
            if not isinstance(wt, int) or not (120 <= wt <= 240):
                err(f"seal {sealid}: windowTicks must be 120..240")
        elif s.get("linkMode") != "direct":
            err(f"seal {sealid}: invalid linkMode")

    crown = data["crown"]
    if crown.get("instanceId") != "CROWN" or "CROWN" not in objs:
        err("crown must reference CROWN instance")
    if crown.get("interactTicks", 5) != 5:
        err("crown interactTicks must be 5")
    if len(data["echoMotes"]) != 3:
        err(f"echoMotes must be exactly 3, found {len(data['echoMotes'])}")

    unlocked_at = UNLOCK_IDX.get(sid, 99)
    steps = data["solutionSteps"]
    if not steps:
        err("no solutionSteps")
    activated = set()
    for i, step in enumerate(steps, 1):
        if step.get("step") != i:
            err(f"solution step numbering mismatch at {i}")
        ins = step.get("instrument", {})
        body, core, mat = ins.get("body"), ins.get("core"), ins.get("material")
        if body not in BODY_CORES:
            err(f"step {i}: invalid body {body}")
            continue
        if core not in BODY_CORES[body]:
            err(f"step {i}: core {core} does not belong to {body}")
        if mat not in MAT_AFF:
            err(f"step {i}: invalid material {mat}")
        if ins.get("accent") and ins["accent"] not in ACCENTS:
            err(f"step {i}: invalid accent {ins.get('accent')}")
        if ins.get("tuneTier", 0) not in (0, 1, 2, 3):
            err(f"step {i}: invalid tuneTier")
        for part, val in ((body, body), (core, core), (mat, mat)):
            need = UNLOCK_IDX.get(val, 99)
            if need > unlocked_at:
                err(f"step {i}: part {val} is not unlocked by {sid}")
        pid = step.get("padId")
        if pid not in pads:
            err(f"step {i}: unknown pad {pid}")
            continue
        pad = pads[pid]["pos"]
        targets = [step.get("targetInstanceId")] + list(step.get("alsoTargets", []))
        for t in targets:
            if t not in objs:
                err(f"step {i}: unknown target {t}")
                continue
            ob = objs[t]
            if "verb" not in ob:
                err(f"step {i}: target {t} is not a receiver (no verb/affinity)")
                continue
            if ob["verb"] != BODY_VERB[body] or ob["affinity"] != MAT_AFF[mat]:
                err(f"step {i}: {body}+{mat} gives {BODY_VERB[body]}+{MAT_AFF[mat]} but {t} needs {ob['verb']}+{ob['affinity']}")
            dist = math.dist(pad, ob["pos"])
            if dist > 5.0001:
                err(f"step {i}: pad {pid} is {dist:.2f} u from {t}; must be <= 5.0 u")
            activated.add(t)
        if step.get("holdTicks", 0) < 1:
            err(f"step {i}: holdTicks must be >= 1")

    # Seal satisfaction must be reachable by the canonical steps.
    for s in data["seals"]:
        missing = [l for l in s.get("links", []) if l not in activated]
        if missing:
            err(f"seal {s.get('sealId')}: links {missing} are never activated by solutionSteps")
    # Hints must be present.
    for h in ("nudge", "point", "plan"):
        if not data.get("hints", {}).get(h):
            err(f"missing hint tier {h}")
    # Rewards and beats references.
    for b in data.get("storyBeatIds", []):
        if not re.fullmatch(r"STB-\d{3}", b):
            err(f"invalid story beat id {b}")
    if not re.fullmatch(r"MUS-\d{3}[AB]?", data.get("musicId", "")):
        err("invalid musicId")
    if data["ambientState"] not in {"Still", "Breathing"}:
        err("ambientState must be Still or Breathing")
    return errors, warn


def validate_file(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data, *validate_stage(data)


def main(argv):
    files = argv[1:] or sorted(glob.glob(os.path.join(LEVELS, "LVL-*.json")))
    if not files:
        print("No stage files found.")
        return 2
    failed = 0
    seen = set()
    for path in files:
        try:
            data, errors, warn = validate_file(path)
        except Exception as exc:  # noqa: BLE001
            print(f"FAIL {os.path.basename(path)}: {exc}")
            failed += 1
            continue
        sid = data.get("id", os.path.basename(path))
        if sid in seen:
            errors.append(f"duplicate stage id {sid}")
        seen.add(sid)
        if errors:
            failed += 1
            print(f"FAIL {data.get('id', os.path.basename(path))}: {len(errors)} error(s)")
            for e in errors:
                print("  -", e)
        else:
            print(f"PASS {data['id']} ({data['tier']} / {data['type']}): {len(data['objects'])} objects, {len(data['seals'])} seals, {len(data['solutionSteps'])} steps")
    print(f"\n{len(files) - failed}/{len(files)} stages valid.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
