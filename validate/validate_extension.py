"""Independent validator for results/extension/summary.json.

Written from PROTOCOL.md and Sections 3.1 and 5 of the paper, not from the producer code, and
imports nothing from src/ or scripts/. Recomputes every count in summary.json from the raw
beacon JSONL, checks identities, the cohort split and input hashes, then plants corruptions
and confirms each one is rejected.

Usage: python3 validate/validate_extension.py [<summary.json> <out.json>]
"""
import copy
import datetime as dt
import gzip
import hashlib
import json
import os
import sys

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EXT = os.path.join(PKG, "results", "extension")
DAYS = ["2024-06-07", "2024-06-08", "2024-06-09"]
JSONL = [os.path.join(EXT, f"rrc25-{d}.jsonl") for d in DAYS + ["2024-06-10"]]
PAPER_NOISY = {"2a0c:9a40:1031::504", "2001:678:3f4:5::1", "176.119.234.201"}
THRESHOLDS = list(range(90, 181, 10))
WITHDRAW_AFTER_S = 900
MIN_RATE, MIN_STUCK = 0.045, 3
FETCH_START = dt.datetime(2024, 6, 7, 0, 0, tzinfo=dt.timezone.utc).timestamp()
FETCH_END = dt.datetime(2024, 6, 10, 3, 20, tzinfo=dt.timezone.utc).timestamp()


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def slot_prefix(hour, minute):
    """Approach-1 beacon for HH:MM is 2a0d:3dc1:<HHMM without leading zeros>::/48; 00:00 is 2a0d:3dc1::/48."""
    group = str(hour * 100 + minute) if hour or minute else ""
    return f"2a0d:3dc1:{group}::/48" if group else "2a0d:3dc1::/48"


def windows():
    """One entry per cohort announcement: (prefix, day, announce_ts)."""
    out = []
    for d in DAYS:
        y, m, dd = map(int, d.split("-"))
        for h in range(24):
            for mi in (0, 15, 30, 45):
                ts = dt.datetime(y, m, dd, h, mi, tzinfo=dt.timezone.utc).timestamp()
                out.append((slot_prefix(h, mi), d, ts))
    return out


def recompute(rows):
    by_prefix = {}
    for r in rows:
        by_prefix.setdefault(r["prefix"], []).append((r["ts"], r["peer"], r["type"]))
    for v in by_prefix.values():
        v.sort()
    wins = windows()
    max_span = WITHDRAW_AFTER_S + max(THRESHOLDS) * 60
    per_window = []
    for prefix, day, a in wins:
        ups = [u for u in by_prefix.get(prefix, []) if a <= u[0] <= a + max_span]
        state = {}
        for t in THRESHOLDS:
            cut = a + WITHDRAW_AFTER_S + t * 60
            last = {}
            for ts, peer, kind in ups:
                if ts <= cut:
                    last[peer] = kind
            state[t] = {p for p, k in last.items() if k == "A"}
        recv = {p for ts, p, k in ups if k == "A" and ts <= a + WITHDRAW_AFTER_S + 90 * 60}
        per_window.append((day, a, bool(ups), recv, state))

    received, stuck90 = {}, {}
    for _, _, _, recv, state in per_window:
        for p in recv:
            received[p] = received.get(p, 0) + 1
        for p in state[90]:
            stuck90[p] = stuck90.get(p, 0) + 1
    rates = {p: [stuck90.get(p, 0), n] for p, n in received.items()}
    flagged = sorted(p for p, (k, n) in rates.items() if k >= MIN_STUCK and k / n >= MIN_RATE)

    def curve(excl):
        return {str(t): [sum(1 for w in per_window if w[4][t] - excl), len(per_window)] for t in THRESHOLDS}

    spread = {}
    for p in sorted(set(flagged) | PAPER_NOISY):
        ds = {w[0] for w in per_window if p in w[4][90]}
        hs = {dt.datetime.fromtimestamp(w[1], dt.timezone.utc).hour for w in per_window if p in w[4][90]}
        spread[p] = {"days": len(ds), "hours": len(hs)}
    all90 = {i for i, w in enumerate(per_window) if w[4][90]}
    exc90 = {i for i, w in enumerate(per_window) if w[4][90] - PAPER_NOISY}
    return {
        "announcements": len(per_window),
        "announcements_seen": sum(1 for w in per_window if w[2]),
        "peers": len(rates),
        "all_peers": curve(set()),
        "paper_noisy_excluded": curve(PAPER_NOISY),
        "rule_flagged": flagged,
        "rule_excluded": curve(set(flagged)),
        "stuck_spread_90min": spread,
        "per_peer_90min": dict(sorted(rates.items())),
    }, {"discordant_90": len(all90 - exc90), "reverse_discordant_90": len(exc90 - all90)}


