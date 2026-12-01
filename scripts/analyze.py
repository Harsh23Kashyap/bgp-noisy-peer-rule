"""Turn beacon JSONL into outbreak curves and per-peer rates.

Usage: analyze.py <out.json> <first day YYYY-MM-DD> <days> <slot list or 'all'> <jsonl> [<jsonl> ...]
Slots are HH:MM announcement times; 'all' means the 96 quarter hours.
"""
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import zombies  # noqa: E402

MAX_WINDOW_S = zombies.ANNOUNCE_TO_WITHDRAW_S + max(zombies.THRESHOLDS_MIN) * 60


def build_cohort(rows, first_day, days, slots):
    """{(prefix, day): (announce_ts, [(ts, peer, type)])}; each window has no state from earlier windows."""
    cohort = {}
    for d in range(days):
        day = first_day + dt.timedelta(days=d)
        for hhmm in slots:
            prefix = "2a0d:3dc1:%s::/48" % (hhmm.replace(":", "").lstrip("0") or "")
            prefix = prefix.replace(":::", "::")
            cohort[(prefix, day.isoformat())] = (zombies.announcement_time(prefix, day), [])
    by_prefix = {}
    for key, (ts, _) in cohort.items():
        by_prefix.setdefault(key[0], []).append((ts, key))
    for r in rows:
        for ts, key in by_prefix.get(r["prefix"], ()):
            if ts <= r["ts"] <= ts + MAX_WINDOW_S:
                cohort[key][1].append((r["ts"], r["peer"], r["type"]))
    return cohort


def stuck_spread(cohort, peers, threshold_min=90):
    """Mechanism check: distinct days and UTC hours in which each peer held a stuck route."""
    spread = {p: (set(), set()) for p in peers}
    for (prefix, day), (ts, recs) in cohort.items():
        for p in zombies.stuck_peers(recs, ts, threshold_min) & set(peers):
            spread[p][0].add(day)
            spread[p][1].add(dt.datetime.fromtimestamp(ts, dt.timezone.utc).hour)
    return {p: {"days": len(d), "hours": len(h)} for p, (d, h) in sorted(spread.items())}


def summarize(cohort, rule_flagged=None):
    rates = zombies.per_peer_rates(cohort, 90)
    flagged = zombies.flag_noisy(rates) if rule_flagged is None else rule_flagged
    curve = lambda ex: {t: list(v) for t, v in zombies.outbreak_curve(cohort, ex).items()}
    return {
        "announcements": len(cohort),
        "announcements_seen": sum(1 for _, recs in cohort.values() if recs),
        "peers": len(rates),
        "all_peers": curve(frozenset()),
        "paper_noisy_excluded": curve(zombies.NOISY_PEERS),
        "rule_flagged": sorted(flagged),
        "rule_excluded": curve(frozenset(flagged)),
        "stuck_spread_90min": stuck_spread(cohort, set(flagged) | zombies.NOISY_PEERS),
        "per_peer_90min": {p: list(v) for p, v in sorted(rates.items())},
    }


def load(paths):
    rows = []
    for p in paths:
        with open(p) as f:
            rows += [json.loads(line) for line in f]
    return rows


def main(argv):
    out, first, days, slots = argv[0], dt.date.fromisoformat(argv[1]), int(argv[2]), argv[3]
    slots = [f"{h:02d}:{m:02d}" for h in range(24) for m in (0, 15, 30, 45)] if slots == "all" else slots.split(",")
    result = summarize(build_cohort(load(argv[4:]), first, days, slots))
    with open(out, "x") as f:
        json.dump(result, f, indent=1)
        f.write("\n")
    print(json.dumps({k: result[k] for k in ("announcements", "announcements_seen", "peers", "rule_flagged")}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
