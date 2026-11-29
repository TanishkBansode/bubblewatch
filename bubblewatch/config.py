from __future__ import annotations

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
LAKE_DIR = DATA_DIR / "lake"
MANUAL_DIR = DATA_DIR / "manual"
LOGS_DIR = BASE_DIR / "logs"
LEDGER_PATH = DATA_DIR / "predictions.jsonl"

# v4: Research-grade production observatory:
# - OHLCV + total-return Adj Close market ingestion back to 2020-01-01
# - Expanded macro/credit/vol term structure benchmarks (VIX3M, VVIX, HYG/LQD, SMH, ARKK, IG OAS, NFCI, SOFR)
# - Automated SEC EDGAR XBRL 10-Q/10-K fundamentals (CapEx, OCF, FCF, Depreciation, NVDA DIO/GM)
# - Public internet narrative & attention velocity (HN Algolia, Wikimedia Pageviews, arXiv)
# - Econometric bubble tests (HC1-robust PSY BSADF/GSADF, Filimonov-Sornette DS-LPPLS Confidence & Trust)
# - Systemic fragility (Kritzman Absorption Ratio & AR Shift, Ledoit-Wolf Causal Turbulence, Pollet-Wilson Avg Corr)
# - Strictly causal forward-filtered HMM regime detection & purged/embargoed walk-forward ML with HAC DM/PT tests
MODEL_VERSION = "v4"

RUN_DATE_FMT = "%Y-%m-%d"
MARKET_START = "2020-01-01"
MARKET_BACKFILL_DAYS = 1850
SANITY_PCT_LIMIT = 45.0

TICKER_BUCKETS = {
    "ai_complex": [
        "NVDA", "AVGO", "AMD", "TSM", "MSFT", "GOOGL", "META", "AMZN",
        "AAPL", "ORCL", "CRM", "NOW", "PLTR", "SMCI", "ANET", "MRVL",
        "VRT", "ETN", "PWR", "DLR", "EQIX", "MU",
    ],
    "power_theme": ["CEG", "VST", "NEE", "TLN"],
    "benchmarks": [
        "SPY", "RSP", "QQQ", "^SOX", "^VIX", "^VIX3M", "^VVIX", "^TNX",
        "BTC-USD", "HYG", "LQD", "SMH", "IGV", "ARKK", "XLU", "XLK",
    ],
}
ALL_TICKERS = [t for ts in TICKER_BUCKETS.values() for t in ts]
AI_COMPLEX = TICKER_BUCKETS["ai_complex"]
POWER_THEME = TICKER_BUCKETS["power_theme"]

FRED_SERIES = {
    "hy_oas": "BAMLH0A0HYM2",
    "ig_oas": "BAMLC0A0CM",
    "vix_cls": "VIXCLS",
    "real_yield_10y": "DFII10",
    "breakeven_10y": "T10YIE",
    "yield_curve_10y2y": "T10Y2Y",
    "nfci": "NFCI",
    "sofr": "SOFR",
}
FRED_START = "2020-01-01"
FRED_TIMEOUT_S = 45
FRED_RETRIES = 3

# Days after which a source is flagged stale on the dashboard.
STALE_DAYS = {"market": 5, "credit": 7, "fundamentals": 140, "narrative": 5}

# SEC EDGAR XBRL Entity Registry (10-digit padded CIKs)
SEC_USER_AGENT = "BubbleWatchResearch/4.0 (research@bubblewatch.org)"
SEC_ENTITIES = {
    "MSFT": {"cik": "0000789019", "role": "hyperscaler"},
    "GOOGL": {"cik": "0001652044", "role": "hyperscaler"},
    "AMZN": {"cik": "0001018724", "role": "hyperscaler"},
    "META": {"cik": "0001326801", "role": "hyperscaler"},
    "ORCL": {"cik": "0001341439", "role": "hyperscaler_alt"},
    "NVDA": {"cik": "0001045810", "role": "silicon"},
}

CAPEX_MANUAL_CSV = MANUAL_DIR / "hyperscaler_capex.csv"
CAPEX_SCHEMA = {
    "period": "string",
    "hyperscaler_capex_usd_b": "float64",
    "nvda_rev_yoy_pct": "float64",
}

