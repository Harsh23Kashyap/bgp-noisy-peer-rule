# Baseline fidelity: Fig. 2 of "A First Look into Long-lived BGP Zombies" (IMC 2025)

Written on 2026-12-01 before the baseline ran. The Verdict section is filled after the run.

## Reported

Section 5, Fig. 2 (page 5): percentage of beacon announcements that lead to a zombie outbreak, against the threshold after withdrawal (90 to 180 minutes), over 18 days of RIPE RIS raw updates from all RIS peers (about 670 after exclusion).
- Noisy peers excluded: 6.6% (108 outbreaks) at 90 minutes, about 2% (34 outbreaks) at 180 minutes.
- All peers: more than 170 outbreaks at 180 minutes; read by eye from the figure, near 16% at 90 minutes and near 11% at 180 minutes.
- Ordering: the all-peers curve sits above the noisy-excluded curve at every threshold, and both fall from 90 to about 160 minutes.

The authors released no code, outputs or logs, so there is nothing to replay. This baseline is a fresh reimplementation of the rule on a development slice.

## Ours

- Development slice: collector rrc25 only, 4 approach-1 announcements on 2024-06-05 (12:00, 12:15, 12:30, 12:45 UTC), using the 48 update files from 12:00 to 15:55 UTC. This covers each announcement to its withdrawal plus 180 minutes.
- Parser: pybgpkit-parser 0.25.0, streamed from data.ris.ripe.net with filter prefix_sub 2a0d:3dc1::/32.
- Rule (src/zombies.py): per announcement, take that prefix's updates from the announcement time on with no earlier state; a peer is stuck at threshold t if its last update up to withdrawal plus t is an announcement; an announcement is an outbreak if at least one peer is stuck. Withdrawal time is announcement plus 15 minutes, from the prefix encoding.
- Differences from the paper: one collector instead of all RIS collectors; 4 announcements instead of about 1,700; RIS STATE messages (session resets) are not used because the parser elements expose only announcements and withdrawals; no aggregator de-duplication, which the paper applies to RIS beacons and which does not apply to the unique-per-day approach-1 prefixes inside one 4-hour window.

## Tolerance

Fixed before the run. With 4 announcements a percentage cannot be compared to 6.6% or 16%; one outbreak moves the rate by 25 points. The baseline passes if:
1. The all-peers outbreak count is at least the noisy-excluded count at every threshold (the paper's ordering).
2. At least one noisy rrc25 peer holds a stuck route at 90 minutes on at least 1 of the 4 announcements (the paper reports 7% to 9.9% per noisy peer, so P(none of 3 peers on 4 announcements) is roughly 0.93^4 times 0.91^4 times 0.90^4, about 0.21; a miss is possible and is reported as such, not as a failure of the rule).
3. Counts do not rise from 90 to 150 minutes (the paper's rise appears only after 160 minutes).
4. The parser reads all 48 files without error.
Absolute rates are not compared at this slice size.

## Verdict

Run 2026-12-01 (actual local execution). Fetch: 48 of 48 files, 0 failed, 9,996 beacon elements (9,003 announcements, 993 withdrawals) from 55 peers; the 12:00 file gave 548 elements and the same sha256 as the stage 3 copy (4232c45c...2933). Log, progress and summary in results/baseline/.

- Criterion 1 (ordering, all peers at least noisy-excluded): met, but only trivially: 0 of 4 announcements were outbreaks under either peer set at every threshold from 90 to 180 minutes.
- Criterion 2 (a noisy rrc25 peer stuck on at least 1 of 4 announcements): not met. All three named routers received the beacons (2a0c:9a40:1031::504 on 4 of 4, 2001:678:3f4:5::1 on 3 of 4, 176.119.234.201 on 3 of 4) and withdrew every one before 90 minutes. The pre-run estimate gave this miss about a 0.21 chance.
- Criterion 3 (no rise from 90 to 150 minutes): met (flat at 0).
- Criterion 4 (all files parsed): met after the fix below.

Decision: the pipeline runs end to end on real data and the parser now reads every element, but this slice does not show the paper's ordering, so fidelity to Fig. 2 is not demonstrated. It stays unverified until a larger slice or the evaluation cohort shows non-zero outbreaks. A larger development slice (for example all of 2024-06-05 on rrc25, 96 announcements) was not run in the time box; command in PROTOCOL.md under Unrun.

Failed attempt kept: results/failed-attempt-1-streamed/ parsed straight from the URL and lost records without an error (255 of 548 elements for the 12:00 file). It was stopped after 13 of 48 files and is not used.
