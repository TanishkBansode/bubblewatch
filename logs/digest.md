# BubbleWatch Daily Research Digest — 2026-12-18 06:23 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **21/100** (frost) | Tactical 250d v3: **7/100** — pillar coverage 100%
- **Regime:** `distribution` — statistical HMM volatility turbulence (100%) with softening momentum
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **54%** | P(AI up 21d): **63%** | P(21d tail <= -5%): **24%** (5d OOS Brier 0.2439 vs clim 0.2434, DM p=0.7137, asof 2026-12-17)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-17 |
| Structural bubble temperature (0-100) | 21.40 |
| Tactical 250d oscillator v3 (0-100) | 6.80 |
| Temperature change vs 1wk ago (pts) | -3.20 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | 0.014 |
| AI complex momentum 60d | -0.150 |
| AI complex momentum 126d (6m) | -0.061 |
| AI complex 500d (2y) cumulative run | 0.648 |
| Drawdown from 250d high | -0.175 |
| Drawdown from 500d high | -0.175 |
| AI complex breadth (% positive 20d) | 0.455 |
| AI complex 20d return dispersion | 0.108 |
| Cross-sectional 20d return skewness | 0.345 |
| AI share of tracked dollar volume (20d) | 0.702 |
| AI complex vs SPY 60d excess | -0.077 |
| AI complex vs equal-weight S&P 60d | -0.146 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.069 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.105 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.148 |
| Power/utilities theme momentum 60d | 0.061 |
| BTC momentum 30d (risk appetite) | -0.439 |
| US HY credit spread OAS (%) | 3.89 |
| US IG credit spread OAS (%) | 1.03 |
| HY - IG credit compression (%) | 2.86 |
| HY spread change 5d (pts) | 0.130 |
| HYG vs LQD 20d credit appetite | -0.008 |
| Credit spread data as-of | 2026-12-16 |
| VIX close | 20.38 |
| VIX3M (3-month implied vol) | 22.01 |
| VIX / VIX3M term ratio | 0.926 |
| VVIX (vol-of-vol) | 99.89 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.726 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.041 |
| US 10Y yield (%) | 4.97 |
| US 10Y TIPS real yield (%) | 2.81 |
| US 10Y inflation breakeven (%) | 2.13 |
| US 10Y-2Y yield curve spread (%) | 0.180 |
| Chicago Fed NFCI financial conditions | -0.433 |
| SOFR overnight funding rate (%) | 4.18 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.689 |
| Kritzman standardized AR Shift (sigma) | 0.665 |
| Causal Mahalanobis Turbulence (20d MA) | 1.37 |
| Pollet-Wilson average pairwise corr (20d) | 0.611 |
| Idiosyncratic volatility (20d) | 0.503 |
| PSY HC1-BSADF exuberance statistic | -1.09 |
| PSY BSADF 95% wild-bootstrap threshold | 0.681 |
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
| Days since fundamentals quarter-end | 79 |
| HN AI-bubble story count (7d) | 2.00 |
| HN bubble share of AI stories (7d) | 0.006 |
| Wikipedia 'AI bubble' views (7d) | 5.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.540 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.632 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.236 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.695 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1434 |  0.2444 |       -0.0043 |     0.6821 |     0.506 |      0.575 |     0.501 |   0.6164 |    -0.381 |   0.6485 |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1434 |  0.2441 |       -0.0029 |     0.6814 |     0.492 |      0.583 |     0.342 |   0.732  |     0.96  |   0.1686 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1434 |  0.2442 |       -0.0032 |     0.6817 |     0.483 |      0.583 |     0.69  |   0.4903 |    -1.631 |   0.9486 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1434 |  0.2439 |       -0.0022 |     0.6811 |     0.491 |      0.589 |     0.367 |   0.7137 |     1.155 |   0.124  |
| AI_complex_dir_5d     | Causal_Climatology   |    1434 |  0.2434 |        0      |     0.68   |     0.5   |      0.59  |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1434 |  0.25   |       -0.0272 |     0.6931 |     0.5   |      0.59  |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1418 |  0.2422 |       -0.0001 |     0.688  |     0.477 |      0.642 |     0.005 |   0.9957 |     2.186 |   0.0144 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1418 |  0.2451 |       -0.0124 |     0.6917 |     0.467 |      0.624 |     0.359 |   0.7196 |     1.044 |   0.1482 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1418 |  0.2436 |       -0.0062 |     0.69   |     0.43  |      0.644 |     0.317 |   0.7514 |    -0.08  |   0.5319 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1418 |  0.2421 |        0.0003 |     0.6864 |     0.446 |      0.651 |    -0.013 |   0.9894 |     3.715 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1418 |  0.2421 |        0      |     0.6852 |     0.5   |      0.645 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1418 |  0.25   |       -0.0325 |     0.6931 |     0.5   |      0.645 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1418 |  0.1429 |        0.0597 |     0.4849 |     0.563 |      0.826 |    -1.365 |   0.1721 |     4.242 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1418 |  0.1443 |        0.0503 |     0.4786 |     0.554 |      0.819 |    -0.812 |   0.4171 |     2.796 |   0.0026 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1418 |  0.1482 |        0.025  |     0.4976 |     0.5   |      0.825 |    -0.839 |   0.4016 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1418 |  0.1448 |        0.0471 |     0.4882 |     0.535 |      0.825 |    -1.299 |   0.1938 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1418 |  0.152  |        0      |     0.5106 |     0.5   |      0.825 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1418 |  0.1449 |        0.0465 |     0.4659 |     0.5   |      0.825 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1418 |  0.2485 |        0.0049 |     0.6985 |     0.468 |      0.62  |    -0.209 |   0.8347 |     2.498 |   0.0062 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1418 |  0.2502 |       -0.0017 |     0.6999 |     0.456 |      0.603 |     0.059 |   0.9532 |     0.351 |   0.3627 |
| AI_complex_excess_21d | RandomForest_Shallow |    1418 |  0.2537 |       -0.0157 |     0.7083 |     0.415 |      0.61  |     0.902 |   0.3669 |    -0.063 |   0.5249 |
| AI_complex_excess_21d | Ensemble_Blend       |    1418 |  0.2503 |       -0.0023 |     0.7013 |     0.442 |      0.609 |     0.122 |   0.9028 |     0.028 |   0.4888 |
| AI_complex_excess_21d | Causal_Climatology   |    1418 |  0.2498 |        0      |     0.6995 |     0.5   |      0.621 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1418 |  0.25   |       -0.0009 |     0.6931 |     0.5   |      0.621 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-17, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             403.05 |      32.7  |         25.51 |    1.237 |     1.755 |             -32.35 |    1.011 |           1.53 | 0.9983 | 0.9702 |
| AI_Complex_BuyHold     |             427.05 |      33.79 |         30.15 |    1.117 |     1.587 |             -39.24 |    0.861 |           0    | 0.9961 | 0.9961 |
| SPY_Benchmark          |              95.43 |      12.45 |         16.98 |    0.776 |     1.066 |             -24.5  |    0.508 |           0    | 0.9686 | 0.9686 |

## Alerts
- Ice zone (21/100): extreme pessimism often marks late-stage selloffs
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 456 | total=72716 start=2026-12-03 new_days=1 src=yfinance |
| fred | ok | 1634 | total=10704 latest={'breakeven_10y': '2026-12-17', 'hy_oas': '2026-12-16', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 73 | total=1448 latest=2026-12-18 arxiv=438597 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |  19 |  0.52   | -1.0801 |      0.053 |
| AI_complex_dir_21d  | p_constant |  19 |  0.25   |  0      |      0.053 |
| AI_complex_dir_5d   | p_model    | 109 |  0.278  | -0.1119 |      0.33  |
| AI_complex_dir_5d   | p_constant | 109 |  0.25   |  0      |      0.422 |
| AI_complex_tail_21d | p_model    |  19 |  0.4206 |  0.0168 |      0.421 |
| AI_complex_tail_21d | p_constant |  19 |  0.4278 |  0      |      0.421 |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*