# Structural + Cyclical Multi-Pillar Bubble Temperature Weights (v4)
# Blends Greenwood-Shleifer-You multi-year run-up, econometric exuberance (PSY BSADF / LPPLS),
# crowding/concentration, Kritzman/Pollet-Wilson systemic coupling, credit complacency,
# and capex-to-cashflow strain + speculative risk appetite.
TEMP_WEIGHTS = {
    "z_cycle_stretch": 0.20,
    "z_exuberance": 0.15,
    "z_crowding": 0.20,
    "z_fragility": 0.15,
    "z_credit_tightness": 0.20,
    "z_capex_risk": 0.10,
}

# Long-run structural empirical priors (mean, std) used in hybrid structural-cyclical z-scoring
# so multi-year bubbles or tight credit regimes do not self-normalize into "frost" after a 1-year plateau.
STRUCTURAL_ANCHORS = {
    "hy_oas": (4.45, 1.35),           # ICE BofA US HY OAS long-run mean ~4.45%, std ~1.35%
    "hy_ig_spread": (3.15, 0.95),     # HY - IG credit spread
    "ai_cum_500d": (0.40, 0.45),      # 2-year (500 trading day) normal return baseline ~40%
    "ai_drawdown_500d": (-0.12, 0.10),
    "absorption_ratio": (0.72, 0.08),
    "vix_term_ratio": (0.91, 0.09),
    "capex_to_ocf": (0.38, 0.14),     # Historical hyperscaler CapEx / Operating Cash Flow ~38%
}

# Metadata for the 6 headline pillars.
# `source` is the primary raw feature; `sign` is +1 if higher means hotter bubble pressure.
GAUGES = [
    {
        "key": "z_cycle_stretch",
        "name": "Multi-year cycle extension",
        "source": "ai_cycle_composite",
        "sign": 1,
        "window": 750,
        "question": "How far has the AI complex run over the 1Y-2Y cycle relative to drawdowns?",
    },
    {
        "key": "z_exuberance",
        "name": "Econometric exuberance",
        "source": "bsadf_stat",
        "sign": 1,
        "window": 750,
        "question": "Are prices exhibiting statistically explosive PSY BSADF / LPPLS acceleration?",
    },
    {
        "key": "z_crowding",
        "name": "Crowding & concentration",
        "source": "crowding_composite",
        "sign": 1,
        "window": 500,
        "question": "Are AI mega-caps and dollar volume crowding out the equal-weight market?",
    },
    {
        "key": "z_fragility",
        "name": "Systemic coupling & complacency",
        "source": "fragility_composite",
        "sign": 1,
        "window": 500,
        "question": "Are AI stocks hyper-correlated (high Absorption Ratio) with flat vol term structure?",
    },
    {
        "key": "z_credit_tightness",
        "name": "Credit complacency",
        "source": "hy_oas",
        "sign": -1,
        "window": 750,
        "question": "Are high-yield credit spreads priced for perfection vs structural norms?",
    },
    {
        "key": "z_capex_risk",
        "name": "CapEx strain & risk appetite",
        "source": "capex_risk_composite",
        "sign": 1,
        "window": 750,
        "question": "Is hyperscaler CapEx eating operating cash flow alongside speculative crypto appetite?",
    },
]
GAUGE_KEYS = [g["key"] for g in GAUGES]

# Legacy v3 cyclical gauges preserved for comparison (250d rolling oscillator)
LEGACY_V3_WEIGHTS = {
    "z_mom_stretch": 0.20,
    "z_rs_eqw": 0.15,
    "z_concentration": 0.15,
    "z_credit_tightness_250d": 0.20,
    "z_dd_proximity": 0.20,
    "z_btc_risk": 0.10,
}
LEGACY_V3_GAUGES = [
    {"key": "z_mom_stretch", "source": "ai_mom_60d", "sign": 1},
    {"key": "z_credit_tightness_250d", "source": "hy_oas", "sign": -1},
    {"key": "z_dd_proximity", "source": "ai_drawdown_250d", "sign": 1},
    {"key": "z_rs_eqw", "source": "rs_ai_rsp_60d", "sign": 1},
    {"key": "z_concentration", "source": "rs_spy_rsp_60d", "sign": 1},
    {"key": "z_btc_risk", "source": "btc_mom_30d", "sign": 1},
]

