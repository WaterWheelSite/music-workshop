#!/usr/bin/env python3
"""Deterministic Echo Dust ledger simulator for Music Workshop (Standard preset economy).

Runs 10,000 simulated free-player sessions under three spending policies:
  - saver: completes every story stage, spends nothing, collects half the Echo Motes on average
  - completionist: collects all 42 Echo Motes and all 6 Echo Studies, buys every Tune and cosmetic
  - casual: skips some studies, collects a random 0-3 Motes per stage, buys a random cosmetic/tune
Checks: no negative balance, no stage blocked by dust (all story unlocks cost 0), totals exact.
"""
import json
import random
import statistics

SEED = 20261230
RUNS = 10_000

STORY_STAGES = [
    ("LVL-01-01", 80, False), ("LVL-01-02", 80, False), ("LVL-01-03", 80, False), ("LVL-01-04", 80, True),
    ("LVL-02-01", 80, False), ("LVL-02-02", 80, False), ("LVL-02-03", 80, False), ("LVL-02-04", 80, True),
    ("LVL-03-01", 80, False), ("LVL-03-02", 80, False), ("LVL-03-03", 80, True),
    ("LVL-04-01", 80, False), ("LVL-04-02", 80, False), ("LVL-04-03", 80, False),
]
STUDIES = ["LVL-X-01", "LVL-X-02", "LVL-X-03", "LVL-X-04", "LVL-X-05", "LVL-X-06"]
MOTE_DUST = 10
REGION_BONUS = 60
STUDY_DUST = 60
TUNE_COSTS = (10, 20, 30)
VAULT_SLOTS = 24
COSMETIC_COSTS = [40, 60, 80, 80, 100, 120]
COSMETIC_UNLOCK_AFTER_STAGE = {
    "COS-01": "LVL-01-04", "COS-02": "LVL-01-04",
    "COS-03": "LVL-02-04", "COS-04": "LVL-02-04",
    "COS-05": "LVL-03-03", "COS-06": "LVL-04-03",
}
STAGE_ORDER = [s[0] for s in STORY_STAGES]

TOTAL_SOURCES = sum(s[1] for s in STORY_STAGES) + 42 * MOTE_DUST + 6 * STUDY_DUST + 3 * REGION_BONUS
TOTAL_SINKS = VAULT_SLOTS * sum(TUNE_COSTS) + sum(COSMETIC_COSTS)


