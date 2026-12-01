# Claims ledger: a stated rule for the noisy-peer exclusion in BGP zombie counts

Each sentence and number meant for the site or the email is listed below with its evidence label and evidence pointers. `claims.json` holds the same 16 claims in machine form. FINDINGS.md gives the context.

## How to read the ledger

- Label: one term of the package's evidence vocabulary. No claim is labelled fresh reproduced: the clean rerun covered the analysis from the same raw files, not a new download.
- Evidence: a file path, then `#/` and a JSON pointer, or `#` and a Markdown heading.
- Display values: the number strings a page may show for the claim, each present in the claim's text.
- C9 and C14 compare with the paper and appear only under methods and limits.

## Statements no page or email may make

- That the paper's Fig. 2 level is wrong or was reproduced. This study used one collector over 3 days (C14).
- That the rule is independent of the paper's list. Its threshold was informed by Table 5 (C15).
- That the results were reproduced from a fresh download (C12, C16).

## Claims

### C1 (locally frozen)

> The paper's zombie rate excludes three rrc25 peer routers chosen by inspection. Does a rule written down before the run pick the same three?

- Evidence: `PROTOCOL.md#Question`, `results/freeze.json`
- Display values: none
- Placement: site: first screen

### C2 (locally frozen)

> The sealed rule flags a peer when at least 4.5% of the beacon announcements it received are still announced 90 minutes after withdrawal and it holds at least 3 such announcements.

- Evidence: `PROTOCOL.md#Hypothesis`, `results/freeze.json`
- Display values: 4.5%, 90, 3
- Placement: site: methods and limits

### C3 (actual local execution)

> On rrc25 from 2024-06-07 to 2024-06-09, 288 of 288 beacon announcements were seen and 55 peers received at least one.

- Evidence: `results/extension/summary.json#/announcements`, `results/extension/summary.json#/announcements_seen`, `results/extension/summary.json#/peers`, `results/extension-run.json#/files_downloaded`
- Display values: 288, 55
- Placement: site: first screen

### C4 (actual local execution)

> The rule flagged exactly 3 of 55 peers, 176.119.234.201, 2001:678:3f4:5::1 and 2a0c:9a40:1031::504, which are the paper's three routers (Jaccard index 1.0).

- Evidence: `results/extension/summary.json#/rule_flagged`, `results/extension-run.json#/primary/jaccard`
- Display values: 3, 55, 1.0
- Placement: site: first screen, email

### C5 (actual local execution)

> Rule-excluded and list-excluded outbreak counts are equal at all 10 thresholds from 90 to 180 minutes: 3 of 288 each, a difference of 0 against a margin of 1.

- Evidence: `results/extension/summary.json#/rule_excluded`, `results/extension/summary.json#/paper_noisy_excluded`, `PROTOCOL.md#Analysis plan`
- Display values: 10, 90, 180, 3, 288, 0, 1
- Placement: site: first screen

### C6 (actual local execution)

> With no exclusion, 32 of 288 announcements (11.1%) are outbreaks at 90 minutes and 26 of 288 (9.0%) at 180 minutes, against 3 of 288 (1.0%) with either exclusion.

- Evidence: `results/extension/summary.json#/all_peers/90`, `results/extension/summary.json#/all_peers/180`, `results/extension/summary.json#/paper_noisy_excluded/90`
- Display values: 32, 288, 11.1%, 90, 26, 9.0%, 180, 3, 1.0%
- Placement: site: results

### C7 (separately implemented local validation)

> 29 of 288 announcements are outbreaks with all peers and not with the list excluded, above the sealed floor of 10.

- Evidence: `results/extension-validation.json#/checks/23/detail`, `PROTOCOL.md#Analysis plan`
- Display values: 29, 288, 10
- Placement: site: results

### C8 (actual local execution)

> The stuck announcements of each flagged peer span 3 of 3 days and 16, 16 and 13 distinct UTC hours.

- Evidence: `results/extension/summary.json#/stuck_spread_90min`
- Display values: 3, 16, 13
- Placement: site: results

### C9 (actual local execution)

> Per-peer 90-minute rates are 29 of 286 (10.1%), 29 of 286 (10.1%) and 20 of 288 (6.9%) for the three flagged routers, beside the paper's Table 5 values for the same routers of 9.91%, 9.91% and 7% at 1.5 hours (9.06%, 9.06% and 6.88% at 3 hours).

- Evidence: `results/extension/summary.json#/per_peer_90min/176.119.234.201`, `results/extension/summary.json#/per_peer_90min/2001:678:3f4:5::1`, `results/extension/summary.json#/per_peer_90min/2a0c:9a40:1031::504`, `PROTOCOL.md#Secondary measures`
- Display values: 90, 29, 286, 10.1%, 20, 288, 6.9%, 9.91%, 9.06%, 7%, 6.88%
- Placement: site: methods and limits

### C10 (actual local execution)

> The highest unflagged peer, 2a06:1280:ae02::1, had 2 of 288 (0.7%).

- Evidence: `results/extension/summary.json#/per_peer_90min/2a06:1280:ae02::1`
- Display values: 2, 288, 0.7%
- Placement: site: results

### C11 (separately implemented local validation)

> A validator written separately from the protocol recomputed all 9 summary fields from 178,420 raw rows, matched every one and rejected 9 of 9 planted corruptions.

- Evidence: `results/extension-validation.json#/checks/0`, `results/extension-validation.json#/corruption_tests`
- Display values: 9, 178,420
- Placement: site: methods and limits

### C12 (clean rerun)

> A clean rerun of the analysis from the same raw files gave a byte-identical summary, and 9 of 9 unit tests pass.

- Evidence: `results/rerun.json#/matched`, `results/rerun.json#/sha256`
- Display values: 9
- Placement: site: methods and limits

### C13 (actual local execution)

> Streaming RIS files by URL lost records without an error: 255 of 548 beacon elements in one file were kept, so the fetcher now downloads each file in full and checks it.

- Evidence: `FEASIBILITY.md`, `BASELINE_FIDELITY.md`
- Display values: 255, 548
- Placement: site: methods and limits

### C14 (actual local execution)

> The excluded rate here, 1.0% at 90 minutes on one collector over 3 days, does not match the paper's 6.6% over all RIS collectors in Fig. 2; this is a difference in setup, not a test of that figure.

- Evidence: `results/extension/summary.json#/paper_noisy_excluded/90`, `PROTOCOL.md#Question`
- Display values: 1.0%, 90, 3, 6.6%, 2
- Placement: site: methods and limits

### C15 (proposed)

> The 4.5% threshold was set using the paper's Table 5 rates, so the rule is informed by the list it recovers; a cohort from another month or collector is the test that would remove this.

- Evidence: `PROTOCOL.md#Hypothesis`, `results/power-check.json`
- Display values: 4.5%, 5
- Placement: site: methods and limits

### C16 (unrun)

> Not run: a fresh re-fetch of the 903 RIS files, per-peer 180-minute rates, and Fig. 2 at paper scale over all RIS collectors and 18 days.

- Evidence: `results/rerun.json#/unrun`, `PROTOCOL.md#Unrun`
- Display values: 903, 180, 2, 18
- Placement: site: methods and limits
