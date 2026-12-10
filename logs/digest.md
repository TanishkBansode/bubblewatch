# BubbleWatch Daily Research Digest — 2026-12-10 15:09 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **27/100** (cool) | Tactical 250d v3: **5/100** — pillar coverage 100%
- **Regime:** `distribution` — short-term momentum rolled over while above deep-bear zone (HMM stress 100%)
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **57%** | P(AI up 21d): **64%** | P(21d tail <= -5%): **22%** (5d OOS Brier 0.2437 vs clim 0.2431, DM p=0.682, asof 2026-12-10)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-10 |
| Structural bubble temperature (0-100) | 27.30 |
| Tactical 250d oscillator v3 (0-100) | 4.80 |
| Temperature change vs 1wk ago (pts) | -3.10 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | -0.094 |
| AI complex momentum 60d | -0.142 |
| AI complex momentum 126d (6m) | -0.071 |
| AI complex 500d (2y) cumulative run | 0.522 |
| Drawdown from 250d high | -0.210 |
| Drawdown from 500d high | -0.210 |
| AI complex breadth (% positive 20d) | 0.136 |
| AI complex 20d return dispersion | 0.100 |
| Cross-sectional 20d return skewness | 0.032 |
| AI share of tracked dollar volume (20d) | 0.714 |
| AI complex vs SPY 60d excess | -0.086 |
| AI complex vs equal-weight S&P 60d | -0.147 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.061 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.124 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.087 |
| Power/utilities theme momentum 60d | 0.051 |
| BTC momentum 30d (risk appetite) | -0.416 |
| US HY credit spread OAS (%) | 3.60 |
| US IG credit spread OAS (%) | 0.950 |
| HY - IG credit compression (%) | 2.65 |
| HY spread change 5d (pts) | 0.120 |
| HYG vs LQD 20d credit appetite | -0.012 |
| Credit spread data as-of | 2026-12-08 |
| VIX close | 20.34 |
| VIX3M (3-month implied vol) | 21.91 |
| VIX / VIX3M term ratio | 0.928 |
| VVIX (vol-of-vol) | 99.50 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.730 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.037 |
| US 10Y yield (%) | 4.99 |
| US 10Y TIPS real yield (%) | 2.88 |
| US 10Y inflation breakeven (%) | 2.11 |
| US 10Y-2Y yield curve spread (%) | 0.140 |
| Chicago Fed NFCI financial conditions | -0.422 |
| SOFR overnight funding rate (%) | 3.91 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.689 |
| Kritzman standardized AR Shift (sigma) | 0.535 |
| Causal Mahalanobis Turbulence (20d MA) | 1.28 |
| Pollet-Wilson average pairwise corr (20d) | 0.597 |
| Idiosyncratic volatility (20d) | 0.486 |
| PSY HC1-BSADF exuberance statistic | -0.754 |
| PSY BSADF 95% wild-bootstrap threshold | 0.796 |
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
| Days since fundamentals quarter-end | 71 |
| HN AI-bubble story count (7d) | 3.00 |
| HN bubble share of AI stories (7d) | 0.009 |
| Wikipedia 'AI bubble' views (7d) | 8.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.567 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.639 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.220 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.671 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1429 |  0.2442 |       -0.0045 |     0.6816 |     0.506 |      0.576 |     0.52  |   0.6028 |    -0.352 |   0.6377 |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1429 |  0.2439 |       -0.0032 |     0.681  |     0.491 |      0.584 |     0.38  |   0.7036 |     0.99  |   0.161  |
| AI_complex_dir_5d     | RandomForest_Shallow |    1429 |  0.244  |       -0.0036 |     0.6813 |     0.481 |      0.584 |     0.767 |   0.443  |    -1.62  |   0.9474 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1429 |  0.2437 |       -0.0025 |     0.6806 |     0.49  |      0.591 |     0.41  |   0.682  |     1.176 |   0.1198 |
| AI_complex_dir_5d     | Causal_Climatology   |    1429 |  0.2431 |        0      |     0.6794 |     0.5   |      0.591 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1429 |  0.25   |       -0.0283 |     0.6931 |     0.5   |      0.591 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1413 |  0.2417 |       -0.0004 |     0.687  |     0.476 |      0.644 |     0.015 |   0.988  |     2.217 |   0.0133 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1413 |  0.2446 |       -0.0127 |     0.6907 |     0.467 |      0.626 |     0.364 |   0.7158 |     1.086 |   0.1386 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1413 |  0.243  |       -0.0061 |     0.6888 |     0.431 |      0.645 |     0.311 |   0.756  |    -0.074 |   0.5297 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1413 |  0.2415 |        0.0002 |     0.6853 |     0.446 |      0.653 |    -0.01  |   0.992  |     3.731 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1413 |  0.2416 |        0      |     0.6841 |     0.5   |      0.646 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1413 |  0.25   |       -0.0349 |     0.6931 |     0.5   |      0.646 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1413 |  0.142  |        0.0589 |     0.483  |     0.56  |      0.827 |    -1.335 |   0.1817 |     4.275 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1413 |  0.1434 |        0.0497 |     0.4765 |     0.553 |      0.821 |    -0.793 |   0.4277 |     2.827 |   0.0023 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1413 |  0.1472 |        0.0246 |     0.4953 |     0.498 |      0.827 |    -0.818 |   0.4136 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1413 |  0.1439 |        0.0466 |     0.4861 |     0.532 |      0.827 |    -1.272 |   0.2032 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1413 |  0.1509 |        0      |     0.508  |     0.5   |      0.827 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1413 |  0.1439 |        0.0467 |     0.4633 |     0.5   |      0.827 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1413 |  0.2483 |        0.0048 |     0.6981 |     0.468 |      0.621 |    -0.205 |   0.8376 |     2.517 |   0.0059 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1413 |  0.25   |       -0.0017 |     0.6995 |     0.456 |      0.604 |     0.059 |   0.9526 |     0.37  |   0.3557 |
| AI_complex_excess_21d | RandomForest_Shallow |    1413 |  0.2535 |       -0.0157 |     0.7079 |     0.415 |      0.611 |     0.895 |   0.3705 |    -0.049 |   0.5197 |
| AI_complex_excess_21d | Ensemble_Blend       |    1413 |  0.2501 |       -0.0023 |     0.7009 |     0.442 |      0.61  |     0.121 |   0.9034 |     0.042 |   0.4832 |
| AI_complex_excess_21d | Causal_Climatology   |    1413 |  0.2496 |        0      |     0.6991 |     0.5   |      0.622 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1413 |  0.25   |       -0.0018 |     0.6931 |     0.5   |      0.622 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-10, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             386.73 |      32.06 |         25.43 |    1.222 |     1.732 |             -32.35 |    0.991 |           1.53 | 0.998  | 0.9673 |
| AI_Complex_BuyHold     |             404.38 |      32.89 |         30.05 |    1.097 |     1.557 |             -39.24 |    0.838 |           0    | 0.9954 | 0.9954 |
| SPY_Benchmark          |              94.87 |      12.44 |         16.89 |    0.779 |     1.07  |             -24.5  |    0.508 |           0    | 0.9688 | 0.9688 |

## Alerts
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 468 | total=72513 start=2026-11-25 new_days=1 src=yfinance |
| fred | ok | 1631 | total=10663 latest={'breakeven_10y': '2026-12-09', 'hy_oas': '2026-12-08', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 71 | total=1440 latest=2026-12-10 arxiv=435455 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |  12 |  0.5465 | -1.186  |      0     |
| AI_complex_dir_21d  | p_constant |  12 |  0.25   |  0      |      0     |
| AI_complex_dir_5d   | p_model    | 103 |  0.2759 | -0.1036 |      0.34  |
| AI_complex_dir_5d   | p_constant | 103 |  0.25   |  0      |      0.437 |
| AI_complex_tail_21d | p_model    |  12 |  0.3833 | -0.0289 |      0.5   |
| AI_complex_tail_21d | p_constant |  12 |  0.3725 |  0      |      0.5   |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*