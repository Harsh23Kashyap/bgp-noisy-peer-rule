# Environment

Fresh machine (macOS arm64 or Linux x86_64, Python 3.11 to 3.13, uv installed):

```
cd environment
uv sync --frozen
.venv/bin/python -m pytest -q ../tests
```

`uv sync --frozen` installs exactly the versions in uv.lock (pybgpkit-parser 0.25.0, pytest 8.3.4 and their dependencies).

Network: the fetcher downloads public RIPE RIS archive files from https://data.ris.ripe.net/ into the shared cache (default <workspace>/cache/ris, override with RIS_CACHE). Nothing is sent anywhere else. No credentials are needed.

Development slice (baseline):

```
.venv/bin/python ../scripts/fetch_slice.py rrc25 2024-06-05 12:00 16:00 ../results/baseline/rrc25-20240605-1200-1600.jsonl 8
.venv/bin/python ../scripts/analyze.py ../results/baseline/summary.json 2024-06-05 1 12:00,12:15,12:30,12:45 ../results/baseline/rrc25-20240605-1200-1600.jsonl
```

The sealed extension is scripts/run_extension.py; it checks results/freeze.json first.