def jaccard(a, b):
    a, b = set(a), set(b)
    return len(a & b) / len(a | b) if a | b else 1.0


def compare(summary, ref):
    """Exact comparison; key order in lists matters (rule_flagged is sorted by the protocol output)."""
    diffs = []
    for k in ref:
        if k not in summary:
            diffs.append(f"missing {k}")
        elif json.dumps(summary[k], sort_keys=True) != json.dumps(ref[k], sort_keys=True):
            diffs.append(f"{k} differs")
    for k in summary:
        if k not in ref:
            diffs.append(f"unexpected {k}")
    return diffs


def identity_checks(s):
    c = []
    n = s["announcements"]
    c.append(("cohort size 3 days x 96 = 288", n == 288, f"{n}"))
    for name in ("all_peers", "paper_noisy_excluded", "rule_excluded"):
        ok = all(v[1] == n and 0 <= v[0] <= n for v in s[name].values()) and sorted(map(int, s[name])) == THRESHOLDS
        c.append((f"{name} denominators equal {n} at 10 thresholds", ok, ""))
        ok = all(s[name][t][0] <= s["all_peers"][t][0] for t in s[name])
        c.append((f"{name} counts never exceed all_peers", ok, ""))
    ok = all(0 <= k <= m for k, m in s["per_peer_90min"].values())
    c.append(("per-peer stuck <= received", ok, ""))
    c.append(("peers equals per_peer_90min length", s["peers"] == len(s["per_peer_90min"]), ""))
    c.append(("rule_flagged sorted", s["rule_flagged"] == sorted(s["rule_flagged"]), ""))
    re_flag = sorted(p for p, (k, m) in s["per_peer_90min"].items() if m and k >= MIN_STUCK and k / m >= MIN_RATE)
    c.append(("rule_flagged equals rule applied to per_peer_90min", re_flag == s["rule_flagged"], str(re_flag)))
    return c


def split_and_hash_checks(rows):
    c = []
    rec = json.load(gzip.open(os.path.join(EXT, "receipt-analyze.json.gz")))
    # receipts store absolute paths from the run; match by file name so a moved copy (batch layout) still checks
    logged = {os.path.basename(k): v for k, v in rec["input_sha256"].items()}
    for p in JSONL:
        ok = logged.get(os.path.basename(p)) == sha256(p)
        c.append((f"sha256 of {os.path.basename(p)} matches analyze receipt", ok, sha256(p)[:16]))
    ts = [r["ts"] for r in rows]
    c.append(("all rows inside fetch range 2024-06-07 00:00 to 2024-06-10 03:20 UTC",
              min(ts) >= FETCH_START and max(ts) < FETCH_END, f"{min(ts)} to {max(ts)}"))
    dev_start = dt.datetime(2024, 6, 5, tzinfo=dt.timezone.utc).timestamp()
    dev_end = dt.datetime(2024, 6, 6, tzinfo=dt.timezone.utc).timestamp()
    c.append(("no development-slice (2024-06-05) rows in cohort", not any(dev_start <= t < dev_end for t in ts), ""))
    c.append(("all rows in beacon supernet 2a0d:3dc1::/32",
              all(r["prefix"].startswith("2a0d:3dc1:") for r in rows), ""))
    c.append(("all row types are A or W", all(r["type"] in ("A", "W") for r in rows), ""))
    nfiles = 0
    for p in JSONL:
        with open(p + ".progress.jsonl") as f:
            prog = [json.loads(line) for line in f]
        nfiles += len(prog)
        if any(e.get("error") for e in prog):
            c.append((f"no failed files in {os.path.basename(p)}", False, ""))
    c.append(("903 of 903 update files logged", nfiles == 903, str(nfiles)))
    return c


def validate(summary, rows):
    ref, extra = recompute(rows)
    diffs = compare(summary, ref)
    return not diffs and all(ok for _, ok, _ in identity_checks(summary)), ref, extra, diffs


