# BubbleWatch Daily Research Digest — 2026-12-26 07:04 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **28/100** (cool) | Tactical 250d v3: **12/100** — pillar coverage 100%
- **Regime:** `distribution` — statistical HMM volatility turbulence (100%) with softening momentum
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **54%** | P(AI up 21d): **64%** | P(21d tail <= -5%): **26%** (5d OOS Brier 0.2437 vs clim 0.2431, DM p=0.6869, asof 2026-12-24)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-24 |
| Structural bubble temperature (0-100) | 27.70 |
| Tactical 250d oscillator v3 (0-100) | 12.00 |
| Temperature change vs 1wk ago (pts) | 3.40 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | 0.109 |
| AI complex momentum 60d | -0.120 |
| AI complex momentum 126d (6m) | 0.011 |
| AI complex 500d (2y) cumulative run | 0.629 |
| Drawdown from 250d high | -0.154 |
| Drawdown from 500d high | -0.154 |
| AI complex breadth (% positive 20d) | 0.773 |
| AI complex 20d return dispersion | 0.152 |
| Cross-sectional 20d return skewness | -0.076 |
| AI share of tracked dollar volume (20d) | 0.718 |
| AI complex vs SPY 60d excess | -0.077 |
| AI complex vs equal-weight S&P 60d | -0.150 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.073 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.182 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.091 |
| Power/utilities theme momentum 60d | 0.185 |
| BTC momentum 30d (risk appetite) | -0.335 |
| US HY credit spread OAS (%) | 3.55 |
| US IG credit spread OAS (%) | 0.960 |
| HY - IG credit compression (%) | 2.59 |
| HY spread change 5d (pts) | -0.160 |
| HYG vs LQD 20d credit appetite | 0.011 |
| Credit spread data as-of | 2026-12-23 |
| VIX close | 14.82 |
| VIX3M (3-month implied vol) | 18.71 |
| VIX / VIX3M term ratio | 0.792 |
| VVIX (vol-of-vol) | 79.12 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.514 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.007 |
| US 10Y yield (%) | 5.03 |
| US 10Y TIPS real yield (%) | 2.86 |
| US 10Y inflation breakeven (%) | 2.17 |
| US 10Y-2Y yield curve spread (%) | 0.190 |
| Chicago Fed NFCI financial conditions | -0.438 |
| SOFR overnight funding rate (%) | 4.19 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.692 |
| Kritzman standardized AR Shift (sigma) | 0.790 |
| Causal Mahalanobis Turbulence (20d MA) | 0.678 |
| Pollet-Wilson average pairwise corr (20d) | 0.503 |
| Idiosyncratic volatility (20d) | 0.386 |
| PSY HC1-BSADF exuberance statistic | -1.23 |
| PSY BSADF 95% wild-bootstrap threshold | 0.574 |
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
| Days since fundamentals quarter-end | 87 |
| HN AI-bubble story count (7d) | 1.00 |
| HN bubble share of AI stories (7d) | 0.002 |
| Wikipedia 'AI bubble' views (7d) | 2.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.541 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.645 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.262 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.693 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1439 |  0.2442 |       -0.0044 |     0.6815 |     0.506 |      0.576 |     0.514 |   0.6074 |    -0.351 |   0.6372 |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1439 |  0.2439 |       -0.0032 |     0.6809 |     0.491 |      0.584 |     0.378 |   0.7052 |     0.991 |   0.1607 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1439 |  0.244  |       -0.0036 |     0.6812 |     0.482 |      0.584 |     0.761 |   0.4467 |    -1.619 |   0.9473 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1439 |  0.2437 |       -0.0025 |     0.6806 |     0.49  |      0.591 |     0.403 |   0.6869 |     1.177 |   0.1197 |
| AI_complex_dir_5d     | Causal_Climatology   |    1439 |  0.2431 |        0      |     0.6794 |     0.5   |      0.591 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1439 |  0.25   |       -0.0284 |     0.6931 |     0.5   |      0.591 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1423 |  0.2417 |       -0.0002 |     0.6869 |     0.477 |      0.644 |     0.007 |   0.994  |     2.21  |   0.0136 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1423 |  0.2446 |       -0.0124 |     0.6906 |     0.467 |      0.625 |     0.36  |   0.7191 |     1.077 |   0.1406 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1423 |  0.2431 |       -0.0063 |     0.6889 |     0.43  |      0.645 |     0.321 |   0.7483 |    -0.076 |   0.5301 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1423 |  0.2416 |        0.0002 |     0.6854 |     0.445 |      0.652 |    -0.01  |   0.9919 |     3.727 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1423 |  0.2416 |        0      |     0.6841 |     0.5   |      0.646 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1423 |  0.25   |       -0.0347 |     0.6931 |     0.5   |      0.646 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1423 |  0.1425 |        0.0593 |     0.4839 |     0.562 |      0.826 |    -1.359 |   0.174  |     4.255 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1423 |  0.1439 |        0.05   |     0.4776 |     0.554 |      0.82  |    -0.807 |   0.4199 |     2.809 |   0.0025 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1423 |  0.1478 |        0.0247 |     0.4965 |     0.499 |      0.826 |    -0.83  |   0.4065 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1423 |  0.1444 |        0.0468 |     0.4872 |     0.534 |      0.826 |    -1.292 |   0.1963 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1423 |  0.1515 |        0      |     0.5093 |     0.5   |      0.826 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1423 |  0.1445 |        0.0464 |     0.4648 |     0.5   |      0.826 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1423 |  0.2481 |        0.0047 |     0.6976 |     0.468 |      0.621 |    -0.199 |   0.8424 |     2.529 |   0.0057 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1423 |  0.2498 |       -0.002  |     0.699  |     0.456 |      0.604 |     0.068 |   0.946  |     0.383 |   0.3508 |
| AI_complex_excess_21d | RandomForest_Shallow |    1423 |  0.2533 |       -0.0159 |     0.7074 |     0.415 |      0.611 |     0.916 |   0.3599 |    -0.04  |   0.516  |
| AI_complex_excess_21d | Ensemble_Blend       |    1423 |  0.2499 |       -0.0025 |     0.7004 |     0.442 |      0.611 |     0.134 |   0.8931 |     0.052 |   0.4793 |
| AI_complex_excess_21d | Causal_Climatology   |    1423 |  0.2493 |        0      |     0.6985 |     0.5   |      0.623 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1423 |  0.25   |       -0.0029 |     0.6931 |     0.5   |      0.623 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-24, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             412.17 |      32.99 |         25.5  |    1.246 |     1.769 |             -32.35 |    1.02  |           1.53 | 0.9984 | 0.972  |
| AI_Complex_BuyHold     |             440.37 |      34.23 |         30.16 |    1.127 |     1.604 |             -39.24 |    0.873 |           0    | 0.9964 | 0.9964 |
| SPY_Benchmark          |             101.16 |      12.97 |         16.97 |    0.804 |     1.104 |             -24.5  |    0.53  |           0    | 0.9731 | 0.9731 |

## Alerts
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 425 | total=72939 start=2026-12-11 new_days=1 src=yfinance |
| fred | ok | 1629 | total=10739 latest={'breakeven_10y': '2026-12-24', 'hy_oas': '2026-12-23', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 73 | total=1456 latest=2026-12-26 arxiv=441269 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |  26 |  0.432  | -0.728  |      0.154 |
| AI_complex_dir_21d  | p_constant |  26 |  0.25   |  0      |      0.308 |
| AI_complex_dir_5d   | p_model    | 117 |  0.2723 | -0.0893 |      0.376 |
| AI_complex_dir_5d   | p_constant | 117 |  0.25   |  0      |      0.462 |
| AI_complex_tail_21d | p_model    |  26 |  0.3166 |  0.0063 |      0.577 |
| AI_complex_tail_21d | p_constant |  26 |  0.3187 |  0      |      0.577 |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*