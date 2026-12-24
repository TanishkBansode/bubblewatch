# BubbleWatch Daily Research Digest — 2026-12-24 07:11 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **26/100** (cool) | Tactical 250d v3: **11/100** — pillar coverage 100%
- **Regime:** `distribution` — statistical HMM volatility turbulence (100%) with softening momentum
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **54%** | P(AI up 21d): **64%** | P(21d tail <= -5%): **27%** (5d OOS Brier 0.2437 vs clim 0.2431, DM p=0.6936, asof 2026-12-23)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-23 |
| Structural bubble temperature (0-100) | 26.30 |
| Tactical 250d oscillator v3 (0-100) | 11.40 |
| Temperature change vs 1wk ago (pts) | 4.50 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | 0.093 |
| AI complex momentum 60d | -0.123 |
| AI complex momentum 126d (6m) | 0.001 |
| AI complex 500d (2y) cumulative run | 0.618 |
| Drawdown from 250d high | -0.158 |
| Drawdown from 500d high | -0.158 |
| AI complex breadth (% positive 20d) | 0.773 |
| AI complex 20d return dispersion | 0.154 |
| Cross-sectional 20d return skewness | -0.080 |
| AI share of tracked dollar volume (20d) | 0.717 |
| AI complex vs SPY 60d excess | -0.070 |
| AI complex vs equal-weight S&P 60d | -0.138 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.068 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.169 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.091 |
| Power/utilities theme momentum 60d | 0.162 |
| BTC momentum 30d (risk appetite) | -0.360 |
| US HY credit spread OAS (%) | 3.58 |
| US IG credit spread OAS (%) | 0.970 |
| HY - IG credit compression (%) | 2.61 |
| HY spread change 5d (pts) | -0.310 |
| HYG vs LQD 20d credit appetite | 0.004 |
| Credit spread data as-of | 2026-12-22 |
| VIX close | 15.68 |
| VIX3M (3-month implied vol) | 19.16 |
| VIX / VIX3M term ratio | 0.818 |
| VVIX (vol-of-vol) | 81.53 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.559 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.015 |
| US 10Y yield (%) | 5.03 |
| US 10Y TIPS real yield (%) | 2.86 |
| US 10Y inflation breakeven (%) | 2.17 |
| US 10Y-2Y yield curve spread (%) | 0.170 |
| Chicago Fed NFCI financial conditions | -0.438 |
| SOFR overnight funding rate (%) | 4.17 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.692 |
| Kritzman standardized AR Shift (sigma) | 0.766 |
| Causal Mahalanobis Turbulence (20d MA) | 0.718 |
| Pollet-Wilson average pairwise corr (20d) | 0.495 |
| Idiosyncratic volatility (20d) | 0.392 |
| PSY HC1-BSADF exuberance statistic | -1.21 |
| PSY BSADF 95% wild-bootstrap threshold | 0.900 |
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
| Days since fundamentals quarter-end | 85 |
| HN AI-bubble story count (7d) | 2.00 |
| HN bubble share of AI stories (7d) | 0.005 |
| Wikipedia 'AI bubble' views (7d) | 1.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.542 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.636 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.271 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.685 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1438 |  0.2442 |       -0.0044 |     0.6816 |     0.506 |      0.576 |     0.509 |   0.6109 |    -0.357 |   0.6395 |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1438 |  0.2439 |       -0.0031 |     0.681  |     0.492 |      0.584 |     0.369 |   0.7124 |     0.985 |   0.1623 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1438 |  0.244  |       -0.0035 |     0.6813 |     0.482 |      0.584 |     0.746 |   0.4556 |    -1.622 |   0.9476 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1438 |  0.2437 |       -0.0024 |     0.6807 |     0.491 |      0.59  |     0.394 |   0.6936 |     1.172 |   0.1205 |
| AI_complex_dir_5d     | Causal_Climatology   |    1438 |  0.2431 |        0      |     0.6795 |     0.5   |      0.591 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1438 |  0.25   |       -0.0282 |     0.6931 |     0.5   |      0.591 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1422 |  0.2418 |       -0.0002 |     0.6871 |     0.477 |      0.643 |     0.007 |   0.9944 |     2.205 |   0.0137 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1422 |  0.2447 |       -0.0124 |     0.6908 |     0.467 |      0.625 |     0.36  |   0.7189 |     1.071 |   0.1421 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1422 |  0.2432 |       -0.0063 |     0.6891 |     0.43  |      0.645 |     0.32  |   0.7491 |    -0.076 |   0.5305 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1422 |  0.2417 |        0.0002 |     0.6856 |     0.445 |      0.652 |    -0.011 |   0.9913 |     3.725 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1422 |  0.2417 |        0      |     0.6843 |     0.5   |      0.646 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1422 |  0.25   |       -0.0343 |     0.6931 |     0.5   |      0.646 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1422 |  0.1426 |        0.0594 |     0.4841 |     0.563 |      0.826 |    -1.361 |   0.1734 |     4.253 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1422 |  0.144  |        0.0501 |     0.4778 |     0.554 |      0.82  |    -0.808 |   0.4191 |     2.806 |   0.0025 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1422 |  0.1479 |        0.0247 |     0.4967 |     0.499 |      0.826 |    -0.832 |   0.4055 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1422 |  0.1445 |        0.0469 |     0.4874 |     0.534 |      0.826 |    -1.294 |   0.1956 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1422 |  0.1516 |        0      |     0.5096 |     0.5   |      0.826 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1422 |  0.1446 |        0.0464 |     0.465  |     0.5   |      0.826 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1422 |  0.2482 |        0.0047 |     0.6978 |     0.468 |      0.621 |    -0.199 |   0.8421 |     2.523 |   0.0058 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1422 |  0.2499 |       -0.002  |     0.6992 |     0.456 |      0.604 |     0.068 |   0.9461 |     0.377 |   0.3532 |
| AI_complex_excess_21d | RandomForest_Shallow |    1422 |  0.2533 |       -0.0159 |     0.7076 |     0.415 |      0.611 |     0.912 |   0.3615 |    -0.045 |   0.5178 |
| AI_complex_excess_21d | Ensemble_Blend       |    1422 |  0.25   |       -0.0025 |     0.7006 |     0.442 |      0.61  |     0.133 |   0.8944 |     0.047 |   0.4812 |
| AI_complex_excess_21d | Causal_Climatology   |    1422 |  0.2494 |        0      |     0.6987 |     0.5   |      0.622 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1422 |  0.25   |       -0.0025 |     0.6931 |     0.5   |      0.622 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-23, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             411.1  |      32.96 |         25.52 |    1.245 |     1.767 |             -32.34 |    1.019 |           1.53 | 0.9984 | 0.9717 |
| AI_Complex_BuyHold     |             438.04 |      34.16 |         30.17 |    1.125 |     1.601 |             -39.24 |    0.871 |           0    | 0.9963 | 0.9963 |
| SPY_Benchmark          |              99.59 |      12.83 |         16.97 |    0.796 |     1.093 |             -24.5  |    0.524 |           0    | 0.9719 | 0.9719 |

## Alerts
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 466 | total=72896 start=2026-12-09 new_days=1 src=yfinance |
| fred | ok | 1633 | total=10733 latest={'breakeven_10y': '2026-12-23', 'hy_oas': '2026-12-22', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 73 | total=1454 latest=2026-12-24 arxiv=440902 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |  25 |  0.4392 | -0.7566 |      0.16  |
| AI_complex_dir_21d  | p_constant |  25 |  0.25   |  0      |      0.28  |
| AI_complex_dir_5d   | p_model    | 116 |  0.2729 | -0.0914 |      0.371 |
| AI_complex_dir_5d   | p_constant | 116 |  0.25   |  0      |      0.457 |
| AI_complex_tail_21d | p_model    |  25 |  0.328  |  0.0075 |      0.56  |
| AI_complex_tail_21d | p_constant |  25 |  0.3305 |  0      |      0.56  |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*