def corruptions(summary, rows):
    tests = []

    def run(name, s=summary, r=rows):
        ok, _, _, _ = validate(s, r)
        tests.append({"name": name, "rejected": not ok})

    s = copy.deepcopy(summary)
    s["rule_flagged"] = list(reversed(s["rule_flagged"]))
    run("reorder: reverse rule_flagged list", s)
    s = copy.deepcopy(summary)
    s["all_peers"]["90"], s["all_peers"]["180"] = s["all_peers"]["180"], s["all_peers"]["90"]
    run("reorder: swap all_peers counts at 90 and 180 minutes", s)
    s = copy.deepcopy(summary)
    s["rule_excluded"]["120"][0] += 1
    run("score change: rule_excluded at 120 minutes plus 1", s)
    s = copy.deepcopy(summary)
    k = "176.119.234.201"
    s["per_peer_90min"][k][0] -= 1
    run("score change: one stuck announcement removed from 176.119.234.201", s)
    s = copy.deepcopy(summary)
    s["rule_flagged"] = s["rule_flagged"][:2]
    run("membership change: drop one flagged peer", s)
    s = copy.deepcopy(summary)
    s["rule_flagged"] = sorted(s["rule_flagged"] + ["2a06:1280:ae02::1"])
    run("membership change: add highest unflagged peer", s)
    s = copy.deepcopy(summary)
    s["per_peer_90min"]["2001:db8::1"] = [0, 288]
    s["peers"] += 1
    run("membership change: invented peer added consistently", s)
    r = copy.deepcopy(rows)
    peer = "2a0c:9a40:1031::504"
    mine = [i for i, row in enumerate(r) if row["peer"] == peer]
    for prefix, _, a in windows():
        cut = a + WITHDRAW_AFTER_S + 90 * 60
        idx = [i for i in mine if r[i]["prefix"] == prefix and a <= r[i]["ts"] <= cut]
        if idx:
            top = max(r[i]["ts"] for i in idx)
            at_top = [i for i in idx if r[i]["ts"] == top]
            if all(r[i]["type"] == "A" for i in at_top):
                for i in at_top:
                    r[i]["type"] = "W"
                break
    run("label flip: one stuck announcement of 2a0c:9a40:1031::504 set to W", summary, r)
    r = copy.deepcopy(rows)
    flips = 0
    for row in r:
        if row["peer"] == "2001:678:3f4:5::1" and row["type"] == "A" and flips < 400:
            row["type"] = "W"
            flips += 1
    run("label flip: 400 raw announcements of 2001:678:3f4:5::1 set to W", summary, r)
    return tests


def main(argv):
    summary_path = argv[0] if argv else os.path.join(EXT, "summary.json")
    out_path = argv[1] if len(argv) > 1 else os.path.join(PKG, "results", "extension-validation.json")
    with open(summary_path) as f:
        summary = json.load(f)
    rows = []
    for p in JSONL:
        with open(p) as f:
            rows += [json.loads(line) for line in f]

    ok, ref, extra, diffs = validate(summary, rows)
    checks = [{"name": "summary.json equals independent recomputation on every field", "ok": not diffs,
               "detail": "; ".join(diffs) or f"{len(ref)} of {len(ref)} fields equal"}]
    checks += [{"name": n, "ok": o, "detail": d} for n, o, d in identity_checks(summary)]
    checks += [{"name": n, "ok": o, "detail": d} for n, o, d in split_and_hash_checks(rows)]
    jac = jaccard(ref["rule_flagged"], PAPER_NOISY)
    checks.append({"name": "primary endpoint Jaccard(rule set, paper list) recomputed", "ok": True, "detail": str(jac)})
    eq = all(abs(ref["rule_excluded"][t][0] - ref["paper_noisy_excluded"][t][0]) <= 1 for t in ref["rule_excluded"])
    checks.append({"name": "equivalence margin 1 at every threshold", "ok": eq, "detail": ""})
    checks.append({"name": "discordant floor: >= 10 announcements outbreak with all peers, not with list excluded, 90 min",
                   "ok": extra["discordant_90"] >= 10, "detail": f"{extra['discordant_90']} of 288"})
    checks.append({"name": "no announcement outbreak with list excluded but not with all peers",
                   "ok": extra["reverse_discordant_90"] == 0, "detail": str(extra["reverse_discordant_90"])})
    tests = corruptions(summary, rows)
    passed = all(c["ok"] for c in checks) and all(t["rejected"] for t in tests)
    verdict = "supported" if jac == 1.0 else "not supported"
    result = {
        "validator": "validate/validate_extension.py",
        "label": "separately implemented local validation",
        "inputs": {os.path.relpath(p, PKG): sha256(p) for p in [summary_path] + JSONL},
        "passed": passed,
        "checks": checks,
        "corruption_tests": tests,
        "recomputed": {"primary_endpoint": jac, "rule_flagged": ref["rule_flagged"], "verdict": verdict,
                       "discordant_90": extra["discordant_90"],
                       "all_peers_90": ref["all_peers"]["90"], "paper_excluded_90": ref["paper_noisy_excluded"]["90"]},
    }
    with open(out_path, "x") as f:
        json.dump(result, f, indent=1)
        f.write("\n")
    print(json.dumps({"passed": passed, "jaccard": jac, "failed_checks": [c["name"] for c in checks if not c["ok"]],
                      "not_rejected": [t["name"] for t in tests if not t["rejected"]]}))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
