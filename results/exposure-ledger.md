# Exposure ledger

Every look at data before the seal, in order. The evaluation cohort (PROTOCOL.md) must not appear here.

| Date | Data | Used for | Looked at outcome? |
|---|---|---|---|
| 2026-12-01 | rrc25 updates.20240605.1200.gz (cached, stage 3) | parser timing, beacon prefix check | element counts only |
| 2026-12-01 | rrc25 updates.20240605.1205.gz (streamed) | streaming parser test, 4 elements, 20.3 s | element fields only |
| 2026-12-01 | rrc25 2024-06-05 12:00 to 15:55, streamed (failed attempt 1, 13 of 48 files) | parser check; records lost | no outcome computed |
| 2026-12-01 | rrc25 2024-06-05 12:00 to 15:55, 48 files, 4 announcements | baseline (BASELINE_FIDELITY.md) | yes: 0 of 4 outbreaks; per-peer counts for 55 peers |
