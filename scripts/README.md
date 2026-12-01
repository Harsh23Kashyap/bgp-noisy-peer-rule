# scripts

- fetch_slice.py: downloads RIS update files in full, checks length, gzip and sha256, writes beacon rows as JSONL.
- analyze.py: builds summary.json from JSONL files (rule, paper list, all peers).
- run_extension.py: the sealed extension run; checks results/freeze.json first and refuses to overwrite results.
- power_check.py: the pre-seal power check behind results/power-check.json.

All four are sealed in results/freeze.json.
