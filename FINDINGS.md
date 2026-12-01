# Findings

Paper: "A First Look into Long-lived BGP Zombies" (IMC 2025). Question: the paper's zombie rate excludes three rrc25 peer routers chosen by inspection. Does a rule written down before the run pick the same three?

## Primary result

The sealed rule flags a peer when at least 4.5% of the beacon announcements it received are still announced 90 minutes after withdrawal and it holds at least 3 such announcements. On the evaluation cohort (rrc25, 2024-06-07 to 2024-06-09, 288 of 288 announcements seen, 55 peers that received at least one), it flagged exactly 3 of 55 peers: 176.119.234.201, 2001:678:3f4:5::1 and 2a0c:9a40:1031::504. These are the paper's three routers. Jaccard index 1.0 against the paper's list, so the verdict under the sealed analysis plan is supported. Label: actual local execution.

## Control beside it

The control is the paper's hand-picked list, run on the same cohort with the same detection code. Rule-excluded and list-excluded outbreak counts are equal at all 10 thresholds from 90 to 180 minutes: 3 of 288 each, a difference of 0 against a margin of 1.

Reference with no exclusion: 32 of 288 announcements (11.1%) are outbreaks at 90 minutes and 26 of 288 (9.0%) at 180 minutes, against 3 of 288 (1.0%) with either exclusion. 29 of 288 announcements are outbreaks with all peers and not with the list excluded, above the sealed floor of 10, so the ordering is shown on this cohort.

Mechanism check: the stuck announcements of each flagged peer span 3 of 3 days and 16, 16 and 13 distinct UTC hours (floor: 3 days and 6 hours). This fits a persistent fault per router, not one event.

Per-peer 90-minute rates: 29 of 286 (10.1%), 29 of 286 (10.1%) and 20 of 288 (6.9%) for the three flagged routers, beside the paper's Table 5 values for the same routers of 9.91%, 9.91% and 7% at 1.5 hours (9.06%, 9.06% and 6.88% at 3 hours). The highest unflagged peer, 2a06:1280:ae02::1, had 2 of 288 (0.7%).

## Checks

- A validator written separately from PROTOCOL.md recomputed all 9 summary fields from the 4 raw JSONL files (178,420 rows) and matched every one. It rejected 9 of 9 planted corruptions. Label: separately implemented local validation.
- A clean rerun of the analysis from the same raw files gave a byte-identical summary.json. Unit tests: 9 of 9 pass. Label: clean rerun.

## What failed

- Streaming RIS files through the parser by URL lost records without an error: 255 of 548 beacon elements in one file were kept. The fetcher now downloads each file in full and checks its length, gzip stream and sha256. The failed output is kept in results/failed-attempt-1-streamed/.
- The development slice (2024-06-05, 4 announcements) had 0 of 4 outbreaks at every threshold, so it could not show the paper's ordering before the seal.
- The first design (5% rule, 96 announcements) failed the power check: P(missing at least one named router) was 0.262. It was changed to 4.5% and 288 announcements (0.033) before the seal.

## Limits

- One collector over 3 days, not all RIS collectors over 18 days. The excluded rate here, 1.0% at 90 minutes, does not match the paper's 6.6% in Fig. 2. This is a difference in setup (one collector sees fewer peers), not a test of the paper's figure.
- The detection rule is reimplemented from the paper text. No author code or outputs exist to compare with.
- RIS STATE messages are not used, so session resets are not treated as withdrawals. This can add stuck routes compared with the paper.
- Announcements cluster in 3 days, and two of the named routers share AS211380 or AS211509 (PROTOCOL.md). No p-value is computed.
- The 4.5% threshold was set using the paper's Table 5 rates, so the rule is informed by the list it recovers. A cohort from another month or collector is the test that would remove this.

## Unrun

- Re-fetch of the 903 RIS files for a fresh reproduction (about 22 minutes); exact command in results/rerun.json "unrun".
- Per-peer 180-minute rates: the sealed analyze.py does not write them, and adding them now would be post hoc.
- Fig. 2 at paper scale (all RIS collectors, 18 days), the Fig. 3 lifespan study, the full-day development slice and a literature search for prior automated noisy-peer rules. Commands are in PROTOCOL.md under Unrun.