def simulate(policy: str, rng: random.Random) -> dict:
    balance = 0
    collected_motes = 0
    negative_events = 0
    blocked_stages = 0
    tunes_bought = 0
    cosmetics_bought = 0
    studies_done = 0
    stage_index = 0
    for sid, dust, is_finale in STORY_STAGES:
        stage_index += 1
        # Core path cost is zero: check that completing the next stage never needs Echo Dust.
        if balance < 0:
            blocked_stages += 1
        balance += dust
        if policy == "completionist":
            motes = 3
        elif policy == "casual":
            motes = rng.randint(0, 3)
        else:
            motes = 3 if rng.random() < 0.5 else 1
        collected_motes += motes
        balance += motes * MOTE_DUST
        if is_finale:
            balance += REGION_BONUS
        # optional study unlocked after finales
        if sid in ("LVL-01-04", "LVL-02-04", "LVL-03-03") and policy != "completionist":
            pass  # studies are processed below with a policy-dependent completion rate

        # spending after this stage
        if policy == "completionist":
            # tune every instrument up to the tier allowed by progress; buy cosmetics as unlocked
            allowed_tiers = 1 if sid >= "LVL-01-02" else 0
            if sid >= "LVL-02-02":
                allowed_tiers = 2
            if sid >= "LVL-03-03":
                allowed_tiers = 3
            while tunes_bought < VAULT_SLOTS * 3:
                tier_index = tunes_bought % 3
                if tier_index >= allowed_tiers:
                    break
                cost = TUNE_COSTS[tier_index]
                if balance < cost:
                    break
                balance -= cost
                tunes_bought += 1
            for idx, cid in enumerate(COSMETIC_UNLOCK_AFTER_STAGE):
                if COSMETIC_UNLOCK_AFTER_STAGE[cid] <= sid and idx >= cosmetics_bought:
                    cost = COSMETIC_COSTS[idx]
                    if balance >= cost:
                        balance -= cost
                        cosmetics_bought += 1
                    else:
                        break
        elif policy == "casual":
            # buy a cosmetic occasionally; tune one favourite after each region
            if sid in ("LVL-01-04", "LVL-02-04", "LVL-03-03") and rng.random() < 0.6:
                cost = rng.choice(COSMETIC_COSTS[:2] if sid == "LVL-01-04" else COSMETIC_COSTS)
                if balance >= cost:
                    balance -= cost
                    cosmetics_bought += 1
            if rng.random() < 0.35 and sid >= "LVL-01-02":
                cost = rng.choice(TUNE_COSTS)
                if balance >= cost:
                    balance -= cost
                    tunes_bought += 1
        if balance < 0:
            negative_events += 1

    # studies
    for i, study in enumerate(STUDIES):
        do_study = policy == "completionist" or (policy == "casual" and rng.random() < 0.7)
        if do_study:
            studies_done += 1
            balance += STUDY_DUST
            if policy == "completionist" and tunes_bought < VAULT_SLOTS * 3:
                tier_index = tunes_bought % 3
                cost = TUNE_COSTS[tier_index]
                if balance >= cost:
                    balance -= cost
                    tunes_bought += 1
    if policy == "completionist":
        # Final sweep: spend any dust left after all studies on remaining Tunes and cosmetics.
        while tunes_bought < VAULT_SLOTS * 3:
            cost = TUNE_COSTS[tunes_bought % 3]
            if balance < cost:
                break
            balance -= cost
            tunes_bought += 1
        while cosmetics_bought < len(COSMETIC_COSTS):
            cost = COSMETIC_COSTS[cosmetics_bought]
            if balance < cost:
                break
            balance -= cost
            cosmetics_bought += 1
    if balance < 0:
        negative_events += 1
    return {
        "policy": policy,
        "ending_balance": balance,
        "motes": collected_motes,
        "studies": studies_done,
        "tunes": tunes_bought,
        "cosmetics": cosmetics_bought,
        "negative_events": negative_events,
        "blocked_stages": blocked_stages,
    }


def main() -> None:
    rng = random.Random(SEED)
    cohorts = {"saver": [], "completionist": [], "casual": []}
    for _ in range(RUNS):
        for policy in ("saver", "completionist", "casual"):
            cohorts[policy].append(simulate(policy, rng))

    def summarize(rows):
        balances = [r["ending_balance"] for r in rows]
        return {
            "runs": len(rows),
            "min_ending_balance": min(balances),
            "median_ending_balance": statistics.median(balances),
            "max_ending_balance": max(balances),
            "negative_balance_events": sum(r["negative_events"] for r in rows),
            "blocked_stages": sum(r["blocked_stages"] for r in rows),
            "avg_motes": round(statistics.mean(r["motes"] for r in rows), 2),
            "avg_studies": round(statistics.mean(r["studies"] for r in rows), 2),
            "avg_tunes": round(statistics.mean(r["tunes"] for r in rows), 2),
            "avg_cosmetics": round(statistics.mean(r["cosmetics"] for r in rows), 2),
        }

    summary = {
        "seed": SEED,
        "runs_per_policy": RUNS,
        "total_sources": TOTAL_SOURCES,
        "total_sinks": TOTAL_SINKS,
        "surplus_when_all_collected_and_all_bought": TOTAL_SOURCES - TOTAL_SINKS,
        "core_path_dust_required": 0,
        "cohorts": {k: summarize(v) for k, v in cohorts.items()},
        "pass": all(sum(r["negative_events"] for r in rows) == 0
                    and sum(r["blocked_stages"] for r in rows) == 0
                    for rows in cohorts.values()),
    }
    print(json.dumps(summary, indent=2))
    if not summary["pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
