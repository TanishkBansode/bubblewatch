from __future__ import annotations

from datetime import datetime, timezone

import pandas as pd

from .. import config, storage


def run() -> int:
    """
    Reconcile manual quarterly CapEx overrides with automated SEC EDGAR XBRL fundamentals.
    Manual CSV entries act as historical anchors/fallback and fill any unreported NVDA YoY quarters
    (e.g. when hyperscaler 10-Qs file earlier than NVDA's January-fiscal-year 10-Q).
    """
    today = datetime.now(timezone.utc).strftime(config.RUN_DATE_FMT)
    manual_df = pd.DataFrame()
    path = config.CAPEX_MANUAL_CSV
    if path.exists():
        try:
            manual_df = pd.read_csv(path)
            manual_df["period"] = manual_df["period"].astype(str).str.strip()
            for col in ["hyperscaler_capex_usd_b", "nvda_rev_yoy_pct"]:
                if col in manual_df.columns:
                    manual_df[col] = pd.to_numeric(manual_df[col], errors="coerce")
            manual_df = manual_df.dropna(subset=["hyperscaler_capex_usd_b", "nvda_rev_yoy_pct"], how="all")
        except Exception as exc:
            storage.log_run("capex", "error", detail=str(exc)[:200])
            manual_df = pd.DataFrame()

    sec_df = storage.read_table("sec_fundamentals")
    if (sec_df is None or sec_df.empty) and manual_df.empty:
        storage.log_run("capex", "skipped", detail="no manual or SEC fundamentals available")
        return 0

    if sec_df is not None and not sec_df.empty:
        merged = sec_df[["period", "hyperscaler_capex_usd_b", "nvda_rev_yoy_pct"]].copy()
        if not manual_df.empty:
            m_indexed = manual_df.set_index("period")
            merged = merged.set_index("period")
            # Preserve manual CSV values for periods present in manual CSV if SEC is NaN,
            # while letting SEC extend to newer quarters automatically.
            for p, row in m_indexed.iterrows():
                if p not in merged.index:
                    merged.loc[p, ["hyperscaler_capex_usd_b", "nvda_rev_yoy_pct"]] = [
                        row.get("hyperscaler_capex_usd_b"),
                        row.get("nvda_rev_yoy_pct"),
                    ]
                else:
                    if pd.isna(merged.loc[p, "nvda_rev_yoy_pct"]) and pd.notna(row.get("nvda_rev_yoy_pct")):
                        merged.loc[p, "nvda_rev_yoy_pct"] = row["nvda_rev_yoy_pct"]
            merged = merged.reset_index()
        df = merged.sort_values("period").reset_index(drop=True)
        src = "sec_edgar+manual"
    else:
        df = manual_df[["period", "hyperscaler_capex_usd_b", "nvda_rev_yoy_pct"]].copy()
        src = "manual"

    df["ingested_at"] = today
    df["source"] = src
    total = storage.write_table(df, "capex_quarterly", ["period"])
    storage.log_run("capex", "ok", rows=len(df), detail=f"total={total} latest_period={df['period'].max()} src={src}")
    return len(df)


if __name__ == "__main__":
    run()
