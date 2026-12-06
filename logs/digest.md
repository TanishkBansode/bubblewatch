# BubbleWatch Daily Research Digest — 2026-12-06 08:39 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **28/100** (cool) | Tactical 250d v3: **3/100** — pillar coverage 100%
- **Regime:** `distribution` — statistical HMM volatility turbulence (100%) with softening momentum
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **58%** | P(AI up 21d): **68%** | P(21d tail <= -5%): **19%** (5d OOS Brier 0.2434 vs clim 0.2428, DM p=0.6563, asof 2026-12-04)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-04 |
| Structural bubble temperature (0-100) | 28.30 |
| Tactical 250d oscillator v3 (0-100) | 3.20 |
| Temperature change vs 1wk ago (pts) | 0.300 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | 0.014 |
| AI complex momentum 60d | -0.134 |
| AI complex momentum 126d (6m) | -0.086 |
| AI complex 500d (2y) cumulative run | 0.533 |
| Drawdown from 250d high | -0.203 |
| Drawdown from 500d high | -0.203 |
| AI complex breadth (% positive 20d) | 0.636 |
| AI complex 20d return dispersion | 0.138 |
| Cross-sectional 20d return skewness | -0.058 |
| AI share of tracked dollar volume (20d) | 0.719 |
| AI complex vs SPY 60d excess | -0.087 |
| AI complex vs equal-weight S&P 60d | -0.157 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.070 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.125 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.084 |
| Power/utilities theme momentum 60d | 0.013 |
| BTC momentum 30d (risk appetite) | -0.442 |
| US HY credit spread OAS (%) | 3.48 |
| US IG credit spread OAS (%) | 0.930 |
| HY - IG credit compression (%) | 2.55 |
| HY spread change 5d (pts) | -0.200 |
| HYG vs LQD 20d credit appetite | 0.001 |
| Credit spread data as-of | 2026-12-03 |
| VIX close | 21.67 |
| VIX3M (3-month implied vol) | 22.54 |
| VIX / VIX3M term ratio | 0.961 |
| VVIX (vol-of-vol) | 101.44 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.763 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.032 |
| US 10Y yield (%) | 5.02 |
| US 10Y TIPS real yield (%) | 2.95 |
| US 10Y inflation breakeven (%) | 2.11 |
| US 10Y-2Y yield curve spread (%) | 0.220 |
| Chicago Fed NFCI financial conditions | -0.407 |
| SOFR overnight funding rate (%) | 3.93 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.687 |
| Kritzman standardized AR Shift (sigma) | 0.373 |
| Causal Mahalanobis Turbulence (20d MA) | 1.45 |
| Pollet-Wilson average pairwise corr (20d) | 0.650 |
| Idiosyncratic volatility (20d) | 0.502 |
| PSY HC1-BSADF exuberance statistic | -0.718 |
| PSY BSADF 95% wild-bootstrap threshold | 0.956 |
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
| NVDA revenue YoY (%) | 105.90 |
| NVDA GAAP gross margin (%) | 75.00 |
| NVDA days inventory outstanding (DIO) | 119.70 |
| NVDA YoY deceleration QoQ (pts) | 20.60 |
| Fundamentals anchor quarter | 2026Q3 |
| Days since fundamentals quarter-end | 67 |
| HN AI-bubble story count (7d) | 2.00 |
| HN bubble share of AI stories (7d) | 0.005 |
| Wikipedia 'AI bubble' views (7d) | 13.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.585 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.678 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.189 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.725 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1425 |  0.2439 |       -0.0048 |     0.6811 |     0.505 |      0.578 |     0.556 |   0.578  |    -0.317 |   0.6244 |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1425 |  0.2436 |       -0.0036 |     0.6805 |     0.491 |      0.586 |     0.425 |   0.6708 |     1.028 |   0.1521 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1425 |  0.2437 |       -0.0037 |     0.6807 |     0.481 |      0.586 |     0.793 |   0.4278 |    -1.607 |   0.9459 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1425 |  0.2434 |       -0.0027 |     0.6801 |     0.489 |      0.592 |     0.445 |   0.6563 |     1.201 |   0.1149 |
| AI_complex_dir_5d     | Causal_Climatology   |    1425 |  0.2428 |        0      |     0.6787 |     0.5   |      0.593 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1425 |  0.25   |       -0.0298 |     0.6931 |     0.5   |      0.593 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1409 |  0.2411 |       -0.0009 |     0.6859 |     0.475 |      0.646 |     0.033 |   0.9738 |     2.252 |   0.0122 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1409 |  0.2441 |       -0.0131 |     0.6895 |     0.467 |      0.627 |     0.376 |   0.707  |     1.136 |   0.1281 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1409 |  0.2423 |       -0.0057 |     0.6871 |     0.432 |      0.647 |     0.287 |   0.774  |    -0.068 |   0.5271 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1409 |  0.2408 |        0.0002 |     0.684  |     0.446 |      0.654 |    -0.01  |   0.9924 |     3.749 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1409 |  0.2409 |        0      |     0.6827 |     0.5   |      0.648 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1409 |  0.25   |       -0.0378 |     0.6931 |     0.5   |      0.648 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1409 |  0.1415 |        0.0584 |     0.4818 |     0.559 |      0.828 |    -1.316 |   0.1882 |     4.296 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1409 |  0.1428 |        0.0494 |     0.4752 |     0.552 |      0.822 |    -0.783 |   0.4335 |     2.847 |   0.0022 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1409 |  0.1466 |        0.0242 |     0.494  |     0.496 |      0.828 |    -0.799 |   0.4244 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1409 |  0.1433 |        0.0462 |     0.4849 |     0.53  |      0.828 |    -1.253 |   0.2102 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1409 |  0.1503 |        0      |     0.5064 |     0.5   |      0.828 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1409 |  0.1432 |        0.0469 |     0.4617 |     0.5   |      0.828 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1409 |  0.2481 |        0.0045 |     0.6977 |     0.467 |      0.622 |    -0.19  |   0.849  |     2.542 |   0.0055 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1409 |  0.2497 |       -0.002  |     0.699  |     0.456 |      0.605 |     0.069 |   0.9449 |     0.396 |   0.3462 |
| AI_complex_excess_21d | RandomForest_Shallow |    1409 |  0.2532 |       -0.0158 |     0.7073 |     0.415 |      0.612 |     0.899 |   0.3689 |    -0.031 |   0.5126 |
| AI_complex_excess_21d | Ensemble_Blend       |    1409 |  0.2499 |       -0.0025 |     0.7003 |     0.442 |      0.611 |     0.132 |   0.8947 |     0.061 |   0.4757 |
| AI_complex_excess_21d | Causal_Climatology   |    1409 |  0.2492 |        0      |     0.6985 |     0.5   |      0.623 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1409 |  0.25   |       -0.0031 |     0.6931 |     0.5   |      0.623 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-04, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             389.32 |      32.29 |         25.46 |    1.227 |     1.739 |             -32.35 |    0.998 |           1.53 | 0.9981 | 0.9679 |
| AI_Complex_BuyHold     |             409.27 |      33.22 |         30.07 |    1.105 |     1.568 |             -39.24 |    0.847 |           0    | 0.9956 | 0.9956 |
| SPY_Benchmark          |              97.86 |      12.78 |         16.9  |    0.796 |     1.093 |             -24.5  |    0.522 |           0    | 0.9714 | 0.9714 |

## Alerts
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 386 | total=72345 start=2026-11-21 new_days=1 src=yfinance |
| fred | ok | 1625 | total=10639 latest={'breakeven_10y': '2026-12-04', 'hy_oas': '2026-12-03', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 71 | total=1436 latest=2026-12-06 arxiv=433203 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |   6 |  0.4907 | -0.9626 |      0     |
| AI_complex_dir_21d  | p_constant |   6 |  0.25   |  0      |      0     |
| AI_complex_dir_5d   | p_model    | 100 |  0.2746 | -0.0983 |      0.35  |
| AI_complex_dir_5d   | p_constant | 100 |  0.25   |  0      |      0.45  |
| AI_complex_tail_21d | p_model    |   6 |  0.5199 | -0.0628 |      0.333 |
| AI_complex_tail_21d | p_constant |   6 |  0.4892 |  0      |      0.333 |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*