# Frontier AI Model Release Timeline for Visualizer Overlay (chronological milestones, 8 labs)
# Standardized on initial public release / announcement date (causal snapping maps non-trading days forward).
FRONTIER_MODEL_RELEASES = [
    {"name": "GPT-3.5 / ChatGPT", "lab": "OpenAI", "date": "2022-11-30", "color": "#10b981", "notes": "Catalyzed generative AI capex cycle"},
    {"name": "GPT-4", "lab": "OpenAI", "date": "2023-03-14", "color": "#10b981", "notes": "Breakthrough multimodal reasoning frontier model"},
    {"name": "Llama 2", "lab": "Meta", "date": "2023-07-18", "color": "#818cf8", "notes": "Commercial open-weights foundation release"},
    {"name": "Mixtral 8x7B", "lab": "Mistral", "date": "2023-12-08", "color": "#a855f7", "notes": "Breakthrough sparse MoE open-weights release"},
    {"name": "Gemini 1.5 Pro", "lab": "Google", "date": "2024-02-15", "color": "#3b82f6", "notes": "Initial 1M-token MoE preview announcement (public preview Apr 9)"},
    {"name": "Claude 3 Opus", "lab": "Anthropic", "date": "2024-03-04", "color": "#f59e0b", "notes": "First model surpassing GPT-4 on broad reasoning"},
    {"name": "Mixtral 8x22B", "lab": "Mistral", "date": "2024-04-10", "color": "#a855f7", "notes": "Large sparse MoE open-weights release"},
    {"name": "Llama 3", "lab": "Meta", "date": "2024-04-18", "color": "#818cf8", "notes": "Open weights 8B & 70B inflection"},
    {"name": "DeepSeek-V2", "lab": "DeepSeek", "date": "2024-05-06", "color": "#06b6d4", "notes": "MLA + MoE efficiency sparking China API price war"},
    {"name": "GPT-4o", "lab": "OpenAI", "date": "2024-05-13", "color": "#10b981", "notes": "Omni multimodal voice/vision model"},
    {"name": "Claude 3.5 Sonnet", "lab": "Anthropic", "date": "2024-06-20", "color": "#f59e0b", "notes": "Coding benchmark leap & Artifacts"},
    {"name": "Llama 3.1 (405B)", "lab": "Meta", "date": "2024-07-23", "color": "#818cf8", "notes": "First frontier-scale 405B open weights"},
    {"name": "Mistral Large 2", "lab": "Mistral", "date": "2024-07-24", "color": "#a855f7", "notes": "123B multilingual & coding flagship"},
    {"name": "OpenAI o1-preview", "lab": "OpenAI", "date": "2024-09-12", "color": "#10b981", "notes": "Test-time compute scaling paradigm shift"},
    {"name": "Qwen 2.5", "lab": "Alibaba", "date": "2024-09-19", "color": "#f97316", "notes": "Open-weights coding & math suite up to 72B"},
    {"name": "Claude 3.5 Sonnet v2 / Haiku", "lab": "Anthropic", "date": "2024-10-22", "color": "#f59e0b", "notes": "Computer Use beta, agentic coding & Haiku 3.5"},
    {"name": "OpenAI o1", "lab": "OpenAI", "date": "2024-12-05", "color": "#10b981", "notes": "Full o1 reasoning with multimodal tools"},
    {"name": "Gemini 2.0 Flash", "lab": "Google", "date": "2024-12-11", "color": "#3b82f6", "notes": "Low-latency agentic multimodal streaming"},
    {"name": "DeepSeek-V3", "lab": "DeepSeek", "date": "2024-12-26", "color": "#06b6d4", "notes": "671B MoE at dramatically lower training cost"},
    {"name": "DeepSeek-R1", "lab": "DeepSeek", "date": "2025-01-20", "color": "#06b6d4", "notes": "Pure-RL open reasoning shock (App Store panic hit Jan 27)"},
    {"name": "OpenAI o3-mini", "lab": "OpenAI", "date": "2025-01-31", "color": "#10b981", "notes": "Efficient STEM reasoning release"},
    {"name": "Grok 3", "lab": "xAI", "date": "2025-02-17", "color": "#ec4899", "notes": "Colossus-trained reasoning flagship with DeepSearch"},
    {"name": "Claude 3.7 Sonnet", "lab": "Anthropic", "date": "2025-02-24", "color": "#f59e0b", "notes": "Hybrid instant & extended thinking"},
    {"name": "Gemini 2.5 Pro", "lab": "Google", "date": "2025-03-25", "color": "#3b82f6", "notes": "Experimental thinking flagship (GA June 17)"},
    {"name": "Llama 4", "lab": "Meta", "date": "2025-04-05", "color": "#818cf8", "notes": "MoE multimodal Scout & Maverick release"},
    {"name": "OpenAI o3 / o4-mini", "lab": "OpenAI", "date": "2025-04-16", "color": "#10b981", "notes": "Full frontier test-time reasoning with agentic tools"},
    {"name": "Qwen 3", "lab": "Alibaba", "date": "2025-04-29", "color": "#f97316", "notes": "Hybrid thinking MoE & dense open-weights family"},
    {"name": "Claude 4 (Opus/Sonnet)", "lab": "Anthropic", "date": "2025-05-22", "color": "#f59e0b", "notes": "Agentic coding & long-horizon execution"},
    {"name": "Gemini 2.5 Flash / GA", "lab": "Google", "date": "2025-06-17", "color": "#3b82f6", "notes": "Gemini 2.5 Pro & Flash general availability"},
    {"name": "Grok 4", "lab": "xAI", "date": "2025-07-09", "color": "#ec4899", "notes": "Native tool-use RL scaled to frontier reasoning"},
    {"name": "GPT-5", "lab": "OpenAI", "date": "2025-08-07", "color": "#10b981", "notes": "Unified frontier reasoning system"},
    {"name": "Claude Sonnet 4.5", "lab": "Anthropic", "date": "2025-09-29", "color": "#f59e0b", "notes": "Long-horizon autonomous coding & computer use"},
    {"name": "Claude Haiku 4.5", "lab": "Anthropic", "date": "2025-10-15", "color": "#f59e0b", "notes": "Low-latency frontier-class compact model"},
    {"name": "GPT-5.1", "lab": "OpenAI", "date": "2025-11-12", "color": "#10b981", "notes": "Instant and Thinking adaptive routing"},
    {"name": "Grok 4.1", "lab": "xAI", "date": "2025-11-17", "color": "#ec4899", "notes": "High-preference conversational & creative upgrade"},
    {"name": "Gemini 3 Pro", "lab": "Google", "date": "2025-11-18", "color": "#3b82f6", "notes": "Deep Think multimodal flagship"},
    {"name": "Claude Opus 4.5", "lab": "Anthropic", "date": "2025-11-24", "color": "#f59e0b", "notes": "Autonomous research & engineering tier"},
    {"name": "DeepSeek-V3.2", "lab": "DeepSeek", "date": "2025-12-01", "color": "#06b6d4", "notes": "Sparse attention & reasoning parity open release"},
    {"name": "Mistral Large 3", "lab": "Mistral", "date": "2025-12-02", "color": "#a855f7", "notes": "Mistral 3 MoE flagship architecture"},
    {"name": "GPT-5.2", "lab": "OpenAI", "date": "2025-12-11", "color": "#10b981", "notes": "End-of-year GPT-5 reasoning & coding refinement"},
    {"name": "Gemini 3 Flash", "lab": "Google", "date": "2025-12-17", "color": "#3b82f6", "notes": "Pro-grade reasoning at Flash throughput"},
    {"name": "GPT-5.3 Codex", "lab": "OpenAI", "date": "2026-02-05", "color": "#10b981", "notes": "Dedicated agentic software engineering release"},
    {"name": "Claude Opus 4.6", "lab": "Anthropic", "date": "2026-02-05", "color": "#f59e0b", "notes": "4.6 flagship deep reasoning & autonomous coding"},
    {"name": "Qwen 3.5", "lab": "Alibaba", "date": "2026-02-16", "color": "#f97316", "notes": "Updated multilingual & agentic open-weights generation"},
    {"name": "Claude Sonnet 4.6", "lab": "Anthropic", "date": "2026-02-17", "color": "#f59e0b", "notes": "Upgraded coding & agentic throughput tier"},
    {"name": "Gemini 3.1 Pro", "lab": "Google", "date": "2026-02-19", "color": "#3b82f6", "notes": "SWE & multi-step tool-use reasoning update"},
    {"name": "GPT-5.4", "lab": "OpenAI", "date": "2026-03-05", "color": "#10b981", "notes": "Unified coding, computer-use & knowledge-work tier"},
    {"name": "GPT-5.5", "lab": "OpenAI", "date": "2026-04-23", "color": "#10b981", "notes": "Mid-2026 API & reasoning core refresh"},
    {"name": "DeepSeek-V4", "lab": "DeepSeek", "date": "2026-04-24", "color": "#06b6d4", "notes": "Next-generation MoE preview (Pro/Flash GA Aug 2026)"},
    {"name": "Gemini 3.5 Flash", "lab": "Google", "date": "2026-05-19", "color": "#3b82f6", "notes": "Google I/O high-throughput agentic execution"},
    {"name": "GPT-5.6", "lab": "OpenAI", "date": "2026-07-09", "color": "#10b981", "notes": "Multi-tier Sol, Terra & Luna release"},
    {"name": "Gemini 3.7 Flash", "lab": "Google", "date": "2026-08-13", "color": "#3b82f6", "notes": "Agentic reliability & coding speed iteration"},
    {"name": "Gemini 3.8 Flash", "lab": "Google", "date": "2026-09-02", "color": "#3b82f6", "notes": "Late-summer general reasoning & speed upgrade"},
    {"name": "GPT-6 Astra", "lab": "OpenAI", "date": "2026-09-03", "color": "#10b981", "notes": "Frontier engineering & research flagship preview"},
    {"name": "DeepSeek-V4.1 Flash", "lab": "DeepSeek", "date": "2026-09-10", "color": "#06b6d4", "notes": "Multimodal MoE visual reasoning"},
    {"name": "Grok 4.7", "lab": "xAI", "date": "2026-09-21", "color": "#ec4899", "notes": "September frontier reasoning & multimodal release"},
    {"name": "Claude Opus 5.5", "lab": "Anthropic", "date": "2026-09-22", "color": "#f59e0b", "notes": "5.5 generation deep reasoning flagship"},
    {"name": "GPT-6 Sol & Luna", "lab": "OpenAI", "date": "2026-09-22", "color": "#10b981", "notes": "Fast & cost-efficient GPT-6 tier expansion"},
    {"name": "Claude Sonnet 5.5", "lab": "Anthropic", "date": "2026-09-28", "color": "#f59e0b", "notes": "High-efficiency agentic workhorse"},
    {"name": "GPT-6.1 Sol", "lab": "OpenAI", "date": "2026-09-29", "color": "#10b981", "notes": "Cost-optimized DevDay frontier model"},
    {"name": "Gemini 4 Argon", "lab": "Google", "date": "2026-09-30", "color": "#3b82f6", "notes": "First Gemini 4 release announced (GA Oct 13)"},
    {"name": "Mistral Large 4", "lab": "Mistral", "date": "2026-10-06", "color": "#a855f7", "notes": "1T-parameter / 52B-active MoE frontier preview"},
    {"name": "Gemini 4 Carbon", "lab": "Google", "date": "2026-11-10", "color": "#3b82f6", "notes": "Heavy-duty flagship for long-horizon engineering"},
    {"name": "Gemini 4 Hydrogen", "lab": "Google", "date": "2026-11-12", "color": "#3b82f6", "notes": "Next-generation compact frontier tier"},
    {"name": "GPT-6.2 Astra & Sol", "lab": "OpenAI", "date": "2026-11-17", "color": "#10b981", "notes": "Upgraded professional & multi-step frontier pair"},
    {"name": "Gemini 4 Neon", "lab": "Google", "date": "2026-11-18", "color": "#3b82f6", "notes": "Mid-tier workhorse replacing Argon in Gemini app"},
]
