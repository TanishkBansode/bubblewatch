from __future__ import annotations

import logging
import time
from datetime import datetime, timezone
from typing import Any

import pandas as pd
import requests

from .. import config, storage

logger = logging.getLogger("bubblewatch.ingest.sec_edgar")

# Priority-ordered US-GAAP XBRL tags per fundamental concept
CONCEPT_TAGS: dict[str, list[str]] = {
    "capex": [
        "PaymentsToAcquirePropertyPlantAndEquipment",
        "PaymentsToAcquireProductiveAssets",
    ],
    "ocf": [
        "NetCashProvidedByUsedInOperatingActivities",
        "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations",
    ],
    "revenue": [
        "RevenueFromContractWithCustomerExcludingAssessedTax",
        "Revenues",
        "SalesRevenueNet",
    ],
    "depreciation": [
        "DepreciationDepletionAndAmortization",
        "DepreciationAndAmortization",
        "Depreciation",
    ],
    "gross_profit": [
        "GrossProfit",
    ],
    "cost_of_revenue": [
        "CostOfRevenue",
        "CostOfGoodsAndServicesSold",
    ],
    "inventory": [
        "InventoryNet",
    ],
}


def _calendar_quarter(start: pd.Timestamp, end: pd.Timestamp) -> str:
    """Map a fiscal quarter [start, end] to its nearest calendar quarter YYYYQ# via period midpoint."""
    mid = start + (end - start) / 2
    q = (mid.month - 1) // 3 + 1
    return f"{mid.year}Q{q}"


def _extract_tag_records(us_gaap: dict[str, Any], tags: list[str], instant: bool = False) -> pd.DataFrame:
    """Extract US-GAAP USD records from the highest-coverage priority tag."""
    best_df = pd.DataFrame()
    for tag in tags:
        if tag not in us_gaap:
            continue
        units = us_gaap[tag].get("units", {}).get("USD", [])
        rows = []
        for item in units:
            if item.get("form") not in ("10-Q", "10-K"):
                continue
            if "end" not in item or "val" not in item:
                continue
            if not instant and "start" not in item:
                continue
            end_ts = pd.Timestamp(item["end"])
            if end_ts < pd.Timestamp("2019-01-01"):
                continue
            row: dict[str, Any] = {
                "end": end_ts,
                "val": float(item["val"]),
                "filed": str(item.get("filed", item["end"])),
                "form": str(item.get("form")),
                "fp": str(item.get("fp", "")),
                "tag": tag,
            }
            if not instant:
                start_ts = pd.Timestamp(item["start"])
                row["start"] = start_ts
                row["days"] = int((end_ts - start_ts).days)
            rows.append(row)
        if not rows:
            continue
        cand = pd.DataFrame(rows)
        # Pick the tag with more recent filings (and more records as tie-breaker)
        if best_df.empty or (cand["end"].max(), len(cand)) > (best_df["end"].max(), len(best_df)):
            best_df = cand
    return best_df


