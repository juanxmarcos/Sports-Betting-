"""The database is stored compressed in git (owner fix 2026-11-30).

data/sbi.sqlite grew past GitHub's 100 MB file limit, so every daily run failed to push from
29 Nov 2026. Nothing is deleted: the full database is kept as data/sbi.sqlite.gz (about 11 MB)
and unpacked before use. data/sbi.sqlite itself is ignored by git.
"""
from __future__ import annotations

import gzip
import shutil
import sqlite3
from pathlib import Path

from . import config


def packed(path: Path | str | None = None) -> Path:
    path = Path(path or config.DB_PATH)
    return path.with_name(path.name + ".gz")


def unpack(path: Path | str | None = None) -> bool:
    """Unpack the committed database when the working copy is missing or older than the packed
    file (e.g. after a fresh checkout or a pull). Returns True when it unpacked."""
    path = Path(path or config.DB_PATH)
    gz = packed(path)
    if not gz.exists() or (path.exists() and path.stat().st_mtime >= gz.stat().st_mtime):
        return False
    tmp = path.with_name(path.name + ".unpacking")
    with gzip.open(gz, "rb") as src, open(tmp, "wb") as dst:
        shutil.copyfileobj(src, dst, 1 << 20)
    tmp.replace(path)
    return True


def pack(path: Path | str | None = None) -> Path:
    """Checkpoint the database and write the packed copy for git (deterministic: no timestamp)."""
    path = Path(path or config.DB_PATH)
    con = sqlite3.connect(path)
    con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    con.close()
    gz = packed(path)
    tmp = gz.with_name(gz.name + ".tmp")
    with open(path, "rb") as src, open(tmp, "wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw,
                                                                          compresslevel=9, mtime=0) as dst:
        shutil.copyfileobj(src, dst, 1 << 20)
    tmp.replace(gz)
    # Keep the working copy "not older" than the packed file so it is not unpacked over itself.
    path.touch()
    return gz
