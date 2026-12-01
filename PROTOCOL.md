# Protocol: a stated rule for the noisy-peer exclusion in BGP zombie counts

## Status at registration

UNRUN; locally frozen. Registered 2026-12-01 before any look at the evaluation cohort. The only data seen before the seal is listed in results/exposure-ledger.md (rrc25, 2024-06-05, 12:00 to 16:00 UTC).

## Question

The paper's headline zombie rate (6.6% of beacon announcements at 90 minutes, Fig. 2) depends on excluding three rrc25 peer routers chosen by inspection. Does a per-peer rate rule written down in advance pick out the same three routers and give the same excluded curve?

## Hypothesis

Noisy peers are persistent per-router faults, so their per-announcement stuck rates (6.88% to 9.91% in Table 5) sit well above other peers (1.58% average reported for 2017 to 2018 RIS beacons). A rule that flags a peer when its 90-minute stuck rate is at least 4.5% and it holds at least 3 stuck announcements will flag exactly 2a0c:9a40:1031::504, 2001:678:3f4:5::1 and 176.119.234.201 on the evaluation cohort.

## Data

RIPE RIS raw update files, collector rrc25, https://data.ris.ripe.net/rrc25/2024.06/. Only elements inside 2a0d:3dc1::/32 are kept. Each file is downloaded in full, its Content-Length and gzip stream are checked, its sha256 is logged, and it is deleted after parsing.

## Evaluation cohort

Rule fixed now: every approach-1 announcement on rrc25 from 2024-06-07 00:00 to 2024-06-09 23:45 UTC, 96 per day, 288 in total, with update files from 2024-06-07 00:00 to 2024-06-10 03:15 UTC (so the last announcement is covered to withdrawal plus 180 minutes). No announcement is dropped after the run. The development slice (2024-06-05, 4 announcements) is not part of the cohort.

Size: 288 is the smallest whole number of days that clears the precision floor in results/power-check.json. With the 4.5% rule, P(missing at least one named peer) is 0.262 at 96 announcements, 0.084 at 192 and 0.033 at 288; the expected number of falsely flagged peers, assuming 120 other peers at 1.58%, is 2.21, 0.45 and 0.095. The first design (5% rule, 96 announcements) failed this check and was changed before the seal.

## Methods

src/zombies.py: per announcement, that prefix's updates from the announcement time to withdrawal plus 180 minutes, no earlier state. A peer is stuck at threshold t if its last update up to withdrawal plus t is an announcement. Per-peer rate at 90 minutes: stuck announcements divided by announcements the peer received. flag_noisy applies the rule above. scripts/analyze.py builds the cohort and writes results/extension/summary.json; scripts/run_extension.py runs the fetch and the analysis with receipts.

## Control

The paper's hand-picked list of the three rrc25 routers, applied to the same cohort and the same detection code. This is the strongest equally informed comparison: same data, same rule for stuck routes, only the exclusion set differs. The all-peers curve (no exclusion) is reported as the reference ordering.

## Primary endpoint

Exact agreement between the rule-flagged set and the paper's three routers. Numerical target: Jaccard index 1.0 (flagged set equals the list).

## Analysis plan

- Independent unit: the peer router for the primary endpoint; the announcement for the curves. Announcements cluster by day (3 clusters) and two named routers share AS211380 or AS211509; no p-value is computed, so clustering only enters the interpretation.
- Minimum detectable effect and sample size: the rule must separate a 7% peer from a 1.58% peer; at 288 announcements the miss probability is 0.033 and the expected false flags 0.095 (results/power-check.json).
- Discordant-pair floor: the all-peers versus paper-excluded ordering is called shown only if at least 10 of 288 announcements are outbreaks with all peers and not outbreaks with the list excluded, at 90 minutes.
- Equivalence margin for the curve: the rule-excluded and paper-excluded outbreak counts differ by at most 1 at every threshold 90, 100, ..., 180 minutes.
- Method: exact set comparison and count differences. The code is deterministic; there are no seeds.
- Supported: Jaccard 1.0. Partly supported: the sets differ by one peer and the curve is within the margin. Refuted: the sets differ by two or more peers, or the curve differs by more than 1 at any threshold.
- Inconclusive: fewer than 2 of the 3 named routers received at least 200 of the 288 announcements, or more than 2% of the 903 files fail to download after 3 attempts.

Mechanism check: each flagged peer's stuck announcements at 90 minutes span all 3 days and at least 6 distinct UTC hours (stuck_spread_90min in summary.json). A flagged peer with stuck routes on only one day or in fewer than 6 hours points to a single event, not a persistent fault, and is reported as such.

## Secondary measures

- Per-peer 90-minute and 180-minute rates of the three named routers, set beside Table 5 (9.91%, 9.06%, 7% at 1.5 hours).
- All-peers and excluded outbreak percentages at each threshold, set beside Fig. 2, with the note that one collector sees fewer peers than all RIS.
- Number of peers on rrc25 that received at least one beacon announcement.

## Costs

903 file downloads of about 6 MB each (about 5.4 GB transferred, deleted after parsing, peak disk under 100 MB of raw files plus the JSONL). Wall time not measured; estimated 30 to 90 minutes, run through prt heavy.

## Rerun tolerance

Deterministic. A rerun over files with the same sha256 values must give a byte-identical summary.json. Any difference is a defect to explain, not noise.

## Failure handling

The runner stops on the first failed day and keeps its receipt and progress log. A fix goes in AMENDMENT-1.md with a new run directory; results/extension/ is never overwritten. If a RIS file is missing from the archive, it is recorded and the announcements it covers stay in the cohort with whatever updates exist.

## Validation scope

The detection rule is reimplemented from the paper text; no author code or outputs exist to compare. Validation covers: 9 unit tests (decoding, last-update rule, window assignment, exclusion ordering, flag rule, spread, refusal to overwrite, seal check) and the 4-announcement development slice in BASELINE_FIDELITY.md, which ran end to end but had 0 of 4 outbreaks, so it did not show the paper's ordering; fidelity to Fig. 2 is unverified at registration. RIS STATE messages are not used, so session resets are not treated as withdrawals; this can add stuck routes relative to the paper.

## Unrun

- The extension itself: cd <workspace>/toolkit && python3 -m prt heavy -- ./environment/.venv/bin/python ./scripts/run_extension.py
- Fig. 2 at paper scale (all RIS collectors, 18 days) and the Fig. 3 lifespan study: out of budget.
- A literature search for prior automated noisy-peer rules (quick depth).
- A larger development slice that could show the Fig. 2 ordering before the extension (all 96 announcements of 2024-06-05 on rrc25; two fetches, then one analysis):
  - cd <workspace>/toolkit && python3 -m prt heavy -- ./environment/.venv/bin/python ./scripts/fetch_slice.py rrc25 2024-06-05 00:00 00:00 ./results/dev-day/a.jsonl 8
  - same command with arguments rrc25 2024-06-06 00:00 03:15 .../results/dev-day/b.jsonl 8
  - ./environment/.venv/bin/python ./scripts/analyze.py results/dev-day/summary.json 2024-06-05 1 all results/dev-day/a.jsonl results/dev-day/b.jsonl
  (create results/dev-day/ first; the fetcher opens outputs in exclusive mode)