def deaccumulate_quarterly_flows(raw_df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert mixed 3M, 6M, 9M YTD 10-Q and 12M 10-K duration facts into discrete single quarters.

    Handles both calendar-year reporters (GOOGL, AMZN, META) and non-calendar fiscal years
    (MSFT June FY, NVDA January FY, ORCL May FY). Preserves exact `filed` date so downstream
    joins remain strictly point-in-time (zero look-ahead bias).
    """
    if raw_df.empty:
        return pd.DataFrame(columns=["period", "start", "end", "val", "filed", "derived"])

    df = raw_df.sort_values(["start", "end", "filed"]).copy()
    first_filed_map = df.groupby(["start", "end"])["filed"].min().to_dict()
    df = df.drop_duplicates(subset=["start", "end"], keep="last").copy()
    df["filed"] = [str(first_filed_map[(r["start"], r["end"])]) for _, r in df.iterrows()]

    # 1. Direct standalone quarters (70 to 105 days)
    q_mask = (df["days"] >= 70) & (df["days"] <= 105)
    discrete: dict[pd.Timestamp, dict[str, Any]] = {}
    for _, r in df[q_mask].iterrows():
        discrete[r["end"]] = {
            "start": r["start"],
            "end": r["end"],
            "val": float(r["val"]),
            "filed": r["filed"],
            "derived": False,
        }

    # 2. De-accumulate cumulative YTD intervals sharing the same fiscal-year start date
    for fy_start, grp in df.groupby("start", sort=True):
        # Gather cumulative anchors sorted by end date
        cum_6m = grp[(grp["days"] >= 165) & (grp["days"] <= 200)].sort_values("end")
        cum_9m = grp[(grp["days"] >= 255) & (grp["days"] <= 290)].sort_values("end")
        cum_fy = grp[(grp["days"] >= 345) & (grp["days"] <= 385)].sort_values("end")

        # Q1 lookup (starts at fy_start, ~90d)
        q1_rows = grp[(grp["days"] >= 70) & (grp["days"] <= 105)].sort_values("end")
        q1 = q1_rows.iloc[0] if not q1_rows.empty else None

        # Derive Q2 = 6M - Q1 if missing
        if not cum_6m.empty and q1 is not None:
            r6 = cum_6m.iloc[-1]
            if r6["end"] not in discrete and r6["end"] > q1["end"]:
                discrete[r6["end"]] = {
                    "start": q1["end"] + pd.Timedelta(days=1),
                    "end": r6["end"],
                    "val": float(r6["val"]) - float(q1["val"]),
                    "filed": max(str(r6["filed"]), str(q1["filed"])),
                    "derived": True,
                }

        # Derive Q3 = 9M - 6M if missing
        if not cum_9m.empty and not cum_6m.empty:
            r9 = cum_9m.iloc[-1]
            r6 = cum_6m.iloc[-1]
            if r9["end"] not in discrete and r9["end"] > r6["end"]:
                discrete[r9["end"]] = {
                    "start": r6["end"] + pd.Timedelta(days=1),
                    "end": r9["end"],
                    "val": float(r9["val"]) - float(r6["val"]),
                    "filed": max(str(r9["filed"]), str(r6["filed"])),
                    "derived": True,
                }

        # Derive Q4 = FY - 9M if missing (companies almost never report Q4 standalone in 10-K cash flows)
        if not cum_fy.empty and not cum_9m.empty:
            rfy = cum_fy.iloc[-1]
            r9 = cum_9m.iloc[-1]
            if rfy["end"] not in discrete and rfy["end"] > r9["end"]:
                discrete[rfy["end"]] = {
                    "start": r9["end"] + pd.Timedelta(days=1),
                    "end": rfy["end"],
                    "val": float(rfy["val"]) - float(r9["val"]),
                    "filed": max(str(rfy["filed"]), str(r9["filed"])),
                    "derived": True,
                }

    if not discrete:
        return pd.DataFrame(columns=["period", "start", "end", "val", "filed", "derived"])

    res = pd.DataFrame(list(discrete.values())).sort_values("end").reset_index(drop=True)
    res["period"] = [_calendar_quarter(r["start"], r["end"]) for _, r in res.iterrows()]
    # Keep latest end if duplicate calendar quarters occur
    res = res.drop_duplicates(subset=["period"], keep="last").sort_values("period").reset_index(drop=True)
    return res


def parse_company_facts(symbol: str, payload: dict[str, Any]) -> pd.DataFrame:
    """Parse discrete quarterly fundamentals from an SEC EDGAR CompanyFacts JSON payload."""
    us_gaap = payload.get("facts", {}).get("us-gaap", {})
    if not us_gaap:
        return pd.DataFrame()

    flow_concepts = ["capex", "ocf", "revenue", "depreciation", "gross_profit", "cost_of_revenue"]
    merged: pd.DataFrame | None = None

    for concept in flow_concepts:
        raw = _extract_tag_records(us_gaap, CONCEPT_TAGS[concept], instant=False)
        qdf = deaccumulate_quarterly_flows(raw)
        if qdf.empty:
            continue
        sub = qdf[["period", "end", "filed", "val"]].rename(
            columns={"val": f"{concept}_usd_b", "end": f"{concept}_end", "filed": f"{concept}_filed"}
        )
        sub[f"{concept}_usd_b"] = sub[f"{concept}_usd_b"] / 1e9
        if merged is None:
            merged = sub
        else:
            merged = pd.merge(merged, sub, on="period", how="outer")

    if merged is None or merged.empty:
        return pd.DataFrame()

    # Instant balance sheet item: inventory
    inv_raw = _extract_tag_records(us_gaap, CONCEPT_TAGS["inventory"], instant=True)
    if not inv_raw.empty:
        inv_raw = inv_raw.sort_values(["end", "filed"]).drop_duplicates(subset=["end"], keep="last").copy()
        # Infer period using 45 days before end as pseudo-midpoint inside the quarter
        inv_raw["period"] = [
            _calendar_quarter(r["end"] - pd.Timedelta(days=89), r["end"]) for _, r in inv_raw.iterrows()
        ]
        inv_sub = inv_raw.drop_duplicates(subset=["period"], keep="last")[["period", "val"]].rename(
            columns={"val": "inventory_usd_b"}
        )
        inv_sub["inventory_usd_b"] = inv_sub["inventory_usd_b"] / 1e9
        merged = pd.merge(merged, inv_sub, on="period", how="left")

    # Resolve canonical end_date and filed_date per quarter row
    end_cols = [c for c in merged.columns if c.endswith("_end")]
    filed_cols = [c for c in merged.columns if c.endswith("_filed")]
    merged["period_end"] = merged[end_cols].bfill(axis=1).iloc[:, 0].dt.strftime(config.RUN_DATE_FMT)
    merged["filed"] = merged[filed_cols].astype(str).replace("nan", "").max(axis=1)
    merged = merged.drop(columns=end_cols + filed_cols)
    merged["symbol"] = symbol

    # Ensure standard float columns exist
    for col in (
        "capex_usd_b", "ocf_usd_b", "revenue_usd_b",
        "depreciation_usd_b", "gross_profit_usd_b", "cost_of_revenue_usd_b", "inventory_usd_b",
    ):
        if col not in merged.columns:
            merged[col] = float("nan")

    merged["fcf_usd_b"] = merged["ocf_usd_b"] - merged["capex_usd_b"]
    return merged.sort_values("period").reset_index(drop=True)


def build_hyperscaler_panel(company_df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate core hyperscalers (MSFT+GOOGL+AMZN+META) + NVDA silicon cycle metrics per quarter."""
    if company_df.empty:
        return pd.DataFrame()

    hyper = company_df[company_df["symbol"].isin(["MSFT", "GOOGL", "AMZN", "META"])].copy()
    if hyper.empty:
        return pd.DataFrame()

    # Keep only quarters where all 4 core hyperscalers reported CapEx
    counts = hyper.groupby("period")["capex_usd_b"].count()
    complete_periods = counts[counts >= 4].index
    hyper = hyper[hyper["period"].isin(complete_periods)]

    agg = (
        hyper.groupby("period", as_index=False)
        .agg(
            hyperscaler_capex_usd_b=("capex_usd_b", "sum"),
            hyperscaler_ocf_usd_b=("ocf_usd_b", "sum"),
            hyperscaler_fcf_usd_b=("fcf_usd_b", "sum"),
            hyperscaler_rev_usd_b=("revenue_usd_b", "sum"),
            hyperscaler_depr_usd_b=("depreciation_usd_b", "sum"),
            asof_filed=("filed", "max"),
            period_end=("period_end", "max"),
        )
        .sort_values("period")
        .reset_index(drop=True)
    )

    agg["capex_to_ocf"] = agg["hyperscaler_capex_usd_b"] / agg["hyperscaler_ocf_usd_b"].replace(0.0, float("nan"))
    agg["capex_to_rev"] = agg["hyperscaler_capex_usd_b"] / agg["hyperscaler_rev_usd_b"].replace(0.0, float("nan"))
    agg["capex_to_depr"] = agg["hyperscaler_capex_usd_b"] / agg["hyperscaler_depr_usd_b"].replace(0.0, float("nan"))
    agg["capex_yoy_pct"] = (agg["hyperscaler_capex_usd_b"] / agg["hyperscaler_capex_usd_b"].shift(4) - 1.0) * 100.0

    # Join NVDA silicon cycle fundamentals
    nvda = company_df[company_df["symbol"] == "NVDA"].sort_values("period").copy()
    if not nvda.empty:
        nvda["nvda_rev_usd_b"] = nvda["revenue_usd_b"]
        nvda["nvda_rev_yoy_pct"] = (nvda["revenue_usd_b"] / nvda["revenue_usd_b"].shift(4) - 1.0) * 100.0
        nvda["nvda_gross_margin_pct"] = (nvda["gross_profit_usd_b"] / nvda["revenue_usd_b"].replace(0.0, float("nan"))) * 100.0
        nvda["nvda_dio_days"] = nvda["inventory_usd_b"] / (nvda["cost_of_revenue_usd_b"].replace(0.0, float("nan")) / 91.25)
        nvda = nvda.rename(columns={"filed": "nvda_filed"})
        agg = pd.merge(
            agg,
            nvda[["period", "nvda_rev_usd_b", "nvda_rev_yoy_pct", "nvda_gross_margin_pct", "nvda_dio_days", "nvda_filed"]],
            on="period",
            how="left",
        )
        agg["asof_filed"] = agg[["asof_filed", "nvda_filed"]].fillna("").max(axis=1)
        agg = agg.drop(columns=["nvda_filed"])

    return agg[agg["period"] >= "2020Q1"].reset_index(drop=True)


def run() -> int:
    today = datetime.now(timezone.utc).strftime(config.RUN_DATE_FMT)
    headers = {"User-Agent": config.SEC_USER_AGENT}
    frames = []
    errors = []

    for sym, meta in config.SEC_ENTITIES.items():
        cik = meta["cik"]
        url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"
        try:
            resp = requests.get(url, headers=headers, timeout=25)
            resp.raise_for_status()
            parsed = parse_company_facts(sym, resp.json())
            if not parsed.empty:
                frames.append(parsed)
        except Exception as exc:
            errors.append(f"{sym}:{type(exc).__name__}")
            logger.warning("SEC EDGAR fetch failed for %s: %s", sym, exc)
        time.sleep(0.15)

    if not frames:
        existing = storage.read_table("sec_fundamentals")
        status = "failed" if existing is None or existing.empty else "ok_stale"
        storage.log_run("sec_edgar", status, detail=";".join(errors)[:160])
        return 0

    company_df = pd.concat(frames, ignore_index=True)
    company_df["ingested_at"] = today
    storage.write_table(company_df, "sec_company_quarters", ["symbol", "period"])

    panel = build_hyperscaler_panel(company_df)
    if panel.empty:
        storage.log_run("sec_edgar", "ok_partial", rows=len(company_df), detail="panel build empty")
        return 0

    panel["ingested_at"] = today
    total = storage.write_table(panel, "sec_fundamentals", ["period"])
    latest_period = str(panel["period"].max())
    storage.log_run(
        "sec_edgar",
        "ok",
        rows=len(panel),
        detail=f"total={total} latest={latest_period} errs={len(errors)}",
    )
    return len(panel)


if __name__ == "__main__":
    run()
