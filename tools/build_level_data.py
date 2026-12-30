#!/usr/bin/env python3
"""Create the 10 fully specified music-stage/1 sample files under .docs/gameplan/data/levels/."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, ".docs", "gameplan", "data", "levels")
os.makedirs(OUT, exist_ok=True)

VERB = {"BODY-FLUTE": "Gust", "BODY-VIOLIN": "Resonance", "BODY-DRUM": "Pulse", "BODY-PIANO": "Bloom"}
AFF = {"MAT-WOOD": "Verdant", "MAT-QUARTZ": "Memory", "MAT-BRASS": "Clockwork", "MAT-VELVET": "Heart"}
DEFAULT_CORE = {"BODY-FLUTE": "CORE-REED", "BODY-VIOLIN": "CORE-BOW", "BODY-DRUM": "CORE-MEMBRANE", "BODY-PIANO": "CORE-CHIME"}
HOLD = {"Gust": 14, "Resonance": 12, "Pulse": 1, "Bloom": 10}


def o(inst, obj_id, x, y, verb=None, aff=None, **extra):
    d = {"instanceId": inst, "objectId": f"OBJ-{obj_id:03d}", "pos": [x, y]}
    if verb is not None:
        d["verb"] = verb
        d["affinity"] = aff
    d.update(extra)
    return d


def p(pid, x, y, covers):
    return {"padId": pid, "pos": [x, y], "covers": covers}


def st(n, body, core, material, pad_id, target, also=None, action=None, hold=None):
    verb = VERB[body]
    d = {"step": n, "instrument": {"body": body, "core": core, "material": material}, "padId": pad_id,
         "targetInstanceId": target, "action": action or verb.lower(), "holdTicks": hold if hold is not None else HOLD[verb]}
    if also:
        d["alsoTargets"] = also
    return d


def base(lid, region, name, tier, ltype, minutes, first_try, music, beats, motes, crown_pos, unlock, first_dust=80,
         region_bonus=0, voice=None, ambient="Still", panels=1, teaching="", loadout=None):
    return {
        "schemaVersion": "music-stage/1",
        "id": lid,
        "regionId": region,
        "titleKey": f"level/{lid}.title",
        "name": name,
        "tier": tier,
        "type": ltype,
        "contentRevision": "1.0.0",
        "target": {"firstTryPct": first_try, "expectedMinutes": minutes, "teachingKey": f"teach/{teaching or lid}"},
        "panels": panels,
        "objects": [],
        "playPads": [],
        "seals": [],
        "crown": {"instanceId": "CROWN", "objectId": "OBJ-006", "pos": crown_pos, "interactTicks": 5, "labelKey": f"level/{lid}.crown"},
        "echoMotes": motes,
        "solutionSteps": [],
        "hints": {},
        "storyBeatIds": beats,
        "musicId": music,
        "ambientState": ambient,
        "rewards": {"firstClearDust": first_dust, "regionBonusDust": region_bonus, "voiceId": voice, "unlocksOnClear": unlock},
        "accessibility": {"soundOffSolution": True, "reducedMotionSolution": True, "largeTextSafe": True},
        "loadoutSuggestion": loadout or [],
    }


levels = []

# ---------------- LVL-01-01 ----------------
d = base("LVL-01-01", "REG-01", "The Unlocked Door", "Tutorial", "Story", 7, 90, "MUS-003", ["STB-004", "STB-005", "STB-006"],
         [[0.5, 0.6], [7.0, 1.0], [9.5, 1.0]], [14.0, 0.0], [], teaching="gust_verdant_sleepbell", loadout=["Whistlewood Reed Flute"])
d["objects"] = [
    o("SB-A", 7, 7.0, 0.0, "Gust", "Verdant", links=["GATE-1"]),
    o("SB-B", 7, 9.5, 0.0, "Gust", "Verdant", links=["GATE-1"]),
    o("PLAQUE-1", 3, 4.5, 1.8), o("GATE-1", 27, 11.5, 0.0), o("BLOOM-1", 24, 5.5, 0.0),
    o("SEAL-S1", 5, 11.5, 2.4), o("CROWN", 6, 14.0, 0.0),
]
d["playPads"] = [p("P-A", 2.4, 0.0, ["SB-A"]), p("P-B", 5.0, 0.0, ["SB-B"])]
d["seals"] = [{"sealId": "S1", "instanceId": "SEAL-S1", "linkMode": "direct", "links": ["SB-A", "SB-B"]}]
d["solutionSteps"] = [
    st(1, "BODY-FLUTE", "CORE-REED", "MAT-WOOD", "P-A", "SB-A"),
    st(2, "BODY-FLUTE", "CORE-REED", "MAT-WOOD", "P-B", "SB-B"),
]
d["hints"] = {
    "nudge": "Wake both sleepy flowers with your flute.",
    "point": "Stand on the lit pad in front of each closed Sleepbell and hold Play.",
    "plan": "1. Play the Whistlewood Reed Flute at Sleepbell A from P-A. 2. Play it at Sleepbell B from P-B. 3. Walk through the opened gate to the Crown.",
}
levels.append(d)

# ---------------- LVL-01-02 ----------------
d = base("LVL-01-02", "REG-01", "Kite Weather", "Easy", "Story", 9, 85, "MUS-003", ["STB-007", "STB-008", "STB-009"],
         [[3.0, 0.6], [18.0, 0.6], [26.0, 1.0]], [28.0, 0.0], ["CORE-BELLOWS", "CORE-OCARINA", "ACC-AMPLIFIER"],
         teaching="cone_width_bellows", panels=2, loadout=["Whistlewood Bellows Flute"])
d["objects"] = [
    o("GK-A", 8, 9.5, 4.5, "Gust", "Verdant"), o("GK-B", 8, 13.0, 4.5, "Gust", "Verdant"),
    o("SB-C", 7, 20.0, 0.0, "Gust", "Verdant", links=["GATE-2"]), o("SB-D", 7, 26.0, 0.0, "Gust", "Verdant"),
    o("GATE-2", 27, 24.5, 0.0), o("BRIDGE-1", 27, 14.0, 0.0), o("PLAQUE-1", 3, 11.25, 1.8),
    o("SEAL-S1", 5, 14.0, 2.8), o("SEAL-S2", 5, 24.5, 2.8), o("CROWN", 6, 28.0, 0.0),
]
d["playPads"] = [p("P-K", 11.25, 0.0, ["GK-A", "GK-B"]), p("P-C", 16.5, 0.0, ["SB-C"]), p("P-D", 22.0, 0.0, ["SB-D"])]
d["seals"] = [
    {"sealId": "S1", "instanceId": "SEAL-S1", "linkMode": "direct", "links": ["GK-A", "GK-B"]},
    {"sealId": "S2", "instanceId": "SEAL-S2", "linkMode": "direct", "links": ["SB-C"]},
]
d["solutionSteps"] = [
    st(1, "BODY-FLUTE", "CORE-BELLOWS", "MAT-WOOD", "P-K", "GK-A", also=["GK-B"]),
    st(2, "BODY-FLUTE", "CORE-REED", "MAT-WOOD", "P-C", "SB-C"),
]
d["hints"] = {
    "nudge": "Your Reed cone is too narrow for both kites. Try a wider Core.",
    "point": "Equip the Bellows Core at the bench, then stand at P-K under both kites and aim upward.",
    "plan": "1. Equip the Bellows Core on the Whistlewood Flute. 2. From P-K, hold Play so the wide cone covers both kites. 3. Cross the bridge, then wake Sleepbell C from P-C. 4. Reach the Crown.",
}
levels.append(d)

# ---------------- LVL-01-03 ----------------
d = base("LVL-01-03", "REG-01", "The Sleepy Orchard", "Easy", "Story", 11, 85, "MUS-003", ["STB-010", "STB-011", "STB-012"],
         [[6.0, 0.6], [8.0, 1.0], [25.0, 5.6]], [29.0, 0.0], ["CORE-ARPEGGIO", "ACC-SUSTAINER"],
         teaching="bloom_memory_first_ensemble", panels=2, loadout=["Whistlewood Reed Flute", "Lumen Quartz Chime Piano"])
d["objects"] = [
    o("SB-A", 7, 8.0, 0.0, "Gust", "Verdant"), o("FP-S", 22, 13.0, 2.0, "Bloom", "Memory", links=["G1"]),
    o("FP-G", 22, 24.0, 2.0, "Bloom", "Memory", links=["GATE-3"]), o("FP-OPT", 22, 23.0, 2.0, "Bloom", "Memory"),
    o("GATE-3", 27, 26.0, 0.0), o("PLAQUE-1", 3, 5.5, 1.8), o("SEAL-S1", 5, 15.0, 3.2), o("SEAL-S2", 5, 26.0, 3.2),
    o("CROWN", 6, 29.0, 0.0),
]
d["objects"].append({"instanceId": "FIELD-BENCH", "objectId": "OBJ-003", "pos": [3.0, 0.0], "role": "field-bench", "unlocks": ["BODY-PIANO", "MAT-QUARTZ", "CORE-CHIME"]})
d["playPads"] = [
    p("P-G", 4.0, 0.0, ["SB-A"]), p("P-B1", 11.0, 0.0, ["FP-S"]), p("P-B2", 24.0, 0.0, ["FP-G"]), p("P-OPT", 21.0, 0.0, ["FP-OPT"]),
]
d["seals"] = [
    {"sealId": "S1", "instanceId": "SEAL-S1", "linkMode": "ensemble", "memberIds": ["FP-S", "SB-A"], "windowTicks": 160, "links": ["FP-S", "SB-A"]},
    {"sealId": "S2", "instanceId": "SEAL-S2", "linkMode": "direct", "links": ["FP-G"]},
]
d["solutionSteps"] = [
    st(1, "BODY-PIANO", "CORE-CHIME", "MAT-QUARTZ", "P-B1", "FP-S"),
    st(2, "BODY-FLUTE", "CORE-REED", "MAT-WOOD", "P-G", "SB-A"),
    st(3, "BODY-PIANO", "CORE-CHIME", "MAT-QUARTZ", "P-B2", "FP-G"),
]
d["hints"] = {
    "nudge": "Bloom the forgotten stage with Lumen Quartz, then wake the Sleepbell before the shared ring closes.",
    "point": "Craft a Lumen Quartz Chime Piano at the Field Bench; use it at P-B1 and P-B2, and the flute at P-G.",
    "plan": "1. Craft the Lumen Quartz Chime Piano at the Field Bench. 2. From P-B1, Bloom the Forgotten Stage. 3. Switch to the flute, run to P-G and wake Sleepbell A within 8.0 s. 4. From P-B2, Bloom the orchard gate arch. 5. Reach the Crown.",
}
levels.append(d)

# ---------------- LVL-01-04 ----------------
d = base("LVL-01-04", "REG-01", "The Laughing Round", "Medium", "Finale", 14, 75, "MUS-003", ["STB-013", "STB-014", "STB-015", "STB-016", "STB-017"],
         [[3.0, 0.6], [20.0, 1.0], [25.0, 2.6]], [42.0, 0.0], ["CORE-DULCIMER", "ACC-TUNER"],
         region_bonus=60, voice="VOICE-01", teaching="two_instrument_chain", panels=3,
         loadout=["Whistlewood Bellows Flute", "Lumen Quartz Chime Piano"])
d["objects"] = [
    o("GK-1", 8, 8.0, 4.2, "Gust", "Verdant"), o("SB-F", 7, 20.0, 0.0, "Gust", "Verdant"),
    o("FP-F", 22, 25.0, 2.0, "Bloom", "Memory"), o("FP-B", 22, 37.0, 2.0, "Bloom", "Memory"),
    o("GATE-4", 27, 12.0, 0.0), o("GATE-5", 27, 30.0, 0.0), o("PLAQUE-1", 3, 8.0, 1.6),
    o("TOBIN", 3, 40.5, 0.0), o("SEAL-S1", 5, 12.0, 2.8), o("SEAL-S2", 5, 30.0, 2.8), o("SEAL-S3", 5, 39.0, 2.8),
    o("CROWN", 6, 42.0, 0.0),
]
d["objects"][7]["role"] = "npc-tobin"
d["playPads"] = [p("P-K", 8.0, 0.0, ["GK-1"]), p("P-B", 23.0, 0.0, ["FP-F"]), p("P-G", 16.5, 0.0, ["SB-F"]), p("P-BB", 37.0, 0.0, ["FP-B"])]
d["seals"] = [
    {"sealId": "S1", "instanceId": "SEAL-S1", "linkMode": "direct", "links": ["GK-1"]},
    {"sealId": "S2", "instanceId": "SEAL-S2", "linkMode": "ensemble", "memberIds": ["FP-F", "SB-F"], "windowTicks": 200, "links": ["FP-F", "SB-F"]},
    {"sealId": "S3", "instanceId": "SEAL-S3", "linkMode": "direct", "links": ["FP-B"]},
]
d["solutionSteps"] = [
    st(1, "BODY-FLUTE", "CORE-BELLOWS", "MAT-WOOD", "P-K", "GK-1"),
    st(2, "BODY-PIANO", "CORE-CHIME", "MAT-QUARTZ", "P-B", "FP-F"),
    st(3, "BODY-FLUTE", "CORE-BELLOWS", "MAT-WOOD", "P-G", "SB-F"),
    st(4, "BODY-PIANO", "CORE-CHIME", "MAT-QUARTZ", "P-BB", "FP-B"),
]
d["hints"] = {
    "nudge": "Kite first, then bloom the stage and wake the Sleepbell inside the shared ring, then bloom the bells.",
    "point": "Use the Bellows flute at P-K and P-G, and the Crystal Piano at P-B and P-BB.",
    "plan": "1. From P-K, hold Gust on Glider Kite 1. 2. From P-B, Bloom the Forgotten Stage. 3. Switch to the flute, run to P-G and wake Sleepbell F within 10.0 s. 4. From P-BB, Bloom the Forgotten Bells. 5. Interact with Tobin at the Maypole and enter the Crown.",
}
levels.append(d)

# ---------------- LVL-02-01 ----------------
d = base("LVL-02-01", "REG-02", "First Beat", "Tutorial", "Story", 9, 90, "MUS-004", ["STB-018", "STB-019", "STB-020"],
         [[1.0, 0.6], [14.0, 0.6], [26.5, 0.6]], [30.0, 0.0], ["CORE-HAMMER", "CORE-KETTLE"],
         teaching="pulse_clockwork_ore_cube", panels=2, loadout=["Brass Membrane Drum"])
d["objects"] = [
    o("OC-1", 17, 6.0, 0.0, "Pulse", "Clockwork"), o("PL-1", 26, 9.0, 0.0),
    o("GL-1", 4, 24.0, 2.5, "Pulse", "Clockwork", links=["GATE-7"]), o("GATE-6", 27, 12.0, 0.0), o("GATE-7", 27, 27.0, 0.0),
    o("SEAL-S1", 5, 12.0, 2.8), o("SEAL-S2", 5, 27.0, 2.8), o("CROWN", 6, 30.0, 0.0),
]
d["objects"].append({"instanceId": "PARTS-CRATE", "objectId": "OBJ-003", "pos": [2.2, 0.0], "role": "parts-crate", "unlocks": ["BODY-DRUM", "MAT-BRASS", "CORE-MEMBRANE"]})
d["playPads"] = [p("P-CUBE", 4.5, 0.0, ["OC-1"]), p("P-GONG", 24.0, 0.0, ["GL-1"])]
d["seals"] = [
    {"sealId": "S1", "instanceId": "SEAL-S1", "linkMode": "direct", "links": ["OC-1"]},
    {"sealId": "S2", "instanceId": "SEAL-S2", "linkMode": "direct", "links": ["GL-1"]},
]
d["solutionSteps"] = [
    st(1, "BODY-DRUM", "CORE-MEMBRANE", "MAT-BRASS", "P-CUBE", "OC-1", hold=1),
    st(2, "BODY-DRUM", "CORE-MEMBRANE", "MAT-BRASS", "P-CUBE", "OC-1", hold=1),
    st(3, "BODY-DRUM", "CORE-MEMBRANE", "MAT-BRASS", "P-GONG", "GL-1", hold=1),
]
d["hints"] = {
    "nudge": "Tap the drum twice to slide the ore cube onto the plate, then ring the gong.",
    "point": "Craft the Brass Membrane Drum at the Parts Crate; play from P-CUBE twice, then from P-GONG.",
    "plan": "1. Open the Parts Crate and craft the Brass Membrane Drum. 2. From P-CUBE, tap Pulse on Ore Cube. 3. After 0.5 s, tap Pulse again to slide it onto the plate. 4. From P-GONG, tap Pulse at the gong. 5. Reach the Crown.",
}
levels.append(d)

# ---------------- LVL-02-02 ----------------
d = base("LVL-02-02", "REG-02", "Strings in the Dust", "Easy", "Story", 10, 85, "MUS-004", ["STB-021", "STB-022", "STB-023"],
         [[2.0, 0.6], [17.0, 2.6], [27.5, 2.6]], [29.0, 2.0], ["CORE-SPINET", "CORE-AEOLIAN", "MAT-VELVET"],
         teaching="resonance_same_body_two_materials", panels=2, loadout=["Brass Bow Violin", "Lumen Quartz Bow Violin"])
d["objects"] = [
    o("SS-A", 13, 11.0, 0.0, "Resonance", "Clockwork"), o("SS-B", 13, 17.0, 2.0, "Resonance", "Clockwork"),
    o("MB-C", 14, 24.0, 2.0, "Resonance", "Memory"), o("SEAL-S1", 5, 14.0, 3.4), o("SEAL-S2", 5, 26.0, 3.4),
    o("CROWN", 6, 29.0, 2.0),
]
d["objects"].append({"instanceId": "PARTS-CRATE", "objectId": "OBJ-003", "pos": [2.2, 0.0], "role": "parts-crate", "unlocks": ["BODY-VIOLIN", "CORE-BOW"]})
d["playPads"] = [p("P-A", 6.5, 0.0, ["SS-A"]), p("P-B", 14.0, 0.0, ["SS-B"]), p("P-C", 20.5, 2.0, ["MB-C"])]
d["seals"] = [
    {"sealId": "S1", "instanceId": "SEAL-S1", "linkMode": "ensemble", "memberIds": ["SS-A", "SS-B"], "windowTicks": 120, "links": ["SS-A", "SS-B"]},
    {"sealId": "S2", "instanceId": "SEAL-S2", "linkMode": "direct", "links": ["MB-C"]},
]
d["solutionSteps"] = [
    st(1, "BODY-VIOLIN", "CORE-BOW", "MAT-BRASS", "P-A", "SS-A"),
    st(2, "BODY-VIOLIN", "CORE-BOW", "MAT-BRASS", "P-B", "SS-B"),
    st(3, "BODY-VIOLIN", "CORE-BOW", "MAT-QUARTZ", "P-C", "MB-C"),
]
d["hints"] = {
    "nudge": "A Brass violin makes ghost-iron real; a Lumen Quartz violin reveals the memory bridge.",
    "point": "Craft both violins at the Parts Crate; play the Brass one at P-A and P-B within 6 s, then the Quartz one at P-C.",
    "plan": "1. Craft a Brass Bow Violin and a Lumen Quartz Bow Violin. 2. Hold Resonance on Spectral Scaffold A from P-A, cross, and hold on Scaffold B from P-B within 6.0 s. 3. Climb to P-C and hold Resonance on the Memory Bridge with the Quartz violin. 4. Reach the Crown.",
}
levels.append(d)

# ---------------- LVL-02-03 ----------------
d = base("LVL-02-03", "REG-02", "The Heartlift", "Medium", "Story", 13, 70, "MUS-004", ["STB-024", "STB-025", "STB-026"],
         [[2.0, 0.6], [16.0, 3.1], [27.0, 3.1]], [28.0, 2.5], ["ACC-FOCUSER"],
         teaching="bloom_clockwork_prep_first", panels=3,
         loadout=["Brass Chime Piano", "Brass Membrane Drum", "Brass Bow Violin"])
d["objects"] = [
    o("GG-1", 21, 12.0, 4.2, "Bloom", "Clockwork"), o("OC-1", 17, 15.0, 2.5, "Pulse", "Clockwork"),
    o("PL-1", 26, 18.0, 2.5, "Pulse", "Clockwork"), o("SS-1", 13, 23.0, 2.5, "Resonance", "Clockwork"),
    o("LIFT-1", 27, 10.0, 0.0), o("SEAL-S1", 5, 20.0, 3.4), o("SEAL-S2", 5, 25.0, 3.4), o("CROWN", 6, 28.0, 2.5),
]
d["playPads"] = [
    p("P-GEAR-D", 10.5, 0.0, ["GG-1"]), p("P-GEAR-U", 14.0, 2.5, ["GG-1"]), p("P-CUBE", 13.5, 2.5, ["OC-1", "PL-1"]),
    p("P-SS", 19.5, 2.5, ["SS-1"]),
]
d["seals"] = [
    {"sealId": "S1", "instanceId": "SEAL-S1", "linkMode": "ensemble", "memberIds": ["GG-1", "PL-1"], "windowTicks": 200, "links": ["GG-1", "PL-1"]},
    {"sealId": "S2", "instanceId": "SEAL-S2", "linkMode": "direct", "links": ["SS-1"]},
]
d["solutionSteps"] = [
    st(1, "BODY-PIANO", "CORE-CHIME", "MAT-BRASS", "P-GEAR-D", "GG-1"),
    st(2, "BODY-DRUM", "CORE-MEMBRANE", "MAT-BRASS", "P-CUBE", "OC-1", hold=1),
    st(3, "BODY-DRUM", "CORE-MEMBRANE", "MAT-BRASS", "P-CUBE", "OC-1", also=["PL-1"], hold=1),
    st(4, "BODY-VIOLIN", "CORE-BOW", "MAT-BRASS", "P-SS", "SS-1"),
]
d["hints"] = {
    "nudge": "Turn the ghost gear, ride the lift, and push the cube onto the plate before the gear fades.",
    "point": "Play the Brass Piano at P-GEAR-D, step onto the lift, then play the Brass Drum at P-CUBE twice.",
    "plan": "1. From P-GEAR-D, Bloom the Ghost Gear. 2. Step onto Lift 1 and ride to the high platform. 3. From P-CUBE, tap Pulse twice to slide the ore cube onto the plate. 4. From P-SS, hold Resonance on the Spectral Scaffold. 5. Cross and reach the Crown. If the gear fades, replay it from P-GEAR-U.",
}
levels.append(d)

# ---------------- LVL-02-04 ----------------
d = base("LVL-02-04", "REG-02", "The Steady Hammer", "Hard", "Finale", 18, 60, "MUS-004",
         ["STB-023", "STB-027", "STB-028", "STB-029", "STB-030", "STB-031"],
         [[2.0, 0.6], [21.5, 3.6], [31.0, 3.6]], [33.0, 3.0], [], region_bonus=60, voice="VOICE-02",
         teaching="three_instrument_grand_ensemble", panels=3,
         loadout=["Brass Chime Piano", "Brass Bow Violin", "Velvet Reed Hammer Drum"])
d["objects"] = [
    o("GG-1", 21, 6.0, 2.0, "Bloom", "Clockwork"), o("SS-A", 13, 17.0, 3.0, "Resonance", "Clockwork"),
    o("SS-B", 13, 24.0, 3.0, "Resonance", "Clockwork"), o("CD-1", 19, 29.0, 4.5, "Pulse", "Heart"),
    o("LIFT-1", 27, 10.0, 0.0), o("ORIN", 3, 32.0, 3.0), o("SEAL-S1", 5, 20.0, 4.0), o("CROWN", 6, 33.0, 3.0),
]
d["objects"][5]["role"] = "npc-orin"
d["playPads"] = [p("P-GEAR", 6.0, 0.0, ["GG-1"]), p("P-A", 13.5, 3.0, ["SS-A"]), p("P-B", 20.0, 3.0, ["SS-B"]), p("P-D", 26.5, 3.0, ["CD-1"])]
d["seals"] = [
    {"sealId": "S1", "instanceId": "SEAL-S1", "linkMode": "ensemble", "memberIds": ["GG-1", "SS-A", "SS-B", "CD-1"], "windowTicks": 200, "links": ["GG-1", "SS-A", "SS-B", "CD-1"]},
]
d["solutionSteps"] = [
    st(1, "BODY-PIANO", "CORE-CHIME", "MAT-BRASS", "P-GEAR", "GG-1"),
    st(2, "BODY-VIOLIN", "CORE-BOW", "MAT-BRASS", "P-A", "SS-A"),
    st(3, "BODY-VIOLIN", "CORE-BOW", "MAT-BRASS", "P-B", "SS-B"),
    st(4, "BODY-DRUM", "CORE-HAMMER", "MAT-VELVET", "P-D", "CD-1", hold=1),
]
d["hints"] = {
    "nudge": "Gear first, then both ghost bridges, then the courage drum before the gear fades.",
    "point": "Use the Brass Piano at P-GEAR, ride the lift, the Brass Violin at P-A and P-B, then the Velvet Reed Drum at P-D.",
    "plan": "1. From P-GEAR, Bloom the Ghost Gear. 2. Ride Lift 1 to the high platform. 3. From P-A, hold Resonance on Scaffold A; cross. 4. From P-B, hold Resonance on Scaffold B; cross. 5. From P-D, tap Pulse at the Courage Drum. 6. Reach the Crown and ring the bell with Orin.",
}
levels.append(d)

# ---------------- LVL-03-03 ----------------
d = base("LVL-03-03", "REG-03", "The Unheard Bridge", "Hard", "Finale", 18, 60, "MUS-005",
         ["STB-038", "STB-039", "STB-040", "STB-041"], [[2.0, 0.6], [17.0, 0.6], [27.5, 0.6]], [28.5, 0.0], [],
         region_bonus=60, voice="VOICE-03", teaching="coda_perch_bridge_duet", panels=3,
         loadout=["Brass Chime Piano (Coda slot)", "Velvet Reed Membrane Drum", "Velvet Reed Bow Violin"])
d["objects"] = [
    o("GG-W", 21, 10.0, 2.0, "Bloom", "Clockwork"), o("GG-E", 21, 18.0, 2.0, "Bloom", "Clockwork"),
    o("CC-W", 19, 12.0, 3.0, "Pulse", "Heart"), o("LS-1", 15, 18.0, 3.0, "Resonance", "Heart"), o("CC-E", 19, 24.0, 3.0, "Pulse", "Heart"),
    o("CP-1", 29, 14.0, 0.0), o("SENA", 3, 26.5, 0.0), o("DARO", 3, 27.2, 0.0),
    o("SEAL-S1", 5, 16.0, 3.6), o("SEAL-S2", 5, 22.0, 4.2), o("CROWN", 6, 28.5, 0.0),
]
d["objects"][6]["role"] = "npc-sena"
d["objects"][7]["role"] = "npc-daro"
d["codaPerch"] = {"instanceId": "CP-1", "pos": [14.0, 0.0], "anchor": [14.0, 1.0], "mode": "radial", "radius": 6.5, "covers": ["GG-W", "GG-E"]}
d["playPads"] = [p("CP-1", 14.0, 0.0, ["GG-W", "GG-E"]), p("P-W", 12.0, 0.0, ["CC-W"]), p("P-S", 18.0, 0.0, ["LS-1"]), p("P-E", 24.0, 0.0, ["CC-E"])]
d["seals"] = [
    {"sealId": "S1", "instanceId": "SEAL-S1", "linkMode": "ensemble", "memberIds": ["GG-W", "GG-E"], "windowTicks": 200, "links": ["GG-W", "GG-E"]},
    {"sealId": "S2", "instanceId": "SEAL-S2", "linkMode": "ensemble", "memberIds": ["CC-W", "LS-1", "CC-E"], "windowTicks": 200, "links": ["CC-W", "LS-1", "CC-E"]},
]
d["solutionSteps"] = [
    st(1, "BODY-PIANO", "CORE-CHIME", "MAT-BRASS", "CP-1", "GG-W", also=["GG-E"], action="coda-perch-bloom"),
    st(2, "BODY-DRUM", "CORE-MEMBRANE", "MAT-VELVET", "P-W", "CC-W", hold=1),
    st(3, "BODY-VIOLIN", "CORE-BOW", "MAT-VELVET", "P-S", "LS-1"),
    st(4, "BODY-DRUM", "CORE-MEMBRANE", "MAT-VELVET", "P-E", "CC-E", hold=1),
]
d["hints"] = {
    "nudge": "Let Coda hold the piano on the perch so both ghost gears turn at once.",
    "point": "Assign the Brass Chime Piano to Coda's slot, interact at CP-1, then play the Velvet Reed Drum at P-W and P-E and the Violin at P-S.",
    "plan": "1. At CP-1, interact so Coda plays the Brass Chime Piano at the perch; both Ghost Gears turn and the bridge latches. 2. From P-W, tap Pulse at the west Courage Chime. 3. From P-S, hold Resonance on the Listening Shell. 4. From P-E, tap Pulse at the east Courage Chime within 10.0 s. 5. Interact with Sena and Daro at the Arbor, then reach the Crown.",
}
d["rewards"]["tuneTierAvailable"] = 3
levels.append(d)

# ---------------- LVL-04-02 ----------------
d = base("LVL-04-02", "REG-04", "The Last Score", "Expert", "Story", 20, 50, "MUS-006",
         ["STB-045", "STB-046", "STB-047", "STB-048", "STB-049"], [[3.0, 0.6], [33.0, 0.6], [53.0, 0.6]], [56.0, 0.0],
         ["LVL-X-06"], voice="VOICE-04", teaching="four_signature_grand_ensemble", panels=3,
         loadout=["Whistlewood Bellows Flute", "Lumen Quartz Bow Violin", "Brass Membrane Drum (Melody)", "Velvet Reed Chime Piano (Coda slot)"])
d["objects"] = [
    o("SB-1", 7, 10.0, 0.0, "Gust", "Verdant"), o("KS-1", 23, 14.0, 2.0, "Bloom", "Heart"), o("CP-1", 29, 11.0, 0.0),
    o("MB-1", 14, 24.0, 0.0, "Resonance", "Memory"), o("GG-1", 21, 30.0, 2.0, "Bloom", "Clockwork"),
    o("SB-2", 7, 38.0, 0.0, "Gust", "Verdant"), o("MB-2", 14, 44.0, 0.0, "Resonance", "Memory"), o("GG-2", 21, 50.0, 2.0, "Bloom", "Clockwork"),
    o("KS-2", 23, 52.0, 2.0, "Bloom", "Heart"), o("CP-2", 29, 48.0, 0.0),
    o("SEAL-S1", 5, 16.0, 3.8), o("SEAL-S2", 5, 34.0, 3.8), o("SEAL-S3", 5, 54.0, 3.8), o("CROWN", 6, 56.0, 0.0),
]
# Note: GG-1/GG-2 are Pulse x Clockwork receivers for this stage (Ghost Gear restored and turned by a Drum beat).
for obj in d["objects"]:
    if obj["instanceId"] in ("GG-1", "GG-2"):
        obj["verb"] = "Pulse"
        obj["affinity"] = "Clockwork"
d["codaPerch"] = [
    {"instanceId": "CP-1", "pos": [11.0, 0.0], "anchor": [11.0, 1.0], "mode": "radial", "radius": 6.5, "covers": ["KS-1"]},
    {"instanceId": "CP-2", "pos": [48.0, 0.0], "anchor": [48.0, 1.0], "mode": "radial", "radius": 6.5, "covers": ["KS-2"]},
]
d["playPads"] = [
    p("P-F1", 5.5, 0.0, ["SB-1"]), p("CP-1", 11.0, 0.0, ["KS-1"]), p("P-MB1", 20.0, 0.0, ["MB-1"]), p("P-G1", 28.0, 0.0, ["GG-1"]),
    p("P-F2", 34.0, 0.0, ["SB-2"]), p("P-MB2", 40.0, 0.0, ["MB-2"]), p("CP-2", 48.0, 0.0, ["KS-2"]), p("P-G2", 48.0, 0.0, ["GG-2"]),
]
d["seals"] = [
    {"sealId": "S1", "instanceId": "SEAL-S1", "linkMode": "ensemble", "memberIds": ["SB-1", "KS-1"], "windowTicks": 200, "links": ["SB-1", "KS-1"]},
    {"sealId": "S2", "instanceId": "SEAL-S2", "linkMode": "ensemble", "memberIds": ["MB-1", "GG-1"], "windowTicks": 200, "links": ["MB-1", "GG-1"]},
    {"sealId": "S3", "instanceId": "SEAL-S3", "linkMode": "ensemble", "memberIds": ["SB-2", "MB-2", "GG-2", "KS-2"], "windowTicks": 240, "links": ["SB-2", "MB-2", "GG-2", "KS-2"]},
]
d["solutionSteps"] = [
    st(1, "BODY-FLUTE", "CORE-BELLOWS", "MAT-WOOD", "P-F1", "SB-1"),
    st(2, "BODY-PIANO", "CORE-CHIME", "MAT-VELVET", "CP-1", "KS-1", action="coda-perch-bloom"),
    st(3, "BODY-VIOLIN", "CORE-BOW", "MAT-QUARTZ", "P-MB1", "MB-1"),
    st(4, "BODY-DRUM", "CORE-MEMBRANE", "MAT-BRASS", "P-G1", "GG-1", hold=1),
    st(5, "BODY-FLUTE", "CORE-BELLOWS", "MAT-WOOD", "P-F2", "SB-2"),
    st(6, "BODY-VIOLIN", "CORE-BOW", "MAT-QUARTZ", "P-MB2", "MB-2"),
    st(7, "BODY-PIANO", "CORE-CHIME", "MAT-VELVET", "CP-2", "KS-2", action="coda-perch-bloom"),
    st(8, "BODY-DRUM", "CORE-MEMBRANE", "MAT-BRASS", "P-G2", "GG-2", hold=1),
]
d["hints"] = {
    "nudge": "You need four voices. Coda can hold the Piano's Heart bloom while you carry the Flute, Violin and Drum.",
    "point": "Equip the Whistlewood Flute, Lumen Quartz Violin and Brass Drum on Melody and the Velvet Reed Chime Piano on Coda; use CP-1 and CP-2 for the keepsakes.",
    "plan": "1. From P-F1, wake Sleepbell 1. 2. At CP-1, let Coda Bloom Keepsake 1. 3. From P-MB1, reveal Memory Bridge 1 with the Quartz Violin. 4. From P-G1, ring Ghost Gear 1 with the Brass Drum. 5. From P-F2, wake Sleepbell 2. 6. From P-MB2, reveal Memory Bridge 2. 7. At CP-2, let Coda Bloom Keepsake 2. 8. From P-G2, ring Ghost Gear 2. 9. Reach the Crown.",
}
levels.append(d)

for d in levels:
    fn = os.path.join(OUT, d["id"] + ".json")
    with open(fn, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
        f.write("\n")

readme = ["# Sample Stage Data (music-stage/1)", "",
          "Ten fully specified sample stages generated by `tools/build_level_data.py` and checked by `tools/validate_stage.py` and `tools/replay_stage.py`.",
          "These files are design data for the host validator and reference replay; Unity runtime replay remains HOLD until a build exists.", "",
          "| File | Stage | Tier / type | Seals | Solution steps |", "|---|---|---|---|---|"]
for d in levels:
    readme.append(f"| `{d['id']}.json` | {d['name']} | {d['tier']} / {d['type']} | {len(d['seals'])} | {len(d['solutionSteps'])} |")
readme.append("")
with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(readme))

print("wrote", len(levels), "stage JSON files to", OUT)
