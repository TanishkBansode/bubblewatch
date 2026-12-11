# BubbleWatch Daily Research Digest — 2026-12-11 16:12 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **25/100** (cool) | Tactical 250d v3: **1/100** — pillar coverage 100%
- **Regime:** `distribution` — short-term momentum rolled over while above deep-bear zone (HMM stress 100%)
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **56%** | P(AI up 21d): **62%** | P(21d tail <= -5%): **23%** (5d OOS Brier 0.2438 vs clim 0.2432, DM p=0.6909, asof 2026-12-11)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-11 |
| Structural bubble temperature (0-100) | 25.20 |
| Tactical 250d oscillator v3 (0-100) | 0.900 |
| Temperature change vs 1wk ago (pts) | -2.40 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | -0.115 |
| AI complex momentum 60d | -0.183 |
| AI complex momentum 126d (6m) | -0.097 |
| AI complex 500d (2y) cumulative run | 0.493 |
| Drawdown from 250d high | -0.231 |
| Drawdown from 500d high | -0.231 |
| AI complex breadth (% positive 20d) | 0.091 |
| AI complex 20d return dispersion | 0.099 |
| Cross-sectional 20d return skewness | 0.217 |
| AI share of tracked dollar volume (20d) | 0.705 |
| AI complex vs SPY 60d excess | -0.111 |
| AI complex vs equal-weight S&P 60d | -0.186 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.075 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.134 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.134 |
| Power/utilities theme momentum 60d | 0.011 |
| BTC momentum 30d (risk appetite) | -0.399 |
| US HY credit spread OAS (%) | 3.76 |
| US IG credit spread OAS (%) | 0.970 |
| HY - IG credit compression (%) | 2.79 |
| HY spread change 5d (pts) | 0.210 |
| HYG vs LQD 20d credit appetite | -0.020 |
| Credit spread data as-of | 2026-12-10 |
| VIX close | 23.93 |
| VIX3M (3-month implied vol) | 24.49 |
| VIX / VIX3M term ratio | 0.977 |
| VVIX (vol-of-vol) | 109.70 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.722 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.023 |
| US 10Y yield (%) | 4.88 |
| US 10Y TIPS real yield (%) | 2.81 |
| US 10Y inflation breakeven (%) | 2.13 |
| US 10Y-2Y yield curve spread (%) | 0.150 |
| Chicago Fed NFCI financial conditions | -0.422 |
| SOFR overnight funding rate (%) | 4.15 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.688 |
| Kritzman standardized AR Shift (sigma) | 0.577 |
| Causal Mahalanobis Turbulence (20d MA) | 1.28 |
| Pollet-Wilson average pairwise corr (20d) | 0.622 |
| Idiosyncratic volatility (20d) | 0.479 |
| PSY HC1-BSADF exuberance statistic | -0.575 |
| PSY BSADF 95% wild-bootstrap threshold | 0.542 |
| Causal HMM turbulence probability (P_stress) | 1.00 |
| DS-LPPLS multiscale confidence | 0.000 |
| DS-LPPLS residual stationarity trust | 0.000 |
| DS-LPPLS median trading days to t_c | - |
| Hyperscaler capex, latest qtr ($B) | 201.90 |
| Hyperscaler operating cash flow ($B) | 175.50 |
| Hyperscaler free cash flow ($B) | -26.40 |
| Hyperscaler CapEx / Operating Cash Flow | 1.15 |
| Hyperscaler CapEx / Depreciation (x) | 4.28 |
| Hyperscaler capex YoY (%) | 107.60 |
| NVDA revenue YoY (%) | 103.20 |
| NVDA GAAP gross margin (%) | 74.80 |
| NVDA days inventory outstanding (DIO) | 124.30 |
| NVDA YoY deceleration QoQ (pts) | -2.60 |
| Fundamentals anchor quarter | 2026Q3 |
| Days since fundamentals quarter-end | 72 |
| HN AI-bubble story count (7d) | 3.00 |
| HN bubble share of AI stories (7d) | 0.009 |
| Wikipedia 'AI bubble' views (7d) | 3.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.562 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.624 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.228 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.657 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1430 |  0.2443 |       -0.0045 |     0.6817 |     0.506 |      0.576 |     0.515 |   0.6065 |    -0.361 |   0.641  |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1430 |  0.2439 |       -0.0031 |     0.6811 |     0.491 |      0.584 |     0.369 |   0.712  |     0.981 |   0.1633 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1430 |  0.244  |       -0.0035 |     0.6814 |     0.482 |      0.584 |     0.745 |   0.4564 |    -1.623 |   0.9477 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1430 |  0.2438 |       -0.0024 |     0.6808 |     0.49  |      0.59  |     0.398 |   0.6909 |     1.17  |   0.1211 |
| AI_complex_dir_5d     | Causal_Climatology   |    1430 |  0.2432 |        0      |     0.6796 |     0.5   |      0.591 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1430 |  0.25   |       -0.028  |     0.6931 |     0.5   |      0.591 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1414 |  0.2418 |       -0.0004 |     0.6873 |     0.476 |      0.644 |     0.014 |   0.9886 |     2.208 |   0.0136 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1414 |  0.2448 |       -0.0126 |     0.691  |     0.467 |      0.625 |     0.363 |   0.7165 |     1.074 |   0.1414 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1414 |  0.2432 |       -0.0063 |     0.6892 |     0.43  |      0.645 |     0.319 |   0.75   |    -0.076 |   0.5303 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1414 |  0.2417 |        0.0001 |     0.6857 |     0.445 |      0.652 |    -0.007 |   0.9945 |     3.726 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1414 |  0.2417 |        0      |     0.6844 |     0.5   |      0.646 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1414 |  0.25   |       -0.0342 |     0.6931 |     0.5   |      0.646 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1414 |  0.1424 |        0.059  |     0.4838 |     0.561 |      0.827 |    -1.343 |   0.1792 |     4.262 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1414 |  0.1438 |        0.0497 |     0.4774 |     0.553 |      0.82  |    -0.797 |   0.4254 |     2.815 |   0.0024 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1414 |  0.1476 |        0.0247 |     0.4963 |     0.498 |      0.826 |    -0.824 |   0.4097 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1414 |  0.1443 |        0.0467 |     0.487  |     0.533 |      0.826 |    -1.28  |   0.2005 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1414 |  0.1513 |        0      |     0.509  |     0.5   |      0.826 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1414 |  0.1443 |        0.0466 |     0.4643 |     0.5   |      0.826 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1414 |  0.2485 |        0.0048 |     0.6984 |     0.468 |      0.62  |    -0.205 |   0.8373 |     2.507 |   0.0061 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1414 |  0.2501 |       -0.0018 |     0.6998 |     0.456 |      0.603 |     0.061 |   0.9516 |     0.36  |   0.3596 |
| AI_complex_excess_21d | RandomForest_Shallow |    1414 |  0.2536 |       -0.0157 |     0.7082 |     0.415 |      0.61  |     0.899 |   0.3687 |    -0.057 |   0.5226 |
| AI_complex_excess_21d | Ensemble_Blend       |    1414 |  0.2503 |       -0.0023 |     0.7012 |     0.442 |      0.61  |     0.123 |   0.9023 |     0.034 |   0.4863 |
| AI_complex_excess_21d | Causal_Climatology   |    1414 |  0.2497 |        0      |     0.6994 |     0.5   |      0.622 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1414 |  0.25   |       -0.0012 |     0.6931 |     0.5   |      0.622 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-11, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             376.37 |      31.54 |         25.49 |    1.204 |     1.704 |             -32.34 |    0.975 |           1.53 | 0.9978 | 0.9642 |
| AI_Complex_BuyHold     |             391.45 |      32.26 |         30.09 |    1.08  |     1.531 |             -39.24 |    0.822 |           0    | 0.9949 | 0.9949 |
| SPY_Benchmark          |              92.48 |      12.19 |         16.92 |    0.764 |     1.046 |             -24.5  |    0.497 |           0    | 0.9662 | 0.9662 |

## Alerts
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 468 | total=72555 start=2026-11-26 new_days=1 src=yfinance |
| fred | ok | 1630 | total=10672 latest={'breakeven_10y': '2026-12-10', 'hy_oas': '2026-12-10', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 72 | total=1441 latest=2026-12-11 arxiv=435882 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |  13 |  0.5502 | -1.2008 |      0     |
| AI_complex_dir_21d  | p_constant |  13 |  0.25   |  0      |      0     |
| AI_complex_dir_5d   | p_model    | 106 |  0.2778 | -0.1111 |      0.33  |
| AI_complex_dir_5d   | p_constant | 106 |  0.25   |  0      |      0.425 |
| AI_complex_tail_21d | p_model    |  13 |  0.4147 | -0.0383 |      0.462 |
| AI_complex_tail_21d | p_constant |  13 |  0.3994 |  0      |      0.462 |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*