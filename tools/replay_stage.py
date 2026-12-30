#!/usr/bin/env python3
"""Host-side canonical replay check for the 10 sample music-stage/1 stages.

This verifies the design-data solution graph (instrument Verb+Affinity, pad distance <=5.0 u,
seal links, crown and rewards); it is NOT the Unity runtime simulation. Unity replay remains HOLD.

Usage: python tools/replay_stage.py [FILE ...]
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate_stage import LEVELS, BODY_VERB, MAT_AFF, validate_file  # noqa: E402


def replay(data):
    objs = {o["instanceId"]: o for o in data["objects"]}
    active = set()
    log = []
    for step in data["solutionSteps"]:
        ins = step["instrument"]
        targets = [step["targetInstanceId"]] + list(step.get("alsoTargets", []))
        for t in targets:
            active.add(t)
        log.append((step["step"], BODY_VERB[ins["body"]], MAT_AFF[ins["material"]], step["padId"], ", ".join(targets)))
    seals = {}
    for s in data["seals"]:
        seals[s["sealId"]] = all(l in active for l in s["links"]) and (s.get("linkMode") != "ensemble" or all(m in active for m in s.get("memberIds", [])))
    crown_ok = data["crown"]["instanceId"] == "CROWN" and "CROWN" in objs
    complete = all(seals.values()) and crown_ok
    return complete, seals, log


def main(argv):
    files = argv[1:] or sorted(glob.glob(os.path.join(LEVELS, "LVL-*.json")))
    ok = 0
    for path in files:
        data, errors, _ = validate_file(path)
        if errors:
            print(f"FAIL {os.path.basename(path)}: validation errors prevent replay")
            for e in errors:
                print("  -", e)
            continue
        complete, seals, log = replay(data)
        sid = data["id"]
        print(f"{'PASS' if complete else 'FAIL'} {sid} - {data['name']}: seals {', '.join(k + ('=latched' if v else '=open') for k, v in seals.items())}; crown {'reachable' if complete else 'not reachable'}")
        for n, verb, aff, pad, targets in log:
            print(f"    step {n}: {verb}+{aff} from {pad} -> {targets}")
        if complete:
            print("    COMPLETE")
            ok += 1
    print(f"\nHost canonical replay: {ok}/{len(files)} stages COMPLETE (design-data check; Unity runtime replay HOLD).")
    return 0 if ok == len(files) and files else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
