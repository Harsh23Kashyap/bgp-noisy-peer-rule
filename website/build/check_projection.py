"""Compare every field in dist/data.json back to claims.json and results/. Exit 1 on any difference."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from project_data import PKG, project  # noqa: E402

DIST = os.path.join(os.path.dirname(__file__), "..", "dist", "data.json")


def main():
    data = json.load(open(DIST))
    fresh = project()
    claims = {c["id"]: c for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    problems = []
    for c in data["claims"]:
        src = claims.get(c["id"])
        if not src:
            problems.append(f"claim {c['id']} not in claims.json")
        elif any(src[k] != c[k] for k in ("text", "display_values", "label")):
            problems.append(f"claim {c['id']} differs from claims.json")
    for key in ("setting", "rule", "routers", "outbreaks", "paper_table5_pct", "summary_sha256", "data_sha256"):
        if data.get(key) != fresh.get(key):
            problems.append(f"{key} differs from results/")
    shown = {v for c in claims.values() for v in c["display_values"]}
    for r in data["routers"]:
        for v in (f"{r['rate_pct']}%", str(r["stuck"]), str(r["received"])):
            if v not in shown:
                problems.append(f"router {r['peer']} value {v} is not a claim display value")
    for peer, cols in data["paper_table5_pct"].items():
        for v in cols.values():
            if f"{v}%" not in claims["C9"]["display_values"]:
                problems.append(f"Table 5 value {v}% for {peer} not in C9")
    for p in problems:
        print("FAIL", p)
    print("projection check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
