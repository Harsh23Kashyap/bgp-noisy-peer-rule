# Ideas

## Candidates

1. Data-driven noisy-peer rule. Flag a peer when its 90-minute stuck rate over the cohort is at least 4.5% with at least 3 stuck announcements, and test whether it recovers the paper's hand-picked rrc25 list. Mechanism: noisy peers are persistent per-router faults, so their per-announcement rates sit far above the rest (6.88% to 9.91% against a 1.58% average reported for other peers).
2. Resurrection-aware outbreak rule. Count a peer as stuck only if it never sent a withdrawal after the announcement, and test whether the Fig. 2 rise after 160 minutes disappears. Mechanism: the rise comes from routes withdrawn before 150 minutes that came back near 170 minutes along subpath 4637 1299 25091 8298 210312. Risk: those events may not occur in a short cohort, which would leave the result inconclusive.
3. Session-reset sensitivity. Rebuild the curve treating a peer session reset as a withdrawal of every route and measure how many outbreaks it removes. Blocked here: pybgpkit-parser elements expose announcements and withdrawals only, not STATE messages.

## Novelty check

Not searched (quick depth). The closest paper met in the reading is the prior RIS-beacon zombie study the paper replicates in Section 3 (Fontugne et al., cited as [4]), which also excluded a noisy peer (AS16347 at rrc21) by inspection rather than by a stated rule. Candidate 1 may already exist in later work; that was not checked.

## Chosen hypothesis

Candidate 1. A peer-level rule fixed now (90-minute stuck rate at least 4.5% and at least 3 stuck announcements, over 288 approach-1 announcements on rrc25, 2024-06-07 to 2024-06-09) flags exactly the three routers the paper names (2a0c:9a40:1031::504, 2001:678:3f4:5::1, 176.119.234.201), and the rule-excluded outbreak curve equals the paper-list curve within one outbreak at every threshold from 90 to 180 minutes.

Outcomes that can be told apart:
- Supported: flagged set equals the three named peers.
- Partly supported: flagged set differs from the list by exactly one peer and the curve stays within one outbreak.
- Refuted: the flagged set differs by two or more peers, or the curve differs by more than one outbreak at any threshold.
- Inconclusive: fewer than 2 of the 3 named peers receive at least 200 of the 288 announcements, so their rates cannot be estimated.
