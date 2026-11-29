from __future__ import annotations

import logging
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

import pandas as pd
import requests

from .. import config, storage

logger = logging.getLogger("bubblewatch.ingest.narrative")


def _fetch_hn_daily(days_back: int = 90) -> pd.DataFrame:
    """Query Hacker News Algolia API for daily AI bubble vs general AI discourse volume & points."""
    cutoff_ts = int((datetime.now(timezone.utc) - timedelta(days=days_back)).timestamp())
    query_groups = {
        "bubble": ['"AI bubble"', '"AI capex"', '"AI valuation"', '"GPU depreciation"'],
        "ai_broad": ["NVIDIA", "OpenAI", "Anthropic", "hyperscaler"],
    }
    seen_ids: dict[str, set[str]] = {"bubble": set(), "ai_broad": set()}
    daily: dict[str, dict[str, float]] = {}

    for kind, terms in query_groups.items():
        for q in terms:
            page = 0
            while page < 3:
                resp = requests.get(
                    "https://hn.algolia.com/api/v1/search_by_date",
                    params={
                        "query": q,
                        "tags": "story",
                        "numericFilters": f"created_at_i>{cutoff_ts}",
                        "hitsPerPage": 200,
                        "page": page,
                        "advancedSyntax": "true",
                    },
                    timeout=15,
                )
                resp.raise_for_status()
                payload = resp.json()
                hits = payload.get("hits", [])
                if not hits:
                    break
                for h in hits:
                    oid = str(h.get("objectID") or "")
                    if oid and oid in seen_ids[kind]:
                        continue
                    if oid:
                        seen_ids[kind].add(oid)
                    created = str(h.get("created_at", ""))[:10]
                    if len(created) != 10:
                        continue
                    rec = daily.setdefault(
                        created,
                        {
                            "hn_bubble_stories": 0.0,
                            "hn_bubble_points": 0.0,
                            "hn_bubble_comments": 0.0,
                            "hn_ai_stories": 0.0,
                            "hn_ai_points": 0.0,
                        },
                    )
                    pts = float(h.get("points") or 0)
                    cmts = float(h.get("num_comments") or 0)
                    if kind == "bubble":
                        rec["hn_bubble_stories"] += 1.0
                        rec["hn_bubble_points"] += pts
                        rec["hn_bubble_comments"] += cmts
                    else:
                        rec["hn_ai_stories"] += 1.0
                        rec["hn_ai_points"] += pts
                if page >= int(payload.get("nbPages", 1)) - 1:
                    break
                page += 1

    if not daily:
        return pd.DataFrame()
    df = pd.DataFrame([{"date": d, **vals} for d, vals in sorted(daily.items())])
    df["hn_bubble_share"] = df["hn_bubble_stories"] / df["hn_ai_stories"].clip(lower=1.0)
    return df


def _fetch_wikimedia_pageviews(start_ymd: str = "2023010100") -> pd.DataFrame:
    """Fetch daily Wikipedia pageviews as a clean public attention gauge."""
    end_ymd = datetime.now(timezone.utc).strftime("%Y%m%d00")
    headers = {"User-Agent": config.SEC_USER_AGENT}
    articles = {
        "wiki_ai_bubble_views": "Artificial_intelligence_bubble",
        "wiki_dotcom_views": "Dot-com_bubble",
        "wiki_nvda_views": "Nvidia",
        "wiki_ai_views": "Artificial_intelligence",
    }
    merged: pd.DataFrame | None = None
    for col, title in articles.items():
        url = (
            "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
            f"en.wikipedia/all-access/user/{title}/daily/{start_ymd}/{end_ymd}"
        )
        try:
            resp = requests.get(url, headers=headers, timeout=15)
            if resp.status_code == 404:
                continue
            resp.raise_for_status()
            items = resp.json().get("items", [])
            if not items:
                continue
            sub = pd.DataFrame(
                [
                    {
                        "date": f"{it['timestamp'][:4]}-{it['timestamp'][4:6]}-{it['timestamp'][6:8]}",
                        col: float(it.get("views", 0)),
                    }
                    for it in items
                ]
            )
            merged = sub if merged is None else pd.merge(merged, sub, on="date", how="outer")
        except Exception as exc:
            logger.debug("Wikimedia fetch skipped for %s: %s", title, exc)
            continue

    if merged is None or merged.empty:
        return pd.DataFrame()
    return merged.sort_values("date").reset_index(drop=True)


def _fetch_arxiv_total_ai() -> int | None:
    """Fetch current total AI/ML preprints in cs.AI + cs.LG to monitor research acceleration."""
    try:
        resp = requests.get(
            "https://export.arxiv.org/api/query",
            params={"search_query": "cat:cs.AI OR cat:cs.LG", "max_results": 1},
            timeout=15,
        )
        resp.raise_for_status()
        root = ET.fromstring(resp.text)
        ns = {"opensearch": "http://a9.com/-/spec/opensearch/1.1/"}
        el = root.find("opensearch:totalResults", ns)
        if el is not None and el.text:
            return int(el.text)
    except Exception as exc:
        logger.debug("arXiv fetch skipped: %s", exc)
    return None


def run() -> int:
    today = datetime.now(timezone.utc).strftime(config.RUN_DATE_FMT)
    existing = storage.read_table("narrative_daily")

    # Incremental backfill window for Wikimedia
    wiki_start = "2023010100"
    if existing is not None and not existing.empty and str(existing["date"].min()) <= "2023-06-01":
        max_d = pd.Timestamp(existing["date"].max())
        wiki_start = (max_d - pd.Timedelta(days=20)).strftime("%Y%m%d00")

    hn_df = pd.DataFrame()
    wiki_df = pd.DataFrame()
    arxiv_total = None

    try:
        hn_df = _fetch_hn_daily(days_back=90)
    except Exception as exc:
        logger.warning("HN Algolia fetch failed: %s", exc)

    try:
        wiki_df = _fetch_wikimedia_pageviews(start_ymd=wiki_start)
    except Exception as exc:
        logger.warning("Wikimedia fetch failed: %s", exc)

    arxiv_total = _fetch_arxiv_total_ai()

    if hn_df.empty and wiki_df.empty:
        status = "ok_stale" if existing is not None and not existing.empty else "failed"
        storage.log_run("narrative", status, detail="HN and Wikimedia unavailable")
        return 0

    if not hn_df.empty and not wiki_df.empty:
        merged = pd.merge(wiki_df, hn_df, on="date", how="outer")
    elif not wiki_df.empty:
        merged = wiki_df
    else:
        merged = hn_df

    merged = merged.sort_values("date").reset_index(drop=True)
    if arxiv_total is not None and not merged.empty:
        merged.loc[merged["date"] == merged["date"].max(), "arxiv_ai_corpus_total"] = float(arxiv_total)

    merged["ingested_at"] = today
    total = storage.write_table(merged, "narrative_daily", ["date"])
    storage.log_run(
        "narrative",
        "ok",
        rows=len(merged),
        detail=f"total={total} latest={merged['date'].max()} arxiv={arxiv_total}",
    )
    return len(merged)


if __name__ == "__main__":
    run()
