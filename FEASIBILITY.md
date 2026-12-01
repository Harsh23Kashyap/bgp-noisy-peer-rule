# Feasibility

## Tools

- Python 3.13.14 (picked by uv 0.11.31, Homebrew build), virtual environment at environment/.venv.
- pybgpkit-parser 0.25.0 (MIT), cp39-abi3 macOS arm64 wheel, sha256 6eed7068ac90dfe0fcbf9e549f773f0475c123d2e484e139e6bcde44523e2fc6 (from uv.lock).
- pytest 8.3.4 for the tests.
- Lockfile: environment/uv.lock, sha256 2d5af59fafbe474a6084fed71e3261efafaa85aa9eb2000e9e9ff301bbffe2a7.

## Install commands actually used

```
cd environment
uv lock
uv sync
```

## Inputs

- RIPE RIS raw update files, https://data.ris.ripe.net/<collector>/<YYYY.MM>/updates.<YYYYMMDD.HHMM>.gz. Archived files do not change; each file's sha256 is written to the fetch progress log when it is parsed.
- Stage 3 file: rrc25 updates.20240605.1200.gz, 6,294,901 bytes, sha256 4232c45c64c87d748bc10754fa1d1ff49b86538bb0befb0257632b16fe012933.
- RIS data terms of use were not read; open question carried from stage 3.

## Preflight results

- Local parse of the cached rrc25 12:00 file: 548 beacon elements (494 announcements, 54 withdrawals).
- Streaming parse straight from the URL (Parser(url=https://...)) returned 255 elements for the same file, with no error. Records were lost silently. The first baseline fetch used streaming and was stopped after 13 of 48 files; it is kept in results/failed-attempt-1-streamed/ and is not used. The fetcher now downloads each file in full, checks Content-Length, reads the gzip end to end, and parses the local copy.
- Streamed timing for one small file: 20.3 s (4 elements). Local parse of a full file: 3.7 s (stage 3).
- Tests: 8 of 8 pass (environment/.venv/bin/python -m pytest -q tests).

## Fit

- Development slice: 48 rrc25 files, about 300 MB in cache/ris/rrc25.
- Evaluation cohort: 3 days plus 3.25 hours of rrc25 files, 903 files, roughly 5.4 GB if kept, so the runner deletes each file after parsing (RIS_DELETE_AFTER=1) and keeps its sha256. Run time is not measured; at 8 parallel downloads it depends on the RIS server, estimated 30 to 90 minutes.
