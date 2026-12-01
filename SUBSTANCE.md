# Substance

## What an expert learns

On rrc25 over 288 beacon announcements, a per-peer rule fixed before the run (90-minute stuck rate at least 4.5%, at least 3 stuck) flags exactly the paper's three hand-picked noisy routers and gives the same excluded outbreak count, 3 of 288, at every threshold from 90 to 180 minutes.

## Strongest objection

The 4.5% threshold was chosen with the paper's Table 5 rates in view, and the cohort is one collector over 3 days, so the rule may be tuned to the routers it recovers; the test that would settle this is the same sealed rule on another month or collector, which was not run.

## Auditor verdict

Accept. The primary result traces to results/extension/summary.json and was recomputed by the separate validator (9 of 9 fields equal; 9 of 9 planted corruptions rejected) and by a clean analysis rerun (byte-identical summary). One secondary claim was wrong and is now corrected: C9 set the paper's Table 5 value 9.06% beside 90-minute rates, but in the paper 9.06% is the 3-hour value; the 1.5-hour values are 9.91%, 9.91% and 7% for the same three routers. The strongest objection above stands and keeps the result at one collector over 3 days. (Auditor, 2026-12-01)
