from __future__ import annotations

import hashlib
import json
import logging
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd

from . import config

logger = logging.getLogger("bubblewatch")


def configure_logging(level: int = logging.INFO) -> logging.Logger:
    """Configure structured console logging once for CLI and pipeline execution."""
    root = logging.getLogger("bubblewatch")
    if not root.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        root.addHandler(handler)
    root.setLevel(level)
    return root


def _path(name: str) -> Path:
    return config.LAKE_DIR / f"{name}.parquet"


def atomic_write_text(path: Path, text: str, encoding: str = "utf-8") -> Path:
    """Write text atomically using a temporary file in the same directory."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding=encoding) as fh:
            fh.write(text)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except Exception:
        tmp_path.unlink(missing_ok=True)
        raise
    return path


def write_table(df: pd.DataFrame, name: str, keys: list[str]) -> int:
    """Upsert and atomically persist a Parquet table partitioned logically by key columns."""
    config.LAKE_DIR.mkdir(parents=True, exist_ok=True)
    path = _path(name)
    out = df.copy()
    if path.exists():
        old = pd.read_parquet(path)
        # Align union of columns cleanly without pandas FutureWarning on all-NA concat
        for col in old.columns:
            if col not in out.columns:
                out[col] = pd.NA
        for col in out.columns:
            if col not in old.columns:
                old[col] = pd.NA
        frames = [f for f in (old, out) if not f.empty]
        if frames:
            out = pd.concat(frames, ignore_index=True)
        out = out.drop_duplicates(subset=keys, keep="last")
        out = out.sort_values(keys).reset_index(drop=True)
    else:
        if not out.empty and all(k in out.columns for k in keys):
            out = out.drop_duplicates(subset=keys, keep="last").sort_values(keys).reset_index(drop=True)

    fd, tmp_name = tempfile.mkstemp(prefix=f".{name}.", suffix=".parquet.tmp", dir=str(config.LAKE_DIR))
    os.close(fd)
    tmp_path = Path(tmp_name)
    try:
        out.to_parquet(tmp_path, index=False)
        os.replace(tmp_path, path)
    except Exception:
        tmp_path.unlink(missing_ok=True)
        raise
    return len(out)


def read_table(name: str) -> pd.DataFrame | None:
    path = _path(name)
    if not path.exists():
        return None
    return pd.read_parquet(path)


def sql(query: str) -> pd.DataFrame:
    """Execute SQL directly over the Parquet lake via an ephemeral in-memory DuckDB session."""
    import duckdb

    con = duckdb.connect(database=":memory:")
    try:
        if config.LAKE_DIR.exists():
            for pq in sorted(config.LAKE_DIR.glob("*.parquet")):
                view_name = pq.stem
                escaped = str(pq).replace("'", "''")
                con.execute(f"CREATE OR REPLACE VIEW {view_name} AS SELECT * FROM read_parquet('{escaped}')")
        return con.execute(query).fetchdf()
    finally:
        con.close()


def log_run(source: str, status: str, rows: int = 0, detail: str = "") -> None:
    config.LOGS_DIR.mkdir(parents=True, exist_ok=True)
    entry = {
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source": source,
        "status": status,
        "rows": rows,
        "detail": detail,
    }
    with open(config.LOGS_DIR / "runs.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")


def features_hash(payload: dict[str, Any]) -> str:
    blob = json.dumps(payload, sort_keys=True, default=str)
    return hashlib.md5(blob.encode()).hexdigest()[:12]


def append_ledger(record: dict[str, Any], dedupe_same_day: bool = True) -> bool:
    """Append a forecast record to the permanent JSONL ledger, optionally skipping identical same-day repeats."""
    config.LEDGER_PATH.parent.mkdir(parents=True, exist_ok=True)
    if dedupe_same_day and config.LEDGER_PATH.exists():
        lines = config.LEDGER_PATH.read_text(encoding="utf-8").strip().splitlines()
        if lines:
            try:
                last = json.loads(lines[-1])
                if (
                    last.get("run_date") == record.get("run_date")
                    and last.get("model_version") == record.get("model_version")
                    and last.get("features_hash") == record.get("features_hash")
                ):
                    return False
            except json.JSONDecodeError:
                pass
    with open(config.LEDGER_PATH, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, default=str) + "\n")
    return True
