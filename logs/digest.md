# BubbleWatch Daily Research Digest — 2026-12-15 20:07 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **23/100** (frost) | Tactical 250d v3: **0/100** — pillar coverage 100%
- **Regime:** `distribution` — short-term momentum rolled over while above deep-bear zone (HMM stress 100%)
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **56%** | P(AI up 21d): **63%** | P(21d tail <= -5%): **22%** (5d OOS Brier 0.2439 vs clim 0.2434, DM p=0.7079, asof 2026-12-15)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-15 |
| Structural bubble temperature (0-100) | 23.20 |
| Tactical 250d oscillator v3 (0-100) | 0.000 |
| Temperature change vs 1wk ago (pts) | -3.80 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | -0.062 |
| AI complex momentum 60d | -0.210 |
| AI complex momentum 126d (6m) | -0.111 |
| AI complex 500d (2y) cumulative run | 0.454 |
| Drawdown from 250d high | -0.231 |
| Drawdown from 500d high | -0.231 |
| AI complex breadth (% positive 20d) | 0.318 |
| AI complex 20d return dispersion | 0.106 |
| Cross-sectional 20d return skewness | -0.093 |
| AI share of tracked dollar volume (20d) | 0.702 |
| AI complex vs SPY 60d excess | -0.108 |
| AI complex vs equal-weight S&P 60d | -0.196 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.088 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.164 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.131 |
| Power/utilities theme momentum 60d | 0.038 |
| BTC momentum 30d (risk appetite) | -0.407 |
| US HY credit spread OAS (%) | 3.85 |
| US IG credit spread OAS (%) | 1.01 |
| HY - IG credit compression (%) | 2.84 |
| HY spread change 5d (pts) | 0.250 |
| HYG vs LQD 20d credit appetite | -0.021 |
| Credit spread data as-of | 2026-12-14 |
| VIX close | 24.45 |
| VIX3M (3-month implied vol) | 25.09 |
| VIX / VIX3M term ratio | 0.975 |
| VVIX (vol-of-vol) | 101.56 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.719 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.021 |
| US 10Y yield (%) | 4.84 |
| US 10Y TIPS real yield (%) | 2.79 |
| US 10Y inflation breakeven (%) | 2.08 |
| US 10Y-2Y yield curve spread (%) | 0.140 |
| Chicago Fed NFCI financial conditions | -0.422 |
| SOFR overnight funding rate (%) | 4.14 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.687 |
| Kritzman standardized AR Shift (sigma) | 0.625 |
| Causal Mahalanobis Turbulence (20d MA) | 1.34 |
| Pollet-Wilson average pairwise corr (20d) | 0.591 |
| Idiosyncratic volatility (20d) | 0.484 |
| PSY HC1-BSADF exuberance statistic | -0.618 |
| PSY BSADF 95% wild-bootstrap threshold | 0.700 |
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
| Days since fundamentals quarter-end | 76 |
| HN AI-bubble story count (7d) | 1.00 |
| HN bubble share of AI stories (7d) | 0.003 |
| Wikipedia 'AI bubble' views (7d) | 4.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.563 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.634 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.217 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.690 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1432 |  0.2444 |       -0.0044 |     0.682  |     0.506 |      0.575 |     0.507 |   0.612  |    -0.379 |   0.6475 |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1432 |  0.2441 |       -0.0029 |     0.6813 |     0.492 |      0.583 |     0.35  |   0.7264 |     0.963 |   0.1679 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1432 |  0.2442 |       -0.0033 |     0.6816 |     0.483 |      0.583 |     0.699 |   0.4848 |    -1.63  |   0.9484 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1432 |  0.2439 |       -0.0023 |     0.681  |     0.491 |      0.589 |     0.375 |   0.7079 |     1.157 |   0.1236 |
| AI_complex_dir_5d     | Causal_Climatology   |    1432 |  0.2434 |        0      |     0.6799 |     0.5   |      0.59  |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1432 |  0.25   |       -0.0273 |     0.6931 |     0.5   |      0.59  |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1416 |  0.2421 |       -0.0002 |     0.6879 |     0.477 |      0.643 |     0.006 |   0.995  |     2.19  |   0.0143 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1416 |  0.2451 |       -0.0124 |     0.6916 |     0.467 |      0.624 |     0.359 |   0.7196 |     1.05  |   0.1469 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1416 |  0.2436 |       -0.0062 |     0.6898 |     0.43  |      0.644 |     0.316 |   0.7517 |    -0.079 |   0.5316 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1416 |  0.242  |        0.0003 |     0.6863 |     0.446 |      0.651 |    -0.013 |   0.9897 |     3.717 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1416 |  0.2421 |        0      |     0.6851 |     0.5   |      0.645 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1416 |  0.25   |       -0.0328 |     0.6931 |     0.5   |      0.645 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1416 |  0.1431 |        0.0598 |     0.4853 |     0.563 |      0.826 |    -1.368 |   0.1712 |     4.237 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1416 |  0.1445 |        0.0504 |     0.479  |     0.554 |      0.819 |    -0.814 |   0.4158 |     2.791 |   0.0026 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1416 |  0.1484 |        0.0251 |     0.498  |     0.5   |      0.825 |    -0.843 |   0.3994 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1416 |  0.145  |        0.0473 |     0.4886 |     0.535 |      0.825 |    -1.303 |   0.1926 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1416 |  0.1522 |        0      |     0.5111 |     0.5   |      0.825 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1416 |  0.1451 |        0.0465 |     0.4663 |     0.5   |      0.825 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1416 |  0.2487 |        0.005  |     0.6989 |     0.468 |      0.619 |    -0.214 |   0.8307 |     2.486 |   0.0065 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1416 |  0.2504 |       -0.0016 |     0.7003 |     0.456 |      0.602 |     0.054 |   0.9572 |     0.338 |   0.3675 |
| AI_complex_excess_21d | RandomForest_Shallow |    1416 |  0.2539 |       -0.0157 |     0.7087 |     0.415 |      0.609 |     0.897 |   0.3695 |    -0.072 |   0.5285 |
| AI_complex_excess_21d | Ensemble_Blend       |    1416 |  0.2505 |       -0.0022 |     0.7017 |     0.442 |      0.609 |     0.117 |   0.9072 |     0.019 |   0.4926 |
| AI_complex_excess_21d | Causal_Climatology   |    1416 |  0.25   |        0      |     0.6999 |     0.5   |      0.621 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1416 |  0.25   |       -0.0001 |     0.6931 |     0.5   |      0.621 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-15, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             378.26 |      31.58 |         25.43 |    1.207 |     1.711 |             -32.34 |    0.976 |           1.53 | 0.9978 | 0.9649 |
| AI_Complex_BuyHold     |             391.51 |      32.21 |         30.08 |    1.079 |     1.53  |             -39.24 |    0.821 |           0    | 0.9949 | 0.9949 |
| SPY_Benchmark          |              88.57 |      11.77 |         16.92 |    0.742 |     1.017 |             -24.5  |    0.48  |           0    | 0.9622 | 0.9622 |

## Alerts
- Ice zone (23/100): extreme pessimism often marks late-stage selloffs
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 508 | total=72641 start=2026-11-30 new_days=1 src=yfinance |
| fred | ok | 1629 | total=10686 latest={'breakeven_10y': '2026-12-14', 'hy_oas': '2026-12-14', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 71 | total=1445 latest=2026-12-15 arxiv=437180 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |  17 |  0.5391 | -1.1565 |      0     |
| AI_complex_dir_21d  | p_constant |  17 |  0.25   |  0      |      0     |
| AI_complex_dir_5d   | p_model    | 108 |  0.2788 | -0.1153 |      0.324 |
| AI_complex_dir_5d   | p_constant | 108 |  0.25   |  0      |      0.417 |
| AI_complex_tail_21d | p_model    |  17 |  0.4679 |  0.0159 |      0.353 |
| AI_complex_tail_21d | p_constant |  17 |  0.4754 |  0      |      0.353 |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*