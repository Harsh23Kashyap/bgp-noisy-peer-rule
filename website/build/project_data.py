"""Write public/data.json from validated results only. Fails if a validation did not pass or its input hash changed."""
import hashlib
import json
import os

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data.json")
SUMMARY = "results/extension/summary.json"
# Routers shown in the bench: the three the rule flagged and the highest unflagged peer (C4, C9, C10).
ROUTERS = ["176.119.234.201", "2001:678:3f4:5::1", "2a0c:9a40:1031::504", "2a06:1280:ae02::1"]
# The paper's hand-picked list (paper Section 5, PROTOCOL.md Hypothesis).
PAPER_LIST = ["2a0c:9a40:1031::504", "2001:678:3f4:5::1", "176.119.234.201"]
RULE = {"min_rate_pct": 4.5, "min_stuck": 3, "threshold_min": 90}
# Paper Table 5, per router, at 1.5 hours ("90") and 3 hours ("180") after withdrawal (C9; checked in the PDF in AUDIT.md).
TABLE5 = {
    "176.119.234.201": {"90": "9.91", "180": "9.06"},
    "2001:678:3f4:5::1": {"90": "9.91", "180": "9.06"},
    "2a0c:9a40:1031::504": {"90": "7", "180": "6.88"},
}


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def load(rel):
    return json.load(open(os.path.join(PKG, rel)))


def project():
    validations = [f for f in os.listdir(os.path.join(PKG, "results")) if f.endswith("-validation.json")]
    assert validations, "no validation results"
    for name in validations:
        rec = load(os.path.join("results", name))
        assert rec["passed"] is True, f"{name} did not pass"
        for rel, digest in rec["inputs"].items():
            assert sha256(os.path.join(PKG, rel)) == digest, f"{rel} changed after {name}"
    claims = {c["id"]: c for c in load("claims.json")["claims"]}
    s = load(SUMMARY)
    routers = []
    for ip in ROUTERS:
        stuck, received = s["per_peer_90min"][ip]
        spread = s["stuck_spread_90min"].get(ip)
        routers.append({
            "peer": ip,
            "stuck": stuck,
            "received": received,
            "rate_pct": round(100 * stuck / received, 1),
            "flagged": ip in s["rule_flagged"],
            "on_paper_list": ip in PAPER_LIST,
            "days": spread["days"] if spread else None,
            "hours": spread["hours"] if spread else None,
            "paper_table5_pct": TABLE5.get(ip),
            "claim": "C9" if spread else "C10",
        })
    outbreaks = {}
    for key in ("all_peers", "paper_noisy_excluded", "rule_excluded"):
        outbreaks[key] = {t: s[key][t] for t in ("90", "180")}
    data = {
        "schema": 1,
        "package_version": "1.0.0",
        "claims": [{k: c[k] for k in ("id", "text", "display_values", "label")} for c in claims.values()],
        "setting": {"collector": "rrc25", "days": ["2024-06-07", "2024-06-08", "2024-06-09"], "announcements": s["announcements"],
                    "announcements_seen": s["announcements_seen"], "peers": s["peers"]},
        "rule": RULE,
        "routers": routers,
        "outbreaks": outbreaks,
        "paper_table5_pct": TABLE5,
        "summary_sha256": sha256(os.path.join(PKG, SUMMARY)),
    }
    body = json.dumps(data, sort_keys=True)
    data["data_sha256"] = hashlib.sha256(body.encode()).hexdigest()
    return data


def main():
    data = project()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1)
    print("wrote", os.path.relpath(OUT, PKG))


if __name__ == "__main__":
    main()
