import datetime as dt
import json
import os
import subprocess
import sys

import pytest

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path[:0] = [os.path.join(PKG, "src"), os.path.join(PKG, "scripts")]
import analyze  # noqa: E402
import zombies  # noqa: E402

DAY = dt.date(2024, 6, 5)
A = zombies.announcement_time("2a0d:3dc1:1200::/48", DAY)
W = A + zombies.ANNOUNCE_TO_WITHDRAW_S


def test_announcement_time_decodes_hhmm():
    assert dt.datetime.fromtimestamp(A, dt.timezone.utc).strftime("%H:%M") == "12:00"
    assert zombies.announcement_time("2a0d:3dc1::/48", DAY) == dt.datetime(2024, 6, 5, tzinfo=dt.timezone.utc).timestamp()
    assert zombies.announcement_time("2a0d:3dc1:1201::/48", DAY) is None
    assert zombies.announcement_time("2a0d:3dc1:1200::/64", DAY) is None


def test_stuck_uses_last_update_before_cutoff():
    recs = [(A + 5, "p1", "A"), (W + 30, "p1", "W"),
            (A + 5, "p2", "A"),
            (A + 5, "p3", "A"), (W + 30, "p3", "W"), (W + 100 * 60, "p3", "A")]
    assert zombies.stuck_peers(recs, A, 90) == {"p2"}
    assert zombies.stuck_peers(recs, A, 110) == {"p2", "p3"}


def test_records_before_announcement_ignored():
    assert zombies.stuck_peers([(A - 10, "p1", "A")], A, 90) == set()


def test_exclusion_lowers_curve_and_ordering_holds():
    noisy = next(iter(zombies.NOISY_PEERS))
    cohort = {"x": (A, [(A + 1, noisy, "A")]), "y": (A, [(A + 1, "p", "A"), (W + 1, "p", "W")])}
    all_c = zombies.outbreak_curve(cohort)
    ex_c = zombies.outbreak_curve(cohort, zombies.NOISY_PEERS)
    assert all_c[90] == (1, 2) and ex_c[90] == (0, 2)
    assert all(all_c[t][0] >= ex_c[t][0] for t in zombies.THRESHOLDS_MIN)


def test_flag_rule():
    assert zombies.flag_noisy({"a": (14, 288), "b": (12, 288), "c": (3, 288), "d": (2, 10)}) == {"a"}


def test_build_cohort_assigns_windows_per_day():
    day2 = zombies.announcement_time("2a0d:3dc1:1200::/48", DAY + dt.timedelta(days=1))
    rows = [{"ts": A + 1, "peer": "p", "type": "A", "prefix": "2a0d:3dc1:1200::/48"},
            {"ts": day2 + 1, "peer": "p", "type": "A", "prefix": "2a0d:3dc1:1200::/48"},
            {"ts": A + 5 * 3600, "peer": "p", "type": "A", "prefix": "2a0d:3dc1:1200::/48"}]
    c = analyze.build_cohort(rows, DAY, 2, ["12:00"])
    assert [len(v[1]) for v in c.values()] == [1, 1]


def test_runner_refuses_without_valid_seal_or_with_existing_results(tmp_path):
    import run_extension
    calls = []
    run_extension.integrity.check_seal = lambda pkg: ["changed: PROTOCOL.md"]
    with pytest.raises(SystemExit, match="seal check failed"):
        run_extension.preflight()
    run_extension.integrity.check_seal = lambda pkg: calls.append(pkg) or []
    run_extension.OUT = str(tmp_path)
    with pytest.raises(SystemExit, match="never overwritten"):
        run_extension.preflight()


def test_analyze_refuses_overwrite(tmp_path):
    out = tmp_path / "s.json"
    out.write_text("{}")
    src = tmp_path / "in.jsonl"
    src.write_text(json.dumps({"ts": A + 1, "peer": "p", "type": "A", "prefix": "2a0d:3dc1:1200::/48"}) + "\n")
    r = subprocess.run([sys.executable, os.path.join(PKG, "scripts", "analyze.py"), str(out), "2024-06-05", "1",
                        "12:00", str(src)], capture_output=True, text=True)
    assert r.returncode != 0 and "FileExistsError" in r.stderr


def test_stuck_spread_counts_days_and_hours():
    day2 = DAY + dt.timedelta(days=1)
    a2 = zombies.announcement_time("2a0d:3dc1:1200::/48", day2)
    cohort = {("2a0d:3dc1:1200::/48", DAY.isoformat()): (A, [(A + 1, "p", "A")]),
              ("2a0d:3dc1:1200::/48", day2.isoformat()): (a2, [(a2 + 1, "p", "A")])}
    assert analyze.stuck_spread(cohort, {"p", "q"}) == {"p": {"days": 2, "hours": 1}, "q": {"days": 0, "hours": 0}}
