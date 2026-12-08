# BubbleWatch Daily Research Digest — 2026-12-08 11:44 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **28/100** (cool) | Tactical 250d v3: **2/100** — pillar coverage 100%
- **Regime:** `distribution` — short-term momentum rolled over while above deep-bear zone (HMM stress 100%)
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **58%** | P(AI up 21d): **67%** | P(21d tail <= -5%): **19%** (5d OOS Brier 0.2435 vs clim 0.2429, DM p=0.6619, asof 2026-12-07)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-07 |
| Structural bubble temperature (0-100) | 27.60 |
| Tactical 250d oscillator v3 (0-100) | 2.00 |
| Temperature change vs 1wk ago (pts) | -0.900 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | -0.037 |
| AI complex momentum 60d | -0.172 |
| AI complex momentum 126d (6m) | -0.120 |
| AI complex 500d (2y) cumulative run | 0.479 |
| Drawdown from 250d high | -0.222 |
| Drawdown from 500d high | -0.222 |
| AI complex breadth (% positive 20d) | 0.409 |
| AI complex 20d return dispersion | 0.115 |
| Cross-sectional 20d return skewness | -0.431 |
| AI share of tracked dollar volume (20d) | 0.725 |
| AI complex vs SPY 60d excess | -0.123 |
| AI complex vs equal-weight S&P 60d | -0.184 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.061 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.155 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.106 |
| Power/utilities theme momentum 60d | -0.003 |
| BTC momentum 30d (risk appetite) | -0.415 |
| US HY credit spread OAS (%) | 3.55 |
| US IG credit spread OAS (%) | 0.940 |
| HY - IG credit compression (%) | 2.61 |
| HY spread change 5d (pts) | -0.050 |
| HYG vs LQD 20d credit appetite | -0.001 |
| Credit spread data as-of | 2026-12-04 |
| VIX close | 23.26 |
| VIX3M (3-month implied vol) | 23.80 |
| VIX / VIX3M term ratio | 0.977 |
| VVIX (vol-of-vol) | 105.57 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.754 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.025 |
| US 10Y yield (%) | 5.00 |
| US 10Y TIPS real yield (%) | 2.90 |
| US 10Y inflation breakeven (%) | 2.12 |
| US 10Y-2Y yield curve spread (%) | 0.220 |
| Chicago Fed NFCI financial conditions | -0.407 |
| SOFR overnight funding rate (%) | 3.91 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.688 |
| Kritzman standardized AR Shift (sigma) | 0.416 |
| Causal Mahalanobis Turbulence (20d MA) | 1.43 |
| Pollet-Wilson average pairwise corr (20d) | 0.640 |
| Idiosyncratic volatility (20d) | 0.502 |
| PSY HC1-BSADF exuberance statistic | -0.604 |
| PSY BSADF 95% wild-bootstrap threshold | 1.15 |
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
| Days since fundamentals quarter-end | 69 |
| HN AI-bubble story count (7d) | 3.00 |
| HN bubble share of AI stories (7d) | 0.008 |
| Wikipedia 'AI bubble' views (7d) | 11.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.581 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.672 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.187 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.710 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1426 |  0.244  |       -0.0047 |     0.6812 |     0.505 |      0.577 |     0.545 |   0.5856 |    -0.326 |   0.6278 |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1426 |  0.2437 |       -0.0035 |     0.6806 |     0.491 |      0.586 |     0.416 |   0.6771 |     1.018 |   0.1543 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1426 |  0.2438 |       -0.0037 |     0.6809 |     0.481 |      0.586 |     0.793 |   0.4276 |    -1.61  |   0.9463 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1426 |  0.2435 |       -0.0027 |     0.6802 |     0.489 |      0.592 |     0.437 |   0.6619 |     1.194 |   0.1161 |
| AI_complex_dir_5d     | Causal_Climatology   |    1426 |  0.2429 |        0      |     0.6789 |     0.5   |      0.593 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1426 |  0.25   |       -0.0294 |     0.6931 |     0.5   |      0.593 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1410 |  0.2413 |       -0.0008 |     0.6862 |     0.476 |      0.645 |     0.029 |   0.977  |     2.243 |   0.0124 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1410 |  0.2442 |       -0.0131 |     0.6898 |     0.467 |      0.627 |     0.374 |   0.7086 |     1.123 |   0.1307 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1410 |  0.2425 |       -0.0058 |     0.6875 |     0.432 |      0.647 |     0.294 |   0.7689 |    -0.07  |   0.5277 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1410 |  0.241  |        0.0002 |     0.6843 |     0.446 |      0.654 |    -0.009 |   0.9927 |     3.744 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1410 |  0.2411 |        0      |     0.683  |     0.5   |      0.648 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1410 |  0.25   |       -0.0371 |     0.6931 |     0.5   |      0.648 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1410 |  0.1414 |        0.0584 |     0.4816 |     0.559 |      0.828 |    -1.315 |   0.1885 |     4.298 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1410 |  0.1428 |        0.0494 |     0.475  |     0.552 |      0.822 |    -0.783 |   0.4339 |     2.85  |   0.0022 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1410 |  0.1465 |        0.0242 |     0.4938 |     0.496 |      0.828 |    -0.798 |   0.4249 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1410 |  0.1432 |        0.0462 |     0.4846 |     0.53  |      0.828 |    -1.252 |   0.2106 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1410 |  0.1502 |        0      |     0.5061 |     0.5   |      0.828 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1410 |  0.1431 |        0.0469 |     0.4615 |     0.5   |      0.828 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1410 |  0.2482 |        0.0047 |     0.6979 |     0.468 |      0.621 |    -0.2   |   0.8418 |     2.532 |   0.0057 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1410 |  0.2498 |       -0.0018 |     0.6992 |     0.457 |      0.604 |     0.062 |   0.9507 |     0.385 |   0.3502 |
| AI_complex_excess_21d | RandomForest_Shallow |    1410 |  0.2533 |       -0.0158 |     0.7076 |     0.415 |      0.611 |     0.898 |   0.369  |    -0.039 |   0.5155 |
| AI_complex_excess_21d | Ensemble_Blend       |    1410 |  0.25   |       -0.0024 |     0.7006 |     0.442 |      0.611 |     0.126 |   0.8995 |     0.053 |   0.4788 |
| AI_complex_excess_21d | Causal_Climatology   |    1410 |  0.2494 |        0      |     0.6987 |     0.5   |      0.623 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1410 |  0.25   |       -0.0025 |     0.6931 |     0.5   |      0.623 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-07, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             380.13 |      31.82 |         25.49 |    1.212 |     1.718 |             -32.34 |    0.984 |           1.53 | 0.9979 | 0.9654 |
| AI_Complex_BuyHold     |             397.04 |      32.63 |         30.07 |    1.09  |     1.547 |             -39.24 |    0.832 |           0    | 0.9951 | 0.9951 |
| SPY_Benchmark          |              97.86 |      12.77 |         16.89 |    0.796 |     1.092 |             -24.5  |    0.521 |           0    | 0.9714 | 0.9714 |

## Alerts
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 418 | total=72388 start=2026-11-23 new_days=1 src=yfinance |
| fred | ok | 1626 | total=10646 latest={'breakeven_10y': '2026-12-07', 'hy_oas': '2026-12-04', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 71 | total=1438 latest=2026-12-08 arxiv=434541 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |   7 |  0.523  | -1.0922 |      0     |
| AI_complex_dir_21d  | p_constant |   7 |  0.25   |  0      |      0     |
| AI_complex_dir_5d   | p_model    | 100 |  0.2746 | -0.0983 |      0.35  |
| AI_complex_dir_5d   | p_constant | 100 |  0.25   |  0      |      0.45  |
| AI_complex_tail_21d | p_model    |   7 |  0.4463 | -0.0562 |      0.429 |
| AI_complex_tail_21d | p_constant |   7 |  0.4225 |  0      |      0.429 |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*