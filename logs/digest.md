# BubbleWatch Daily Research Digest — 2026-12-21 07:13 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **24/100** (frost) | Tactical 250d v3: **9/100** — pillar coverage 100%
- **Regime:** `distribution` — statistical HMM volatility turbulence (100%) with softening momentum
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **55%** | P(AI up 21d): **65%** | P(21d tail <= -5%): **23%** (5d OOS Brier 0.2439 vs clim 0.2433, DM p=0.7069, asof 2026-12-18)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-18 |
| Structural bubble temperature (0-100) | 24.00 |
| Tactical 250d oscillator v3 (0-100) | 8.90 |
| Temperature change vs 1wk ago (pts) | -1.40 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | 0.067 |
| AI complex momentum 60d | -0.133 |
| AI complex momentum 126d (6m) | -0.048 |
| AI complex 500d (2y) cumulative run | 0.689 |
| Drawdown from 250d high | -0.158 |
| Drawdown from 500d high | -0.158 |
| AI complex breadth (% positive 20d) | 0.727 |
| AI complex 20d return dispersion | 0.118 |
| Cross-sectional 20d return skewness | 0.453 |
| AI share of tracked dollar volume (20d) | 0.708 |
| AI complex vs SPY 60d excess | -0.069 |
| AI complex vs equal-weight S&P 60d | -0.142 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.073 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.115 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.103 |
| Power/utilities theme momentum 60d | 0.138 |
| BTC momentum 30d (risk appetite) | -0.398 |
| US HY credit spread OAS (%) | 3.89 |
| US IG credit spread OAS (%) | 1.03 |
| HY - IG credit compression (%) | 2.86 |
| HY spread change 5d (pts) | 0.090 |
| HYG vs LQD 20d credit appetite | -0.008 |
| Credit spread data as-of | 2026-12-16 |
| VIX close | 17.39 |
| VIX3M (3-month implied vol) | 20.29 |
| VIX / VIX3M term ratio | 0.857 |
| VVIX (vol-of-vol) | 87.58 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.715 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.051 |
| US 10Y yield (%) | 4.98 |
| US 10Y TIPS real yield (%) | 2.81 |
| US 10Y inflation breakeven (%) | 2.13 |
| US 10Y-2Y yield curve spread (%) | 0.180 |
| Chicago Fed NFCI financial conditions | -0.433 |
| SOFR overnight funding rate (%) | 4.18 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.691 |
| Kritzman standardized AR Shift (sigma) | 0.694 |
| Causal Mahalanobis Turbulence (20d MA) | 1.32 |
| Pollet-Wilson average pairwise corr (20d) | 0.621 |
| Idiosyncratic volatility (20d) | 0.497 |
| PSY HC1-BSADF exuberance statistic | -1.19 |
| PSY BSADF 95% wild-bootstrap threshold | 0.865 |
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
| Days since fundamentals quarter-end | 82 |
| HN AI-bubble story count (7d) | 2.00 |
| HN bubble share of AI stories (7d) | 0.006 |
| Wikipedia 'AI bubble' views (7d) | 4.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.545 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.652 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.231 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.719 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1435 |  0.2444 |       -0.0044 |     0.682  |     0.506 |      0.575 |     0.507 |   0.6125 |    -0.375 |   0.6462 |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1435 |  0.244  |       -0.0029 |     0.6813 |     0.492 |      0.583 |     0.35  |   0.7263 |     0.966 |   0.167  |
| AI_complex_dir_5d     | RandomForest_Shallow |    1435 |  0.2441 |       -0.0033 |     0.6816 |     0.483 |      0.583 |     0.704 |   0.4817 |    -1.629 |   0.9483 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1435 |  0.2439 |       -0.0023 |     0.681  |     0.491 |      0.59  |     0.376 |   0.7069 |     1.16  |   0.1231 |
| AI_complex_dir_5d     | Causal_Climatology   |    1435 |  0.2433 |        0      |     0.6798 |     0.5   |      0.59  |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1435 |  0.25   |       -0.0275 |     0.6931 |     0.5   |      0.59  |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1419 |  0.2421 |       -0.0002 |     0.6878 |     0.477 |      0.643 |     0.006 |   0.9952 |     2.191 |   0.0142 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1419 |  0.245  |       -0.0124 |     0.6915 |     0.467 |      0.624 |     0.36  |   0.7189 |     1.051 |   0.1466 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1419 |  0.2435 |       -0.0062 |     0.6897 |     0.43  |      0.644 |     0.318 |   0.7508 |    -0.079 |   0.5316 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1419 |  0.242  |        0.0003 |     0.6862 |     0.446 |      0.651 |    -0.013 |   0.99   |     3.717 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1419 |  0.242  |        0      |     0.685  |     0.5   |      0.645 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1419 |  0.25   |       -0.033  |     0.6931 |     0.5   |      0.645 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1419 |  0.1428 |        0.0596 |     0.4847 |     0.563 |      0.826 |    -1.364 |   0.1725 |     4.245 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1419 |  0.1443 |        0.0502 |     0.4784 |     0.554 |      0.82  |    -0.811 |   0.4176 |     2.798 |   0.0026 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1419 |  0.1481 |        0.0249 |     0.4974 |     0.5   |      0.825 |    -0.837 |   0.4028 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1419 |  0.1447 |        0.0471 |     0.488  |     0.535 |      0.825 |    -1.298 |   0.1943 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1419 |  0.1519 |        0      |     0.5103 |     0.5   |      0.825 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1419 |  0.1448 |        0.0464 |     0.4657 |     0.5   |      0.825 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1419 |  0.2485 |        0.0048 |     0.6984 |     0.468 |      0.62  |    -0.206 |   0.8366 |     2.504 |   0.0061 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1419 |  0.2501 |       -0.0018 |     0.6998 |     0.456 |      0.603 |     0.061 |   0.9511 |     0.358 |   0.3603 |
| AI_complex_excess_21d | RandomForest_Shallow |    1419 |  0.2536 |       -0.0158 |     0.7081 |     0.415 |      0.61  |     0.905 |   0.3657 |    -0.058 |   0.5231 |
| AI_complex_excess_21d | Ensemble_Blend       |    1419 |  0.2503 |       -0.0024 |     0.7011 |     0.442 |      0.61  |     0.125 |   0.9007 |     0.033 |   0.4869 |
| AI_complex_excess_21d | Causal_Climatology   |    1419 |  0.2497 |        0      |     0.6993 |     0.5   |      0.622 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1419 |  0.25   |       -0.0013 |     0.6931 |     0.5   |      0.622 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-18, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             411.03 |      33.04 |         25.53 |    1.246 |     1.77  |             -32.34 |    1.021 |           1.53 | 0.9984 | 0.9718 |
| AI_Complex_BuyHold     |             438.12 |      34.25 |         30.18 |    1.127 |     1.604 |             -39.24 |    0.873 |           0    | 0.9964 | 0.9964 |
| SPY_Benchmark          |              97.67 |      12.67 |         16.99 |    0.787 |     1.081 |             -24.5  |    0.517 |           0    | 0.9704 | 0.9704 |

## Alerts
- Ice zone (24/100): extreme pessimism often marks late-stage selloffs
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 415 | total=72770 start=2026-12-06 new_days=1 src=yfinance |
| fred | ok_stale | 0 | no fresh pulls succeeded |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 70 | total=1451 latest=2026-12-21 arxiv=439060 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |  20 |  0.5119 | -1.0476 |      0.05  |
| AI_complex_dir_21d  | p_constant |  20 |  0.25   |  0      |      0.1   |
| AI_complex_dir_5d   | p_model    | 112 |  0.2757 | -0.1029 |      0.348 |
| AI_complex_dir_5d   | p_constant | 112 |  0.25   |  0      |      0.438 |
| AI_complex_tail_21d | p_model    |  20 |  0.4035 |  0.0098 |      0.45  |
| AI_complex_tail_21d | p_constant |  20 |  0.4075 |  0      |      0.45  |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*