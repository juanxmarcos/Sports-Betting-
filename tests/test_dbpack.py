"""The database is committed compressed (2026-11-30: data/sbi.sqlite passed GitHub's 100 MB limit)."""
import os
import sqlite3
import subprocess
from pathlib import Path

from sbi import dbpack

ROOT = Path(__file__).resolve().parent.parent


def _db(path, rows):
    con = sqlite3.connect(path)
    con.execute("CREATE TABLE IF NOT EXISTS t(x)")
    con.executemany("INSERT INTO t VALUES (?)", [(r,) for r in rows])
    con.commit()
    con.close()


def test_pack_then_unpack_round_trips_and_is_deterministic(tmp_path):
    db = tmp_path / "sbi.sqlite"
    _db(db, range(1000))
    gz = dbpack.pack(db)
    first = gz.read_bytes()
    assert gz.name == "sbi.sqlite.gz" and dbpack.pack(db).read_bytes() == first      # no timestamp inside
    db.unlink()
    assert dbpack.unpack(db) is True
    assert sqlite3.connect(db).execute("SELECT COUNT(*) FROM t").fetchone()[0] == 1000


def test_unpack_leaves_a_newer_working_copy_alone(tmp_path):
    db = tmp_path / "sbi.sqlite"
    _db(db, [1])
    dbpack.pack(db)
    _db(db, [2])                                     # local work after packing
    os.utime(db, None)
    assert dbpack.unpack(db) is False
    assert sqlite3.connect(db).execute("SELECT COUNT(*) FROM t").fetchone()[0] == 2


def test_unpack_refreshes_an_older_working_copy(tmp_path):
    db = tmp_path / "sbi.sqlite"
    _db(db, [1, 2, 3])
    gz = dbpack.pack(db)
    _db(db, [4])
    t = gz.stat().st_mtime
    os.utime(db, (t - 100, t - 100))                 # e.g. a pull brought a newer packed file
    assert dbpack.unpack(db) is True
    assert sqlite3.connect(db).execute("SELECT COUNT(*) FROM t").fetchone()[0] == 3


def test_git_tracks_the_packed_database_not_the_raw_file():
    ignored = subprocess.run(["git", "check-ignore", "-q", "data/sbi.sqlite"], cwd=ROOT).returncode == 0
    assert ignored and (ROOT / "data" / "sbi.sqlite.gz").exists()
    wf = (ROOT / ".github" / "workflows" / "daily.yml").read_text()
    assert "python -m sbi pack-db" in wf and "git add data/sbi.sqlite.gz" in wf and "git add data/sbi.sqlite " not in wf


def test_workflow_warns_on_size_and_guards_odds_during_an_outage():
    wf = (ROOT / ".github" / "workflows" / "daily.yml").read_text()
    assert "Warn when the database file gets large" in wf and 'WARN_MB: "80"' in wf
    assert "label database-size" in wf
    guard = wf[wf.index("- name: Outage guard"):wf.index("- name: Daily pipeline")]
    # backups only: the primaries (47 10 / 47 22) and manual runs always fetch
    assert "github.event.schedule != '47 10 * * *'" in guard and "github.event.schedule != '47 22 * * *'" in guard
    assert "--label data-run-failed --state open" in guard and "pause_odds=true" in guard
    assert "steps.outage.outputs.pause_odds != 'true' && secrets.ODDS_API_KEY || ''" in wf


def test_daily_run_commits_the_stamped_index():
    """2026-12-04: the build stamps docs/index.html with ?v=<build id>, but the run never committed it,
    so the live stamp stayed the same since November and returning visitors could get cached code."""
    wf = (ROOT / ".github" / "workflows" / "daily.yml").read_text()
    add = next(line for line in wf.splitlines() if "git add data/sbi.sqlite.gz" in line)
    assert "docs/index.html" in add
