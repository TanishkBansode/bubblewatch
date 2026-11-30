# BubbleWatch Daily Research Digest — 2026-11-30 09:36 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **27/100** (cool) | Tactical 250d v3: **6/100** — pillar coverage 100%
- **Regime:** `distribution` — short-term momentum rolled over while above deep-bear zone (HMM stress 100%)
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **56%** | P(AI up 21d): **67%** | P(21d tail <= -5%): **20%** (5d OOS Brier 0.2438 vs clim 0.2431, DM p=0.6372, asof 2026-11-27)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-11-27 |
| Structural bubble temperature (0-100) | 27.20 |
| Tactical 250d oscillator v3 (0-100) | 6.50 |
| Temperature change vs 1wk ago (pts) | 0.300 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | -0.142 |
| AI complex momentum 60d | -0.136 |
| AI complex momentum 126d (6m) | -0.134 |
| AI complex 500d (2y) cumulative run | 0.606 |
| Drawdown from 250d high | -0.215 |
| Drawdown from 500d high | -0.215 |
| AI complex breadth (% positive 20d) | 0.136 |
| AI complex 20d return dispersion | 0.118 |
| Cross-sectional 20d return skewness | -0.203 |
| AI share of tracked dollar volume (20d) | 0.709 |
| AI complex vs SPY 60d excess | -0.081 |
| AI complex vs equal-weight S&P 60d | -0.129 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.048 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.106 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.114 |
| Power/utilities theme momentum 60d | -0.023 |
| BTC momentum 30d (risk appetite) | -0.271 |
| US HY credit spread OAS (%) | 3.77 |
| US IG credit spread OAS (%) | 0.990 |
| HY - IG credit compression (%) | 2.78 |
| HY spread change 5d (pts) | 0.250 |
| HYG vs LQD 20d credit appetite | -0.009 |
| Credit spread data as-of | 2026-11-26 |
| VIX close | 23.81 |
| VIX3M (3-month implied vol) | 23.82 |
| VIX / VIX3M term ratio | 1.000 |
| VVIX (vol-of-vol) | 107.84 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.806 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.029 |
| US 10Y yield (%) | 4.94 |
| US 10Y TIPS real yield (%) | 2.73 |
| US 10Y inflation breakeven (%) | 2.15 |
| US 10Y-2Y yield curve spread (%) | 0.250 |
| Chicago Fed NFCI financial conditions | -0.444 |
| SOFR overnight funding rate (%) | 3.95 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.683 |
| Kritzman standardized AR Shift (sigma) | 0.208 |
| Causal Mahalanobis Turbulence (20d MA) | 1.78 |
| Pollet-Wilson average pairwise corr (20d) | 0.636 |
| Idiosyncratic volatility (20d) | 0.558 |
| PSY HC1-BSADF exuberance statistic | -0.385 |
| PSY BSADF 95% wild-bootstrap threshold | 0.897 |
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
| Days since fundamentals quarter-end | 61 |
| HN AI-bubble story count (7d) | 12.00 |
| HN bubble share of AI stories (7d) | 0.040 |
| Wikipedia 'AI bubble' views (7d) | 6.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.556 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.668 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.205 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.670 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1420 |  0.2443 |       -0.0051 |     0.6818 |     0.503 |      0.576 |     0.585 |   0.5584 |    -0.348 |   0.6359 |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1420 |  0.244  |       -0.0036 |     0.6811 |     0.489 |      0.585 |     0.427 |   0.6694 |     0.996 |   0.1597 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1420 |  0.244  |       -0.0038 |     0.6813 |     0.48  |      0.585 |     0.808 |   0.4189 |    -1.618 |   0.9472 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1420 |  0.2438 |       -0.0029 |     0.6808 |     0.488 |      0.591 |     0.472 |   0.6372 |     1.179 |   0.1191 |
| AI_complex_dir_5d     | Causal_Climatology   |    1420 |  0.2431 |        0      |     0.6793 |     0.5   |      0.592 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1420 |  0.25   |       -0.0285 |     0.6931 |     0.5   |      0.592 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1404 |  0.2404 |       -0.0015 |     0.6845 |     0.474 |      0.648 |     0.056 |   0.9551 |     2.297 |   0.0108 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1404 |  0.2434 |       -0.0139 |     0.6882 |     0.467 |      0.63  |     0.396 |   0.6922 |     1.198 |   0.1155 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1404 |  0.2412 |       -0.0046 |     0.6847 |     0.436 |      0.65  |     0.234 |   0.8149 |    -0.06  |   0.5238 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1404 |  0.24   |        0.0004 |     0.6821 |     0.448 |      0.657 |    -0.019 |   0.9852 |     3.772 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1404 |  0.2401 |        0      |     0.6809 |     0.5   |      0.65  |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1404 |  0.25   |       -0.0414 |     0.6931 |     0.5   |      0.65  |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1404 |  0.1405 |        0.0579 |     0.4797 |     0.556 |      0.83  |    -1.291 |   0.1966 |     4.329 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1404 |  0.1418 |        0.0493 |     0.4728 |     0.552 |      0.823 |    -0.773 |   0.4396 |     2.88  |   0.002  |
| AI_complex_tail_21d   | RandomForest_Shallow |    1404 |  0.1455 |        0.0245 |     0.4913 |     0.497 |      0.829 |    -0.801 |   0.4232 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1404 |  0.1423 |        0.0462 |     0.4824 |     0.529 |      0.829 |    -1.238 |   0.2156 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1404 |  0.1492 |        0      |     0.5038 |     0.5   |      0.829 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1404 |  0.1422 |        0.0471 |     0.459  |     0.5   |      0.829 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1404 |  0.2476 |        0.0037 |     0.6967 |     0.466 |      0.624 |    -0.154 |   0.8776 |     2.595 |   0.0047 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1404 |  0.2492 |       -0.0025 |     0.6979 |     0.456 |      0.607 |     0.087 |   0.9311 |     0.449 |   0.3267 |
| AI_complex_excess_21d | RandomForest_Shallow |    1404 |  0.2524 |       -0.0154 |     0.7056 |     0.417 |      0.614 |     0.873 |   0.3829 |     0.006 |   0.4976 |
| AI_complex_excess_21d | Ensemble_Blend       |    1404 |  0.2492 |       -0.0027 |     0.699  |     0.442 |      0.613 |     0.143 |   0.8859 |     0.101 |   0.4599 |
| AI_complex_excess_21d | Causal_Climatology   |    1404 |  0.2485 |        0      |     0.697  |     0.5   |      0.625 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1404 |  0.25   |       -0.0059 |     0.6931 |     0.5   |      0.625 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-11-27, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             382.94 |      32.11 |         25.48 |    1.221 |     1.729 |             -32.34 |    0.993 |           1.53 | 0.998  | 0.9665 |
| AI_Complex_BuyHold     |             401.68 |      33    |         30.02 |    1.101 |     1.562 |             -39.24 |    0.841 |           0    | 0.9954 | 0.9954 |
| SPY_Benchmark          |              97.93 |      12.83 |         16.91 |    0.798 |     1.097 |             -24.5  |    0.524 |           0    | 0.9716 | 0.9716 |

## Alerts
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 387 | total=72135 start=2026-11-15 new_days=1 src=yfinance |
| fred | ok | 1625 | total=10603 latest={'breakeven_10y': '2026-11-27', 'hy_oas': '2026-11-26', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 69 | total=1430 latest=2026-11-30 arxiv=430758 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target            | model      |   n |   brier |     bss |   accuracy |
|:------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_5d | p_model    |  90 |  0.2856 | -0.1426 |      0.289 |
| AI_complex_dir_5d | p_constant |  90 |  0.25   |  0      |      0.389 |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*