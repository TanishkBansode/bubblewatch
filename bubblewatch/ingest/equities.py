from __future__ import annotations

import logging
from datetime import datetime, timezone
from io import StringIO

import numpy as np
import pandas as pd

from .. import config, storage

logger = logging.getLogger("bubblewatch.ingest.equities")


def _validate_ohlcv(df: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    """Sanitize OHLCV frame and log extreme single-day anomalies."""
    if df.empty:
        return df, []

    out = df.copy()
    for col in ("open", "high", "low", "close", "adj_close", "volume"):
        if col in out.columns:
            out[col] = pd.to_numeric(out[col], errors="coerce")

    # Drop invalid/non-positive closes
    out = out[out["close"].notna() & (out["close"] > 0)].copy()
    if "adj_close" in out.columns:
        bad_adj = out["adj_close"].isna() | (out["adj_close"] <= 0)
        out.loc[bad_adj, "adj_close"] = out.loc[bad_adj, "close"]
    else:
        out["adj_close"] = out["close"]

    # Prefer total-return adjusted close as primary analytical series when available
    # while keeping raw close in `raw_close` for auditability.
    out["raw_close"] = out["close"]
    out["close"] = out["adj_close"]

    warnings_list: list[str] = []
    out = out.sort_values(["symbol", "date"]).reset_index(drop=True)
    for sym, grp in out.groupby("symbol", sort=False):
        rets = grp["close"].pct_change().abs() * 100.0
        spikes = grp.loc[rets > config.SANITY_PCT_LIMIT]
        if not spikes.empty:
            worst = float(rets.max())
            warnings_list.append(f"{sym}: {len(spikes)} move(s) > {config.SANITY_PCT_LIMIT:.0f}% (max {worst:.1f}%)")
    return out, warnings_list


def _fetch_yfinance(start_date: str) -> pd.DataFrame:
    import yfinance as yf

    raw = yf.download(
        config.ALL_TICKERS,
        start=start_date,
        interval="1d",
        group_by="ticker",
        threads=True,
        progress=False,
        auto_adjust=False,
    )
    frames = []
    is_multi = isinstance(raw.columns, pd.MultiIndex)
    for symbol in config.ALL_TICKERS:
        try:
            sub = raw[symbol] if is_multi else raw
        except KeyError:
            continue
        if sub is None or sub.empty or "Close" not in sub.columns:
            continue
        sub = sub.dropna(subset=["Close"])
        if sub.empty:
            continue
        idx = pd.to_datetime(sub.index)
        frames.append(
            pd.DataFrame(
                {
                    "date": idx.strftime(config.RUN_DATE_FMT),
                    "symbol": symbol,
                    "open": pd.to_numeric(sub.get("Open"), errors="coerce").to_numpy(),
                    "high": pd.to_numeric(sub.get("High"), errors="coerce").to_numpy(),
                    "low": pd.to_numeric(sub.get("Low"), errors="coerce").to_numpy(),
                    "close": pd.to_numeric(sub["Close"], errors="coerce").to_numpy(),
                    "adj_close": pd.to_numeric(sub.get("Adj Close", sub["Close"]), errors="coerce").to_numpy(),
                    "volume": pd.to_numeric(sub.get("Volume"), errors="coerce").to_numpy(),
                }
            )
        )
    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True)


def _stooq_symbol(symbol: str) -> str | None:
    s = symbol.lower()
    if s.startswith("^"):
        mapping = {"^sox": "^sox", "^vix": "^vix", "^tnx": "10usy.b"}
        return mapping.get(symbol)
    if s == "btc-usd":
        return "btcusd"
    if "." not in s:
        return f"{s}.us"
    return s


