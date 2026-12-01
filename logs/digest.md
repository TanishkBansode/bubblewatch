# BubbleWatch Daily Research Digest — 2026-12-01 17:08 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **29/100** (cool) | Tactical 250d v3: **8/100** — pillar coverage 100%
- **Regime:** `distribution` — short-term momentum rolled over while above deep-bear zone (HMM stress 100%)
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **57%** | P(AI up 21d): **68%** | P(21d tail <= -5%): **20%** (5d OOS Brier 0.2436 vs clim 0.243, DM p=0.6481, asof 2026-12-01)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-01 |
| Structural bubble temperature (0-100) | 28.90 |
| Tactical 250d oscillator v3 (0-100) | 8.50 |
| Temperature change vs 1wk ago (pts) | 0.900 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | -0.032 |
| AI complex momentum 60d | -0.127 |
| AI complex momentum 126d (6m) | -0.132 |
| AI complex 500d (2y) cumulative run | 0.635 |
| Drawdown from 250d high | -0.179 |
| Drawdown from 500d high | -0.179 |
| AI complex breadth (% positive 20d) | 0.409 |
| AI complex 20d return dispersion | 0.096 |
| Cross-sectional 20d return skewness | 0.072 |
| AI share of tracked dollar volume (20d) | 0.713 |
| AI complex vs SPY 60d excess | -0.077 |
| AI complex vs equal-weight S&P 60d | -0.118 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.041 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.095 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.083 |
| Power/utilities theme momentum 60d | -0.012 |
| BTC momentum 30d (risk appetite) | -0.259 |
| US HY credit spread OAS (%) | 3.60 |
| US IG credit spread OAS (%) | 0.960 |
| HY - IG credit compression (%) | 2.64 |
| HY spread change 5d (pts) | -0.030 |
| HYG vs LQD 20d credit appetite | 0.000 |
| Credit spread data as-of | 2026-11-30 |
| VIX close | 19.72 |
| VIX3M (3-month implied vol) | 21.12 |
| VIX / VIX3M term ratio | 0.934 |
| VVIX (vol-of-vol) | 92.96 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.786 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.043 |
| US 10Y yield (%) | 5.06 |
| US 10Y TIPS real yield (%) | 2.79 |
| US 10Y inflation breakeven (%) | 2.15 |
| US 10Y-2Y yield curve spread (%) | 0.190 |
| Chicago Fed NFCI financial conditions | -0.444 |
| SOFR overnight funding rate (%) | 4.03 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.684 |
| Kritzman standardized AR Shift (sigma) | 0.266 |
| Causal Mahalanobis Turbulence (20d MA) | 1.77 |
| Pollet-Wilson average pairwise corr (20d) | 0.609 |
| Idiosyncratic volatility (20d) | 0.558 |
| PSY HC1-BSADF exuberance statistic | -0.794 |
| PSY BSADF 95% wild-bootstrap threshold | 0.703 |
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
| Days since fundamentals quarter-end | 62 |
| HN AI-bubble story count (7d) | 6.00 |
| HN bubble share of AI stories (7d) | 0.022 |
| Wikipedia 'AI bubble' views (7d) | 6.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.566 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.677 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.200 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.708 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1422 |  0.2442 |       -0.005  |     0.6815 |     0.504 |      0.577 |     0.568 |   0.5698 |    -0.335 |   0.6313 |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1422 |  0.2438 |       -0.0036 |     0.6808 |     0.49  |      0.585 |     0.422 |   0.6731 |     1.008 |   0.1566 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1422 |  0.2439 |       -0.0038 |     0.6811 |     0.48  |      0.585 |     0.8   |   0.4236 |    -1.614 |   0.9467 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1422 |  0.2436 |       -0.0028 |     0.6805 |     0.489 |      0.591 |     0.456 |   0.6481 |     1.188 |   0.1174 |
| AI_complex_dir_5d     | Causal_Climatology   |    1422 |  0.243  |        0      |     0.6791 |     0.5   |      0.592 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1422 |  0.25   |       -0.029  |     0.6931 |     0.5   |      0.592 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1406 |  0.2407 |       -0.0012 |     0.6851 |     0.475 |      0.647 |     0.046 |   0.9634 |     2.279 |   0.0113 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1406 |  0.2437 |       -0.0136 |     0.6887 |     0.467 |      0.629 |     0.387 |   0.6986 |     1.173 |   0.1204 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1406 |  0.2416 |       -0.0052 |     0.6858 |     0.434 |      0.649 |     0.262 |   0.7933 |    -0.063 |   0.5251 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1406 |  0.2403 |        0.0003 |     0.6829 |     0.447 |      0.656 |    -0.013 |   0.9898 |     3.763 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1406 |  0.2404 |        0      |     0.6816 |     0.5   |      0.649 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1406 |  0.25   |       -0.04   |     0.6931 |     0.5   |      0.649 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1406 |  0.1413 |        0.0583 |     0.4814 |     0.558 |      0.829 |    -1.309 |   0.1906 |     4.303 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1406 |  0.1426 |        0.0494 |     0.4747 |     0.552 |      0.822 |    -0.781 |   0.4349 |     2.854 |   0.0022 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1406 |  0.1464 |        0.0242 |     0.4935 |     0.496 |      0.828 |    -0.795 |   0.4267 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1406 |  0.1431 |        0.0461 |     0.4844 |     0.53  |      0.828 |    -1.247 |   0.2125 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1406 |  0.15   |        0      |     0.5059 |     0.5   |      0.828 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1406 |  0.143  |        0.047  |     0.4611 |     0.5   |      0.828 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1406 |  0.2478 |        0.004  |     0.6971 |     0.466 |      0.623 |    -0.169 |   0.8656 |     2.574 |   0.005  |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1406 |  0.2494 |       -0.0024 |     0.6983 |     0.456 |      0.606 |     0.08  |   0.936  |     0.428 |   0.3345 |
| AI_complex_excess_21d | RandomForest_Shallow |    1406 |  0.2527 |       -0.0158 |     0.7064 |     0.416 |      0.613 |     0.893 |   0.372  |    -0.009 |   0.5036 |
| AI_complex_excess_21d | Ensemble_Blend       |    1406 |  0.2495 |       -0.0027 |     0.6996 |     0.442 |      0.612 |     0.143 |   0.8862 |     0.085 |   0.4662 |
| AI_complex_excess_21d | Causal_Climatology   |    1406 |  0.2488 |        0      |     0.6976 |     0.5   |      0.624 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1406 |  0.25   |       -0.0048 |     0.6931 |     0.5   |      0.624 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-01, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             399.88 |      32.87 |         25.45 |    1.245 |     1.764 |             -32.35 |    1.016 |           1.53 | 0.9983 | 0.9705 |
| AI_Complex_BuyHold     |             424.59 |      34    |         30.03 |    1.125 |     1.598 |             -39.24 |    0.867 |           0    | 0.9962 | 0.9962 |
| SPY_Benchmark          |             100.61 |      13.08 |         16.9  |    0.812 |     1.115 |             -24.5  |    0.534 |           0    | 0.9737 | 0.9737 |

## Alerts
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 468 | total=72217 start=2026-11-16 new_days=1 src=yfinance |
| fred | ok | 1628 | total=10614 latest={'breakeven_10y': '2026-11-30', 'hy_oas': '2026-11-30', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 67 | total=1431 latest=2026-12-01 arxiv=431740 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |   3 |  0.6157 | -1.4629 |      0     |
| AI_complex_dir_21d  | p_constant |   3 |  0.25   |  0      |      0     |
| AI_complex_dir_5d   | p_model    |  94 |  0.278  | -0.112  |      0.319 |
| AI_complex_dir_5d   | p_constant |  94 |  0.25   |  0      |      0.415 |
| AI_complex_tail_21d | p_model    |   3 |  0.8275 | -0.1453 |      0     |
| AI_complex_tail_21d | p_constant |   3 |  0.7225 |  0      |      0     |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*