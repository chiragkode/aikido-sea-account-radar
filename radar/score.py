"""Turn accounts + triggers into a ranked, explainable list."""
from __future__ import annotations

from datetime import date

from . import config


def decay(days_old: int) -> float:
    return 0.5 ** (max(days_old, 0) / config.HALF_LIFE_DAYS)


def score_account(acc: dict, triggers: list[dict], all_accounts: list[dict], today: date) -> dict:
    w = config.WEIGHTS
    seg = config.SEGMENT_FIT.get(acc["segment"], 0.5)
    mkt = config.MARKET_PRIORITY.get(acc["market"], 0.5)
    comp = config.COMPLIANCE.get(acc["regime"], 0.5)
    scale = config.SCALE_FIT[acc["scale_band"]]

    pts, mine = 0.0, []
    for t in triggers:
        if t["account"] != acc["id"]:
            continue
        age = (today - date.fromisoformat(t["date"])).days
        v = config.TRIGGER_WEIGHT.get(t["type"], 0.3) * decay(age)
        pts += v
        mine.append({**t, "days_old": age, "points": round(v, 2)})
    timing = max(0.0, min(pts / config.TIMING_CAP, 1.0))

    customer = acc["aikido_status"].startswith("customer")
    named = [a for a in all_accounts if a["aikido_status"].startswith("customer") and a["id"] != acc["id"]]
    if customer or any(a["market"] == acc["market"] and a["segment"] == acc["segment"] for a in named):
        ref = 1.0
    elif any(a["market"] == acc["market"] or a["segment"] == acc["segment"] for a in named):
        ref = 0.5
    else:
        ref = 0.0
    refs = [a["name"] for a in named if a["market"] == acc["market"] or a["segment"] == acc["segment"]]

    factors = {"segment_fit": seg, "scale": scale, "timing": round(timing, 3),
               "compliance": comp, "market_priority": mkt, "reference_pull": ref}
    parts = {k: factors[k] * w[k] for k in w}
    total = round(sum(parts.values()), 1)
    tier = next(t for cut, t in config.TIERS if total >= cut)
    top = max(mine, key=lambda t: t["points"], default=None)
    return {
        **acc,
        "segment_label": config.SEGMENT_LABEL[acc["segment"]],
        "market_label": config.MARKET_LABEL[acc["market"]],
        "compliance_label": config.COMPLIANCE_LABEL[acc["regime"]],
        "score": total,
        "tier": tier,
        "parts": {k: round(v, 1) for k, v in parts.items()},
        "factors": factors,
        "motion": "Expand" if customer else "New logo",
        "route": config.route_for(acc["scale_band"], acc["aikido_status"]),
        "personas": config.PERSONAS[acc["segment"]],
        "wedge": config.WEDGE[acc["segment"]],
        "displace": config.DISPLACE[acc["segment"]],
        "references": refs[:3],
        "angle": config.TRIGGER_ANGLE[top["type"]] if top else "No live trigger: nurture with a security insight for their sector, re-check monthly.",
        "triggers": sorted(mine, key=lambda t: t["date"], reverse=True),
        "seat_estimate": config.DEVS_BY_SCALE[acc["scale_band"]],
        "register": config.REGULATOR_REGISTER[acc["market"]],
    }


def rank(accounts: list[dict], triggers: list[dict], today: date) -> list[dict]:
    rows = [score_account(a, triggers, accounts, today) for a in accounts]
    rows.sort(key=lambda r: r["score"], reverse=True)
    for i, r in enumerate(rows, 1):
        r["rank"] = i
    return rows