def _fetch_stooq(symbols: list[str], start_date: str) -> pd.DataFrame:
    import requests

    frames = []
    for symbol in symbols:
        ss = _stooq_symbol(symbol)
        if ss is None:
            continue
        url = f"https://stooq.com/q/d/l/?s={ss}&i=d"
        try:
            resp = requests.get(url, timeout=30)
            resp.raise_for_status()
            df = pd.read_csv(StringIO(resp.text))
        except Exception:
            continue
        if df.empty or "Close" not in df.columns:
            continue
        df = df.rename(columns={"Date": "date", "Open": "open", "High": "high", "Low": "low", "Close": "close", "Volume": "volume"})
        df["date"] = pd.to_datetime(df["date"], errors="coerce").dt.strftime(config.RUN_DATE_FMT)
        df = df.dropna(subset=["date"])
        df = df[df["date"] >= start_date]
        if df.empty:
            continue
        frames.append(
            pd.DataFrame(
                {
                    "date": df["date"],
                    "symbol": symbol,
                    "open": pd.to_numeric(df.get("open"), errors="coerce"),
                    "high": pd.to_numeric(df.get("high"), errors="coerce"),
                    "low": pd.to_numeric(df.get("low"), errors="coerce"),
                    "close": pd.to_numeric(df["close"], errors="coerce"),
                    "adj_close": pd.to_numeric(df["close"], errors="coerce"),
                    "volume": pd.to_numeric(df.get("volume"), errors="coerce"),
                }
            )
        )
    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True)


def _determine_start_date(lake: pd.DataFrame | None) -> str:
    """Backfill full 2020+ OHLCV history if missing tickers, missing OHLCV cols, or short history."""
    if lake is None or lake.empty:
        return config.MARKET_START
    needed_cols = {"open", "high", "low", "adj_close", "volume"}
    if not needed_cols.issubset(set(lake.columns)):
        return config.MARKET_START
    if lake["adj_close"].isna().mean() > 0.25 or lake["volume"].isna().mean() > 0.25:
        return config.MARKET_START
    existing_syms = set(lake["symbol"].unique())
    if not set(config.ALL_TICKERS).issubset(existing_syms):
        return config.MARKET_START
    if str(lake["date"].min()) > "2021-01-15":
        return config.MARKET_START
    max_d = pd.Timestamp(lake["date"].max())
    return (max_d - pd.Timedelta(days=14)).strftime(config.RUN_DATE_FMT)


def run() -> int:
    today = datetime.now(timezone.utc).strftime(config.RUN_DATE_FMT)
    lake = storage.read_table("market_prices")
    known_dates = set(lake["date"].unique()) if lake is not None and not lake.empty else set()
    start_date = _determine_start_date(lake)

    data = _fetch_yfinance(start_date)
    source = "yfinance"
    missing = list(config.ALL_TICKERS)
    if data is not None and not data.empty:
        covered = set(data["symbol"].unique())
        missing = [s for s in config.ALL_TICKERS if s not in covered]

    fallback = _fetch_stooq(missing, start_date) if missing else pd.DataFrame()
    if not fallback.empty:
        data = pd.concat([data, fallback], ignore_index=True) if data is not None and not data.empty else fallback
        source += "+stooq"

    if data is None or data.empty:
        storage.log_run("equities", "failed")
        return 0

    data, sanity_notes = _validate_ohlcv(data)
    if data.empty:
        storage.log_run("equities", "failed", detail="all rows failed OHLCV sanity validation")
        return 0

    data["source"] = source
    data["ingested_at"] = today
    keys = ["symbol", "date"]
    total = storage.write_table(data, "market_prices", keys)
    new_days = len(set(data["date"]) - known_dates)
    warn_suffix = f" anomalies={len(sanity_notes)}" if sanity_notes else ""
    if sanity_notes:
        logger.info("Market sanity notices: %s", "; ".join(sanity_notes[:5]))
    storage.log_run(
        "equities",
        "ok",
        rows=len(data),
        detail=f"total={total} start={start_date} new_days={new_days} src={source}{warn_suffix}",
    )
    return new_days


if __name__ == "__main__":
    run()
