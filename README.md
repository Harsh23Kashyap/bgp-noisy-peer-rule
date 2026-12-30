# A stated rule for noisy RIS peers in long-lived BGP zombie measurement

**Website** [rrc25 router bench](https://harsh23kashyap.github.io/bgp-noisy-peer-rule/) · **Repository** [Harsh23Kashyap/bgp-noisy-peer-rule](https://github.com/Harsh23Kashyap/bgp-noisy-peer-rule)

An independent study of "A First Look into Long-lived BGP Zombies" (IMC 2025). The paper's zombie rate in Fig. 2 excludes three rrc25 peer routers that its authors picked by inspection. This project asks whether a rule written down before the run picks the same three.

## Finding

The sealed rule flags a peer when at least 4.5% of the beacon announcements it received are still announced 90 minutes after withdrawal and it holds at least 3 such announcements. On RIPE RIS rrc25 from 2024-06-07 to 2024-06-09 (288 of 288 beacon announcements seen, 55 peers that received at least one), it flagged 3 of 55 peers: 176.119.234.201, 2001:678:3f4:5::1 and 2a0c:9a40:1031::504. These are the paper's three routers (Jaccard 1.0). Label: actual local execution.

For the same-cohort control, I ran the paper's hand-picked list with the same code. Rule-excluded and list-excluded outbreak counts are equal at all 10 thresholds from 90 to 180 minutes, 3 of 288 each. With no exclusion, 32 of 288 announcements are outbreaks at 90 minutes and 26 of 288 at 180 minutes.

## What was reproduced, extended and applied

- Reproduced: the paper's detection rule (an announcement is a zombie outbreak if some peer still holds it a threshold after withdrawal), reimplemented from the paper text, since no author code exists. The level does not match Fig. 2: 1.0% excluded at 90 minutes here against 6.6% in the paper, a difference in setup (one collector over 3 days, not all collectors over 18 days).
- Extended and measured: a per-peer rule, fixed and sealed (results/freeze.json) before the evaluation cohort was fetched, compared against the paper's list.
- Application: the site in website/ lets a reader pick any of 4 rrc25 routers, see its 90-minute stuck rate against the rule line, and export a router-verdict file that website/tools/check_export.py checks against the saved data.

## Run it

```
cd environment && uv sync --frozen && cd ..
environment/.venv/bin/python -B -m pytest -q -p no:cacheprovider tests
python3 -B validate/validate_extension.py results/extension/summary.json "$(mktemp -d)/study-019-validation.json"
cd website && npm ci && npm run build && npm run check && npm run preview
```

The fetch and the full extension run download 903 RIS files (about 22 minutes); see PROTOCOL.md and results/rerun.json for the exact commands.

## Evidence labels

- actual local execution: the extension run (results/extension-run.json).
- separately implemented local validation: validate/validate_extension.py, which recomputed all 9 summary fields from 178,420 raw rows and rejected 9 of 9 planted corruptions.
- clean rerun: the analysis re-run from the same raw files gave a byte-identical summary.json (results/rerun.json). The download was not re-run, so no claim is labelled fresh reproduced.
- locally QA checked: the site passed 40 of 40 QA checks (qa/qa-report.json).

## Limits

- One collector over 3 days. The 4.5% threshold was set with the paper's Table 5 rates in view, so the rule is informed by the list it recovers; a cohort from another month or collector would test it, and that was not run.
- RIS STATE messages are not used, so session resets are not treated as withdrawals.
- Two of the three routers share an AS (PROTOCOL.md), and announcements cluster in 3 days. No p-value is computed.

## Licenses and credits

This repository is MIT licensed (LICENSE). Data and dependency licenses are listed in DATA_AND_LICENSES.md and THIRD_PARTY_NOTICES.md.

Built by Harsh Kashyap.
An independent study of "A First Look into Long-lived BGP Zombies"; not affiliated with or endorsed by its authors.
