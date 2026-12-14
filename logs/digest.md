# BubbleWatch Daily Research Digest — 2026-12-14 15:24 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **24/100** (frost) | Tactical 250d v3: **2/100** — pillar coverage 100%
- **Regime:** `distribution` — short-term momentum rolled over while above deep-bear zone (HMM stress 100%)
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **56%** | P(AI up 21d): **64%** | P(21d tail <= -5%): **23%** (5d OOS Brier 0.2437 vs clim 0.2431, DM p=0.6856, asof 2026-12-14)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-14 |
| Structural bubble temperature (0-100) | 24.40 |
| Tactical 250d oscillator v3 (0-100) | 2.40 |
| Temperature change vs 1wk ago (pts) | -2.60 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | -0.079 |
| AI complex momentum 60d | -0.169 |
| AI complex momentum 126d (6m) | -0.109 |
| AI complex 500d (2y) cumulative run | 0.503 |
| Drawdown from 250d high | -0.213 |
| Drawdown from 500d high | -0.213 |
| AI complex breadth (% positive 20d) | 0.273 |
| AI complex 20d return dispersion | 0.099 |
| Cross-sectional 20d return skewness | 0.026 |
| AI share of tracked dollar volume (20d) | 0.702 |
| AI complex vs SPY 60d excess | -0.096 |
| AI complex vs equal-weight S&P 60d | -0.169 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.073 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.138 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.129 |
| Power/utilities theme momentum 60d | 0.038 |
| BTC momentum 30d (risk appetite) | -0.390 |
| US HY credit spread OAS (%) | 3.80 |
| US IG credit spread OAS (%) | 0.990 |
| HY - IG credit compression (%) | 2.81 |
| HY spread change 5d (pts) | 0.170 |
| HYG vs LQD 20d credit appetite | -0.021 |
| Credit spread data as-of | 2026-12-11 |
| VIX close | 22.53 |
| VIX3M (3-month implied vol) | 23.67 |
| VIX / VIX3M term ratio | 0.952 |
| VVIX (vol-of-vol) | 103.93 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.719 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.029 |
| US 10Y yield (%) | 4.90 |
| US 10Y TIPS real yield (%) | 2.80 |
| US 10Y inflation breakeven (%) | 2.09 |
| US 10Y-2Y yield curve spread (%) | 0.140 |
| Chicago Fed NFCI financial conditions | -0.422 |
| SOFR overnight funding rate (%) | 4.13 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.688 |
| Kritzman standardized AR Shift (sigma) | 0.605 |
| Causal Mahalanobis Turbulence (20d MA) | 1.28 |
| Pollet-Wilson average pairwise corr (20d) | 0.628 |
| Idiosyncratic volatility (20d) | 0.481 |
| PSY HC1-BSADF exuberance statistic | -0.767 |
| PSY BSADF 95% wild-bootstrap threshold | 0.683 |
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
| Days since fundamentals quarter-end | 75 |
| HN AI-bubble story count (7d) | 1.00 |
| HN bubble share of AI stories (7d) | 0.003 |
| Wikipedia 'AI bubble' views (7d) | 3.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.564 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.636 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.234 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.670 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1431 |  0.2442 |       -0.0045 |     0.6816 |     0.506 |      0.576 |     0.517 |   0.6052 |    -0.355 |   0.6387 |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1431 |  0.2439 |       -0.0032 |     0.681  |     0.491 |      0.584 |     0.376 |   0.7072 |     0.987 |   0.1617 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1431 |  0.244  |       -0.0036 |     0.6813 |     0.482 |      0.584 |     0.761 |   0.4468 |    -1.621 |   0.9475 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1431 |  0.2437 |       -0.0025 |     0.6807 |     0.49  |      0.59  |     0.405 |   0.6856 |     1.174 |   0.1202 |
| AI_complex_dir_5d     | Causal_Climatology   |    1431 |  0.2431 |        0      |     0.6795 |     0.5   |      0.591 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1431 |  0.25   |       -0.0282 |     0.6931 |     0.5   |      0.591 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1415 |  0.242  |       -0.0002 |     0.6876 |     0.477 |      0.643 |     0.009 |   0.9931 |     2.199 |   0.0139 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1415 |  0.2449 |       -0.0125 |     0.6913 |     0.467 |      0.625 |     0.36  |   0.7189 |     1.062 |   0.1441 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1415 |  0.2434 |       -0.0062 |     0.6895 |     0.43  |      0.645 |     0.316 |   0.7519 |    -0.078 |   0.531  |
| AI_complex_dir_21d    | Ensemble_Blend       |    1415 |  0.2418 |        0.0002 |     0.686  |     0.446 |      0.652 |    -0.012 |   0.9908 |     3.722 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1415 |  0.2419 |        0      |     0.6848 |     0.5   |      0.645 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1415 |  0.25   |       -0.0335 |     0.6931 |     0.5   |      0.645 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1415 |  0.1427 |        0.0595 |     0.4846 |     0.562 |      0.826 |    -1.357 |   0.1748 |     4.249 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1415 |  0.1441 |        0.0501 |     0.4782 |     0.553 |      0.82  |    -0.806 |   0.4202 |     2.803 |   0.0025 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1415 |  0.148  |        0.0249 |     0.4971 |     0.499 |      0.825 |    -0.834 |   0.4044 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1415 |  0.1446 |        0.047  |     0.4878 |     0.534 |      0.825 |    -1.292 |   0.1963 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1415 |  0.1518 |        0      |     0.51   |     0.5   |      0.825 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1415 |  0.1447 |        0.0466 |     0.4653 |     0.5   |      0.825 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1415 |  0.2486 |        0.005  |     0.6986 |     0.468 |      0.62  |    -0.211 |   0.8326 |     2.496 |   0.0063 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1415 |  0.2502 |       -0.0016 |     0.7    |     0.456 |      0.603 |     0.055 |   0.9559 |     0.349 |   0.3636 |
| AI_complex_excess_21d | RandomForest_Shallow |    1415 |  0.2537 |       -0.0157 |     0.7084 |     0.415 |      0.61  |     0.898 |   0.369  |    -0.064 |   0.5256 |
| AI_complex_excess_21d | Ensemble_Blend       |    1415 |  0.2504 |       -0.0022 |     0.7014 |     0.442 |      0.609 |     0.119 |   0.9055 |     0.026 |   0.4895 |
| AI_complex_excess_21d | Causal_Climatology   |    1415 |  0.2498 |        0      |     0.6997 |     0.5   |      0.621 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1415 |  0.25   |       -0.0007 |     0.6931 |     0.5   |      0.621 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-14, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             386.44 |      32    |         25.42 |    1.22  |     1.729 |             -32.35 |    0.989 |           1.53 | 0.998  | 0.9671 |
| AI_Complex_BuyHold     |             402.7  |      32.76 |         30.1  |    1.092 |     1.549 |             -39.24 |    0.835 |           0    | 0.9953 | 0.9953 |
| SPY_Benchmark          |              93.1  |      12.24 |         16.92 |    0.767 |     1.05  |             -24.5  |    0.5   |           0    | 0.9668 | 0.9668 |

## Alerts
- Ice zone (24/100): extreme pessimism often marks late-stage selloffs
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 467 | total=72599 start=2026-11-29 new_days=1 src=yfinance |
| fred | ok | 1625 | total=10679 latest={'breakeven_10y': '2026-12-11', 'hy_oas': '2026-12-11', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 71 | total=1444 latest=2026-12-14 arxiv=436330 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |  14 |  0.5344 | -1.1377 |      0     |
| AI_complex_dir_21d  | p_constant |  14 |  0.25   |  0      |      0     |
| AI_complex_dir_5d   | p_model    | 107 |  0.2768 | -0.1073 |      0.336 |
| AI_complex_dir_5d   | p_constant | 107 |  0.25   |  0      |      0.43  |
| AI_complex_tail_21d | p_model    |  14 |  0.4205 |  0.0047 |      0.429 |
| AI_complex_tail_21d | p_constant |  14 |  0.4225 |  0      |      0.429 |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*