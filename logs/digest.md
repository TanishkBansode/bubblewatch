# BubbleWatch Daily Research Digest — 2026-12-17 06:59 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **22/100** (frost) | Tactical 250d v3: **1/100** — pillar coverage 100%
- **Regime:** `distribution` — short-term momentum rolled over while above deep-bear zone (HMM stress 100%)
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **56%** | P(AI up 21d): **64%** | P(21d tail <= -5%): **21%** (5d OOS Brier 0.244 vs clim 0.2434, DM p=0.716, asof 2026-12-16)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-16 |
| Structural bubble temperature (0-100) | 21.50 |
| Tactical 250d oscillator v3 (0-100) | 0.700 |
| Temperature change vs 1wk ago (pts) | -5.20 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | -0.027 |
| AI complex momentum 60d | -0.196 |
| AI complex momentum 126d (6m) | -0.081 |
| AI complex 500d (2y) cumulative run | 0.510 |
| Drawdown from 250d high | -0.213 |
| Drawdown from 500d high | -0.213 |
| AI complex breadth (% positive 20d) | 0.364 |
| AI complex 20d return dispersion | 0.104 |
| Cross-sectional 20d return skewness | 0.057 |
| AI share of tracked dollar volume (20d) | 0.703 |
| AI complex vs SPY 60d excess | -0.093 |
| AI complex vs equal-weight S&P 60d | -0.178 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.085 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.146 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.128 |
| Power/utilities theme momentum 60d | 0.051 |
| BTC momentum 30d (risk appetite) | -0.431 |
| US HY credit spread OAS (%) | 3.91 |
| US IG credit spread OAS (%) | 1.03 |
| HY - IG credit compression (%) | 2.88 |
| HY spread change 5d (pts) | 0.260 |
| HYG vs LQD 20d credit appetite | -0.016 |
| Credit spread data as-of | 2026-12-15 |
| VIX close | 23.77 |
| VIX3M (3-month implied vol) | 24.51 |
| VIX / VIX3M term ratio | 0.970 |
| VVIX (vol-of-vol) | 99.89 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.722 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.024 |
| US 10Y yield (%) | 4.89 |
| US 10Y TIPS real yield (%) | 2.77 |
| US 10Y inflation breakeven (%) | 2.09 |
| US 10Y-2Y yield curve spread (%) | 0.190 |
| Chicago Fed NFCI financial conditions | -0.433 |
| SOFR overnight funding rate (%) | 4.20 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.688 |
| Kritzman standardized AR Shift (sigma) | 0.644 |
| Causal Mahalanobis Turbulence (20d MA) | 1.30 |
| Pollet-Wilson average pairwise corr (20d) | 0.593 |
| Idiosyncratic volatility (20d) | 0.488 |
| PSY HC1-BSADF exuberance statistic | -0.793 |
| PSY BSADF 95% wild-bootstrap threshold | 0.752 |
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
| Days since fundamentals quarter-end | 78 |
| HN AI-bubble story count (7d) | 1.00 |
| HN bubble share of AI stories (7d) | 0.003 |
| Wikipedia 'AI bubble' views (7d) | 5.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.555 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.640 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.209 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.701 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1433 |  0.2445 |       -0.0044 |     0.6822 |     0.506 |      0.574 |     0.503 |   0.6149 |    -0.387 |   0.6507 |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1433 |  0.2441 |       -0.0029 |     0.6815 |     0.492 |      0.583 |     0.34  |   0.734  |     0.953 |   0.1702 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1433 |  0.2442 |       -0.0032 |     0.6818 |     0.484 |      0.583 |     0.678 |   0.498  |    -1.633 |   0.9488 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1433 |  0.244  |       -0.0022 |     0.6812 |     0.491 |      0.589 |     0.364 |   0.716  |     1.151 |   0.1248 |
| AI_complex_dir_5d     | Causal_Climatology   |    1433 |  0.2434 |        0      |     0.6801 |     0.5   |      0.59  |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1433 |  0.25   |       -0.027  |     0.6931 |     0.5   |      0.59  |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1417 |  0.2423 |       -0.0001 |     0.6882 |     0.477 |      0.642 |     0.004 |   0.9966 |     2.182 |   0.0146 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1417 |  0.2452 |       -0.0124 |     0.6919 |     0.467 |      0.624 |     0.358 |   0.7204 |     1.038 |   0.1497 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1417 |  0.2437 |       -0.0062 |     0.6902 |     0.43  |      0.644 |     0.316 |   0.7517 |    -0.081 |   0.5323 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1417 |  0.2422 |        0.0003 |     0.6867 |     0.446 |      0.651 |    -0.014 |   0.9887 |     3.712 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1417 |  0.2422 |        0      |     0.6854 |     0.5   |      0.644 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1417 |  0.25   |       -0.0321 |     0.6931 |     0.5   |      0.644 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1417 |  0.143  |        0.0597 |     0.4851 |     0.563 |      0.826 |    -1.367 |   0.1717 |     4.239 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1417 |  0.1444 |        0.0504 |     0.4788 |     0.554 |      0.819 |    -0.813 |   0.4165 |     2.793 |   0.0026 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1417 |  0.1483 |        0.025  |     0.4978 |     0.5   |      0.825 |    -0.841 |   0.4005 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1417 |  0.1449 |        0.0472 |     0.4884 |     0.535 |      0.825 |    -1.301 |   0.1933 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1417 |  0.1521 |        0      |     0.5108 |     0.5   |      0.825 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1417 |  0.145  |        0.0465 |     0.4661 |     0.5   |      0.825 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1417 |  0.2486 |        0.005  |     0.6987 |     0.468 |      0.62  |    -0.212 |   0.8323 |     2.492 |   0.0064 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1417 |  0.2503 |       -0.0016 |     0.7001 |     0.456 |      0.603 |     0.055 |   0.9561 |     0.345 |   0.3651 |
| AI_complex_excess_21d | RandomForest_Shallow |    1417 |  0.2538 |       -0.0157 |     0.7085 |     0.415 |      0.61  |     0.9   |   0.3681 |    -0.067 |   0.5267 |
| AI_complex_excess_21d | Ensemble_Blend       |    1417 |  0.2504 |       -0.0022 |     0.7015 |     0.442 |      0.609 |     0.119 |   0.9052 |     0.023 |   0.4907 |
| AI_complex_excess_21d | Causal_Climatology   |    1417 |  0.2499 |        0      |     0.6997 |     0.5   |      0.621 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1417 |  0.25   |       -0.0005 |     0.6931 |     0.5   |      0.621 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-16, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             385.73 |      31.91 |         25.47 |    1.216 |     1.723 |             -32.35 |    0.987 |           1.53 | 0.998  | 0.9665 |
| AI_Complex_BuyHold     |             402.86 |      32.72 |         30.1  |    1.091 |     1.548 |             -39.24 |    0.834 |           0    | 0.9953 | 0.9953 |
| SPY_Benchmark          |              89.18 |      11.82 |         16.93 |    0.745 |     1.02  |             -24.5  |    0.483 |           0    | 0.9628 | 0.9628 |

## Alerts
- Ice zone (22/100): extreme pessimism often marks late-stage selloffs
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 466 | total=72684 start=2026-12-02 new_days=1 src=yfinance |
| fred | ok | 1633 | total=10697 latest={'breakeven_10y': '2026-12-16', 'hy_oas': '2026-12-15', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 73 | total=1447 latest=2026-12-17 arxiv=438064 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |  18 |  0.5449 | -1.1796 |      0     |
| AI_complex_dir_21d  | p_constant |  18 |  0.25   |  0      |      0     |
| AI_complex_dir_5d   | p_model    | 108 |  0.2788 | -0.1153 |      0.324 |
| AI_complex_dir_5d   | p_constant | 108 |  0.25   |  0      |      0.417 |
| AI_complex_tail_21d | p_model    |  18 |  0.4426 |  0.017  |      0.389 |
| AI_complex_tail_21d | p_constant |  18 |  0.4503 |  0      |      0.389 |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*