# BubbleWatch Daily Research Digest — 2026-12-09 12:27 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **27/100** (cool) | Tactical 250d v3: **4/100** — pillar coverage 100%
- **Regime:** `distribution` — short-term momentum rolled over while above deep-bear zone (HMM stress 100%)
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **57%** | P(AI up 21d): **66%** | P(21d tail <= -5%): **20%** (5d OOS Brier 0.2436 vs clim 0.2429, DM p=0.6639, asof 2026-12-08)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-08 |
| Structural bubble temperature (0-100) | 26.70 |
| Tactical 250d oscillator v3 (0-100) | 4.10 |
| Temperature change vs 1wk ago (pts) | -3.30 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | -0.074 |
| AI complex momentum 60d | -0.147 |
| AI complex momentum 126d (6m) | -0.095 |
| AI complex 500d (2y) cumulative run | 0.514 |
| Drawdown from 250d high | -0.217 |
| Drawdown from 500d high | -0.217 |
| AI complex breadth (% positive 20d) | 0.227 |
| AI complex 20d return dispersion | 0.094 |
| Cross-sectional 20d return skewness | -0.155 |
| AI share of tracked dollar volume (20d) | 0.720 |
| AI complex vs SPY 60d excess | -0.093 |
| AI complex vs equal-weight S&P 60d | -0.154 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.061 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.125 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.108 |
| Power/utilities theme momentum 60d | 0.047 |
| BTC momentum 30d (risk appetite) | -0.409 |
| US HY credit spread OAS (%) | 3.63 |
| US IG credit spread OAS (%) | 0.960 |
| HY - IG credit compression (%) | 2.67 |
| HY spread change 5d (pts) | 0.120 |
| HYG vs LQD 20d credit appetite | -0.003 |
| Credit spread data as-of | 2026-12-07 |
| VIX close | 21.83 |
| VIX3M (3-month implied vol) | 22.82 |
| VIX / VIX3M term ratio | 0.957 |
| VVIX (vol-of-vol) | 100.78 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.745 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.029 |
| US 10Y yield (%) | 5.00 |
| US 10Y TIPS real yield (%) | 2.89 |
| US 10Y inflation breakeven (%) | 2.13 |
| US 10Y-2Y yield curve spread (%) | 0.180 |
| Chicago Fed NFCI financial conditions | -0.407 |
| SOFR overnight funding rate (%) | 3.91 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.688 |
| Kritzman standardized AR Shift (sigma) | 0.455 |
| Causal Mahalanobis Turbulence (20d MA) | 1.33 |
| Pollet-Wilson average pairwise corr (20d) | 0.614 |
| Idiosyncratic volatility (20d) | 0.490 |
| PSY HC1-BSADF exuberance statistic | -0.653 |
| PSY BSADF 95% wild-bootstrap threshold | 0.455 |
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
| Days since fundamentals quarter-end | 70 |
| HN AI-bubble story count (7d) | 4.00 |
| HN bubble share of AI stories (7d) | 0.011 |
| Wikipedia 'AI bubble' views (7d) | 9.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.575 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.659 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.195 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.693 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1427 |  0.2441 |       -0.0047 |     0.6814 |     0.505 |      0.577 |     0.542 |   0.588  |    -0.335 |   0.6311 |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1427 |  0.2438 |       -0.0034 |     0.6808 |     0.491 |      0.585 |     0.408 |   0.683  |     1.009 |   0.1565 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1427 |  0.2438 |       -0.0037 |     0.681  |     0.481 |      0.585 |     0.793 |   0.428  |    -1.613 |   0.9467 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1427 |  0.2436 |       -0.0027 |     0.6804 |     0.489 |      0.591 |     0.435 |   0.6639 |     1.188 |   0.1174 |
| AI_complex_dir_5d     | Causal_Climatology   |    1427 |  0.2429 |        0      |     0.6791 |     0.5   |      0.592 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1427 |  0.25   |       -0.0291 |     0.6931 |     0.5   |      0.592 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1411 |  0.2414 |       -0.0006 |     0.6865 |     0.476 |      0.645 |     0.023 |   0.9813 |     2.234 |   0.0127 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1411 |  0.2443 |       -0.0129 |     0.6901 |     0.467 |      0.627 |     0.371 |   0.711  |     1.111 |   0.1333 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1411 |  0.2427 |       -0.0059 |     0.6879 |     0.432 |      0.646 |     0.299 |   0.7647 |    -0.071 |   0.5284 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1411 |  0.2412 |        0.0002 |     0.6846 |     0.446 |      0.653 |    -0.01  |   0.9921 |     3.74  |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1411 |  0.2412 |        0      |     0.6834 |     0.5   |      0.647 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1411 |  0.25   |       -0.0363 |     0.6931 |     0.5   |      0.647 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1411 |  0.1413 |        0.0583 |     0.4814 |     0.559 |      0.828 |    -1.313 |   0.189  |     4.301 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1411 |  0.1427 |        0.0493 |     0.4748 |     0.552 |      0.822 |    -0.782 |   0.4343 |     2.852 |   0.0022 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1411 |  0.1465 |        0.0241 |     0.4936 |     0.496 |      0.828 |    -0.797 |   0.4256 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1411 |  0.1432 |        0.0461 |     0.4844 |     0.53  |      0.828 |    -1.25  |   0.2112 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1411 |  0.1501 |        0      |     0.5059 |     0.5   |      0.828 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1411 |  0.1431 |        0.0469 |     0.4612 |     0.5   |      0.828 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1411 |  0.2481 |        0.0046 |     0.6977 |     0.468 |      0.622 |    -0.195 |   0.8457 |     2.538 |   0.0056 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1411 |  0.2498 |       -0.0019 |     0.6991 |     0.456 |      0.605 |     0.066 |   0.9475 |     0.391 |   0.3478 |
| AI_complex_excess_21d | RandomForest_Shallow |    1411 |  0.2532 |       -0.0158 |     0.7073 |     0.415 |      0.612 |     0.898 |   0.3691 |    -0.034 |   0.5137 |
| AI_complex_excess_21d | Ensemble_Blend       |    1411 |  0.2499 |       -0.0025 |     0.7004 |     0.442 |      0.611 |     0.129 |   0.8972 |     0.058 |   0.4769 |
| AI_complex_excess_21d | Causal_Climatology   |    1411 |  0.2493 |        0      |     0.6985 |     0.5   |      0.623 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1411 |  0.25   |       -0.0029 |     0.6931 |     0.5   |      0.623 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-08, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             382.44 |      31.91 |         25.48 |    1.215 |     1.722 |             -32.35 |    0.986 |           1.53 | 0.9979 | 0.966  |
| AI_Complex_BuyHold     |             399.88 |      32.73 |         30.06 |    1.093 |     1.551 |             -39.24 |    0.834 |           0    | 0.9953 | 0.9953 |
| SPY_Benchmark          |              96.85 |      12.66 |         16.89 |    0.79  |     1.085 |             -24.5  |    0.517 |           0    | 0.9705 | 0.9705 |

## Alerts
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 428 | total=72431 start=2026-11-24 new_days=1 src=yfinance |
| fred | ok | 1626 | total=10653 latest={'breakeven_10y': '2026-12-08', 'hy_oas': '2026-12-07', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 71 | total=1439 latest=2026-12-09 arxiv=435042 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |  10 |  0.5494 | -1.1977 |      0     |
| AI_complex_dir_21d  | p_constant |  10 |  0.25   |  0      |      0     |
| AI_complex_dir_5d   | p_model    | 101 |  0.275  | -0.1001 |      0.347 |
| AI_complex_dir_5d   | p_constant | 101 |  0.25   |  0      |      0.446 |
| AI_complex_tail_21d | p_model    |  10 |  0.3161 | -0.0449 |      0.6   |
| AI_complex_tail_21d | p_constant |  10 |  0.3025 |  0      |      0.6   |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*