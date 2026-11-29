# BubbleWatch

Open-source quantitative research observatory monitoring the AI equity complex, corporate credit spreads, SEC EDGAR cash-flow strain, econometric bubble tests, systemic fragility, and out-of-sample probabilistic risk forecasts.

**Live site:** https://tanishkbansode.github.io/bubblewatch/

## Architecture (Engine v4)

1. **Multi-Modal Keyless Ingestion (`bubblewatch/ingest/`)**
   - **Equities & Volatility (`equities.py`)**: Split- and dividend-adjusted OHLCV from `2020-01-01` across 22 AI complex equities, 4 power/utility leaders, and 16 macro/vol/credit/theme benchmarks (`SPY`, `RSP`, `QQQ`, `^SOX`, `^VIX`, `^VIX3M`, `^VVIX`, `HYG`, `LQD`, `SMH`, `ARKK`, `BTC-USD`, etc.) with Stooq fallback and price sanity validation.
   - **Macro & Credit (`fred.py`)**: Keyless FRED CSV streams (`BAMLH0A0HYM2` HY OAS, `BAMLC0A0CM` IG OAS, `DFII10` TIPS real yield, `T10YIE`, `T10Y2Y`, `NFCI`, `SOFR`, `VIXCLS`).
   - **SEC EDGAR XBRL (`sec_edgar.py` + `capex.py`)**: Automated quarterly 10-Q/10-K extraction for MSFT, GOOGL, AMZN, META, ORCL, and NVDA (`CapEx`, `Operating Cash Flow`, `Free Cash Flow`, `Depreciation`, `NVDA Gross Margin` & `Days Inventory Outstanding`), with YTD de-accumulation and strictly causal `first_filed <= date` point-in-time alignment.
   - **Public Discourse & Research Velocity (`narrative.py`)**: Hacker News Algolia, Wikimedia Pageviews, and arXiv `cs.AI`/`cs.LG` telemetry tracked alongside financial indicators.

2. **Econometric & Systemic Risk Engine (`econometrics.py`, `lppls_model.py`, `regime.py`)**
   - **Phillips–Shi–Yu (2015) Causal HC1-BSADF / GSADF**: Recursive right-tailed explosive bubble test with White HC1 standard errors and wild-bootstrap critical thresholds.
   - **Filimonov–Sornette DS-LPPLS**: 18-window multiscale optimization with damping condition ($D \ge 0.5$), anti-bubble symmetry, and residual stationarity Trust scoring.
   - **Kritzman Systemic Fragility & Pollet–Wilson Correlation**: Rolling eigenvalue Absorption Ratio (`AR` & standardized `AR Shift`), strictly causal Ledoit–Wolf Mahalanobis Turbulence Index, average pairwise correlation, Yang–Zhang range volatility, and SPY Variance Risk Premium (`VRP`).
   - **Strictly Causal Forward-Filtered HMM**: Log-space forward recursion $P(S_t \mid x_{1:t})$ inside expanding-window refit blocks (zero future smoothing or parameter leakage).

3. **Zero-Leakage ML Forecasting & Walk-Forward Backtest (`models.py`, `backtest.py`)**
   - Strictly in-fold `SimpleImputer` + `RobustScaler` inside López de Prado `PurgedKFold` and expanding walk-forward retraining (`Logistic_L2`, `Logistic_L1_Sparse`, `RandomForest_Shallow`, `Ensemble_Blend`) with sample uniqueness weighting and James–Stein climatology shrinkage.
   - Evaluated via Murphy Brier decomposition, Brier Skill Score, Newey–West HAC Diebold–Mariano tests, Pesaran–Timmermann directional tests, and a 10 bps transaction-cost-adjusted risk-overlay backtest with Probabilistic & Deflated Sharpe Ratios (PSR/DSR).

## Local Usage

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests -v   # run test suite
python -m bubblewatch.pipeline run        # ingest + econometrics + ML + backtest + web/
python -m bubblewatch.pipeline report     # rebuild digest & site from existing lake
python -m bubblewatch.pipeline eval       # print live ledger scoreboard
python -m bubblewatch.pipeline sql "SELECT period, round(hyperscaler_capex_usd_b,1) AS capex, round(hyperscaler_fcf_usd_b,1) AS fcf FROM sec_fundamentals ORDER BY period DESC LIMIT 6"
```

## Disclaimers & Legal Notice

- **Not investment advice:** BubbleWatch is an educational and quantitative research project. All data, metrics, and probabilistic outputs are provided strictly "as is". See [Legal Center](web/legal.html).
- **License:** [MIT License](LICENSE).
