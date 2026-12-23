# BubbleWatch Daily Research Digest — 2026-12-23 06:58 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **27/100** (cool) | Tactical 250d v3: **11/100** — pillar coverage 100%
- **Regime:** `distribution` — statistical HMM volatility turbulence (100%) with softening momentum
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **55%** | P(AI up 21d): **66%** | P(21d tail <= -5%): **22%** (5d OOS Brier 0.2438 vs clim 0.2433, DM p=0.7013, asof 2026-12-21)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-21 |
| Structural bubble temperature (0-100) | 26.60 |
| Tactical 250d oscillator v3 (0-100) | 10.70 |
| Temperature change vs 1wk ago (pts) | 2.20 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | 0.160 |
| AI complex momentum 60d | -0.129 |
| AI complex momentum 126d (6m) | -0.005 |
| AI complex 500d (2y) cumulative run | 0.671 |
| Drawdown from 250d high | -0.152 |
| Drawdown from 500d high | -0.152 |
| AI complex breadth (% positive 20d) | 0.818 |
| AI complex 20d return dispersion | 0.161 |
| Cross-sectional 20d return skewness | 0.027 |
| AI share of tracked dollar volume (20d) | 0.717 |
| AI complex vs SPY 60d excess | -0.064 |
| AI complex vs equal-weight S&P 60d | -0.131 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.068 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.130 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.083 |
| Power/utilities theme momentum 60d | 0.164 |
| BTC momentum 30d (risk appetite) | -0.406 |
| US HY credit spread OAS (%) | 3.57 |
| US IG credit spread OAS (%) | 0.960 |
| HY - IG credit compression (%) | 2.61 |
| HY spread change 5d (pts) | -0.280 |
| HYG vs LQD 20d credit appetite | 0.005 |
| Credit spread data as-of | 2026-12-21 |
| VIX close | 17.00 |
| VIX3M (3-month implied vol) | 19.89 |
| VIX / VIX3M term ratio | 0.855 |
| VVIX (vol-of-vol) | 87.38 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.696 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.045 |
| US 10Y yield (%) | 5.01 |
| US 10Y TIPS real yield (%) | 2.87 |
| US 10Y inflation breakeven (%) | 2.15 |
| US 10Y-2Y yield curve spread (%) | 0.160 |
| Chicago Fed NFCI financial conditions | -0.433 |
| SOFR overnight funding rate (%) | 4.17 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.692 |
| Kritzman standardized AR Shift (sigma) | 0.718 |
| Causal Mahalanobis Turbulence (20d MA) | 1.22 |
| Pollet-Wilson average pairwise corr (20d) | 0.563 |
| Idiosyncratic volatility (20d) | 0.472 |
| PSY HC1-BSADF exuberance statistic | -1.21 |
| PSY BSADF 95% wild-bootstrap threshold | 0.507 |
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
| Days since fundamentals quarter-end | 84 |
| HN AI-bubble story count (7d) | 2.00 |
| HN bubble share of AI stories (7d) | 0.005 |
| Wikipedia 'AI bubble' views (7d) | 3.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.550 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.660 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.221 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.736 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1436 |  0.2443 |       -0.0044 |     0.6819 |     0.506 |      0.575 |     0.51  |   0.6103 |    -0.369 |   0.644  |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1436 |  0.244  |       -0.003  |     0.6812 |     0.492 |      0.584 |     0.357 |   0.721  |     0.972 |   0.1654 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1436 |  0.2441 |       -0.0034 |     0.6815 |     0.483 |      0.584 |     0.718 |   0.473  |    -1.626 |   0.9481 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1436 |  0.2438 |       -0.0023 |     0.6809 |     0.491 |      0.59  |     0.384 |   0.7013 |     1.164 |   0.1222 |
| AI_complex_dir_5d     | Causal_Climatology   |    1436 |  0.2433 |        0      |     0.6797 |     0.5   |      0.591 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1436 |  0.25   |       -0.0277 |     0.6931 |     0.5   |      0.591 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1420 |  0.242  |       -0.0002 |     0.6876 |     0.477 |      0.643 |     0.007 |   0.9947 |     2.196 |   0.0141 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1420 |  0.2449 |       -0.0125 |     0.6913 |     0.467 |      0.625 |     0.36  |   0.7185 |     1.058 |   0.1451 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1420 |  0.2434 |       -0.0062 |     0.6895 |     0.43  |      0.644 |     0.318 |   0.7506 |    -0.078 |   0.5312 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1420 |  0.2419 |        0.0003 |     0.686  |     0.446 |      0.651 |    -0.012 |   0.9905 |     3.72  |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1420 |  0.2419 |        0      |     0.6848 |     0.5   |      0.645 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1420 |  0.25   |       -0.0334 |     0.6931 |     0.5   |      0.645 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1420 |  0.1428 |        0.0595 |     0.4845 |     0.563 |      0.826 |    -1.363 |   0.1729 |     4.247 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1420 |  0.1442 |        0.0502 |     0.4782 |     0.554 |      0.82  |    -0.81  |   0.4181 |     2.801 |   0.0025 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1420 |  0.148  |        0.0248 |     0.4972 |     0.5   |      0.825 |    -0.835 |   0.4037 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1420 |  0.1447 |        0.047  |     0.4878 |     0.534 |      0.825 |    -1.297 |   0.1948 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1420 |  0.1518 |        0      |     0.5101 |     0.5   |      0.825 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1420 |  0.1448 |        0.0464 |     0.4655 |     0.5   |      0.825 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1420 |  0.2484 |        0.0048 |     0.6982 |     0.468 |      0.62  |    -0.204 |   0.8387 |     2.511 |   0.006  |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1420 |  0.25   |       -0.0019 |     0.6996 |     0.456 |      0.604 |     0.064 |   0.9487 |     0.364 |   0.3579 |
| AI_complex_excess_21d | RandomForest_Shallow |    1420 |  0.2535 |       -0.0158 |     0.7079 |     0.415 |      0.611 |     0.907 |   0.3646 |    -0.054 |   0.5213 |
| AI_complex_excess_21d | Ensemble_Blend       |    1420 |  0.2502 |       -0.0024 |     0.7009 |     0.442 |      0.61  |     0.127 |   0.8987 |     0.038 |   0.485  |
| AI_complex_excess_21d | Causal_Climatology   |    1420 |  0.2496 |        0      |     0.6991 |     0.5   |      0.622 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1420 |  0.25   |       -0.0017 |     0.6931 |     0.5   |      0.622 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-21, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             413.72 |      33.13 |         25.53 |    1.249 |     1.773 |             -32.35 |    1.024 |           1.53 | 0.9984 | 0.9723 |
| AI_Complex_BuyHold     |             441.78 |      34.38 |         30.17 |    1.131 |     1.608 |             -39.24 |    0.876 |           0    | 0.9965 | 0.9965 |
| SPY_Benchmark          |              98.79 |      12.77 |         16.98 |    0.792 |     1.089 |             -24.5  |    0.521 |           0    | 0.9713 | 0.9713 |

## Alerts
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 415 | total=72813 start=2026-12-08 new_days=1 src=yfinance |
| fred | ok | 1630 | total=10725 latest={'breakeven_10y': '2026-12-22', 'hy_oas': '2026-12-21', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 72 | total=1453 latest=2026-12-23 arxiv=440484 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |  21 |  0.4995 | -0.9979 |      0.048 |
| AI_complex_dir_21d  | p_constant |  21 |  0.25   |  0      |      0.143 |
| AI_complex_dir_5d   | p_model    | 113 |  0.275  | -0.0999 |      0.354 |
| AI_complex_dir_5d   | p_constant | 113 |  0.25   |  0      |      0.442 |
| AI_complex_tail_21d | p_model    |  21 |  0.386  |  0.0081 |      0.476 |
| AI_complex_tail_21d | p_constant |  21 |  0.3892 |  0      |      0.476 |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*