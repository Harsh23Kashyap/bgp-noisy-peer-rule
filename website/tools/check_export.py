"""Check a router-verdict export against the saved data: provenance, counts, rule and verdict. Exit 1 on any problem."""
import json
import os
import sys

SITE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def main(path):
    exp = json.load(open(path))
    data_path = os.path.join(SITE, "dist", "data.json")
    if not os.path.exists(data_path):
        data_path = os.path.join(SITE, "public", "data.json")
    data = json.load(open(data_path))
    problems = []
    if exp.get("kind") != "router-verdict":
        problems.append("kind is not router-verdict")
    for key in ("package_version", "data_sha256"):
        if exp.get(key) != data.get(key):
            problems.append(f"{key} does not match the saved data")
    ids = {c["id"] for c in data["claims"]}
    if not exp.get("claim_ids") or not set(exp["claim_ids"]) <= ids:
        problems.append("claim_ids missing or not in the saved claims")
    if exp.get("rule") != data["rule"]:
        problems.append("rule differs from the sealed rule")
    routers = {r["peer"]: r for r in data["routers"]}
    rule = data["rule"]
    for side in ("router", "compared_with"):
        r = exp.get(side) or {}
        src = routers.get(r.get("peer"))
        if not src:
            problems.append(f"{side}: peer not in the saved data")
            continue
        for k in ("stuck", "received", "rate_pct"):
            if r.get(k) != src[k]:
                problems.append(f"{side}: {k} differs from the saved data")
        rate = round(100 * r["stuck"] / r["received"], 1)
        verdict = "flagged" if rate >= rule["min_rate_pct"] and r["stuck"] >= rule["min_stuck"] else "not flagged"
        if rate != r.get("rate_pct") or verdict != r.get("verdict"):
            problems.append(f"{side}: recomputed {rate}% {verdict}, file says {r.get('rate_pct')}% {r.get('verdict')}")
    if exp.get("router", {}).get("peer") == exp.get("compared_with", {}).get("peer"):
        problems.append("router compared with itself")
    for p in problems:
        print("FAIL", p)
    print("export check", "FAIL" if problems else "PASS", os.path.basename(path))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
