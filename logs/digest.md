# BubbleWatch Daily Research Digest — 2026-12-04 01:50 UTC

## Verdict
- **Structural Bubble Temperature (v4):** **30/100** (cool) | Tactical 250d v3: **7/100** — pillar coverage 100%
- **Regime:** `distribution` — short-term momentum rolled over while above deep-bear zone (HMM stress 100%)
- **Walk-Forward Model (Ensemble_Blend)** P(AI up 5d): **57%** | P(AI up 21d): **67%** | P(21d tail <= -5%): **21%** (5d OOS Brier 0.2436 vs clim 0.2429, DM p=0.6509, asof 2026-12-02)

## Key indicators
| Indicator | Value |
|---|---|
| Market data as-of | 2026-12-02 |
| Structural bubble temperature (0-100) | 29.60 |
| Tactical 250d oscillator v3 (0-100) | 7.40 |
| Temperature change vs 1wk ago (pts) | 3.50 |
| Pillar coverage | 1.00 |
| AI complex momentum 20d | -0.049 |
| AI complex momentum 60d | -0.124 |
| AI complex momentum 126d (6m) | -0.114 |
| AI complex 500d (2y) cumulative run | 0.634 |
| Drawdown from 250d high | -0.173 |
| Drawdown from 500d high | -0.173 |
| AI complex breadth (% positive 20d) | 0.409 |
| AI complex 20d return dispersion | 0.106 |
| Cross-sectional 20d return skewness | 0.081 |
| AI share of tracked dollar volume (20d) | 0.714 |
| AI complex vs SPY 60d excess | -0.081 |
| AI complex vs equal-weight S&P 60d | -0.129 |
| Cap-vs-equal-weight spread 60d (concentration) | -0.048 |
| Semiconductors (SMH) vs QQQ 60d spread | -0.123 |
| Speculative tech (ARKK) vs SPY 60d spread | -0.086 |
| Power/utilities theme momentum 60d | 0.004 |
| BTC momentum 30d (risk appetite) | -0.290 |
| US HY credit spread OAS (%) | 3.48 |
| US IG credit spread OAS (%) | 0.940 |
| HY - IG credit compression (%) | 2.54 |
| HY spread change 5d (pts) | -0.240 |
| HYG vs LQD 20d credit appetite | -0.001 |
| Credit spread data as-of | 2026-12-02 |
| VIX close | 18.38 |
| VIX3M (3-month implied vol) | 20.25 |
| VIX / VIX3M term ratio | 0.908 |
| VVIX (vol-of-vol) | 86.95 |
| AI Yang-Zhang realized vol 20d (ann.) | 0.786 |
| SPY Variance Risk Premium (IV^2 - RV^2) | -0.048 |
| US 10Y yield (%) | 5.08 |
| US 10Y TIPS real yield (%) | 2.91 |
| US 10Y inflation breakeven (%) | 2.16 |
| US 10Y-2Y yield curve spread (%) | 0.210 |
| Chicago Fed NFCI financial conditions | -0.407 |
| SOFR overnight funding rate (%) | 3.99 |
| Kritzman Absorption Ratio (top-20% PCs) | 0.684 |
| Kritzman standardized AR Shift (sigma) | 0.300 |
| Causal Mahalanobis Turbulence (20d MA) | 1.74 |
| Pollet-Wilson average pairwise corr (20d) | 0.617 |
| Idiosyncratic volatility (20d) | 0.556 |
| PSY HC1-BSADF exuberance statistic | -0.858 |
| PSY BSADF 95% wild-bootstrap threshold | 0.568 |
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
| Days since fundamentals quarter-end | 65 |
| HN AI-bubble story count (7d) | 5.00 |
| HN bubble share of AI stories (7d) | 0.016 |
| Wikipedia 'AI bubble' views (7d) | 8.00 |

## Today's predictions (logged to ledger)
| Target | Horizon | Model P | Constant baseline | Note |
|---|---|---|---|---|
| AI_complex_dir_5d | 5d | 0.566 | 0.50 | walk-forward calibrated Ensemble_Blend; purged CV |
| AI_complex_dir_21d | 21d | 0.672 | 0.50 | 21-trading-day walk-forward calibrated direction forecast (~1 month) |
| AI_complex_tail_21d | 21d | 0.209 | 0.15 | 21-trading-day tail risk hazard: P(return <= -5%) |
| AI_complex_excess_21d | 21d | 0.708 | 0.50 | 21-trading-day relative alpha: P(AI complex beats SPY) |

## Walk-Forward Out-of-Sample Model Tournament
| target                | model                |   n_oos |   brier |   bss_vs_clim |   log_loss |   roc_auc |   accuracy |   dm_stat |     dm_p |   pt_stat |     pt_p |
|:----------------------|:---------------------|--------:|--------:|--------------:|-----------:|----------:|-----------:|----------:|---------:|----------:|---------:|
| AI_complex_dir_5d     | Logistic_L2          |    1423 |  0.2441 |       -0.0049 |     0.6814 |     0.504 |      0.577 |     0.564 |   0.5726 |    -0.329 |   0.629  |
| AI_complex_dir_5d     | Logistic_L1_Sparse   |    1423 |  0.2438 |       -0.0036 |     0.6807 |     0.49  |      0.585 |     0.423 |   0.6721 |     1.015 |   0.1551 |
| AI_complex_dir_5d     | RandomForest_Shallow |    1423 |  0.2438 |       -0.0038 |     0.6809 |     0.481 |      0.585 |     0.798 |   0.4249 |    -1.611 |   0.9464 |
| AI_complex_dir_5d     | Ensemble_Blend       |    1423 |  0.2436 |       -0.0028 |     0.6803 |     0.489 |      0.592 |     0.453 |   0.6509 |     1.192 |   0.1166 |
| AI_complex_dir_5d     | Causal_Climatology   |    1423 |  0.2429 |        0      |     0.679  |     0.5   |      0.592 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_5d     | Constant_0.50        |    1423 |  0.25   |       -0.0293 |     0.6931 |     0.5   |      0.592 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Logistic_L2          |    1407 |  0.2408 |       -0.0011 |     0.6853 |     0.475 |      0.647 |     0.042 |   0.9667 |     2.27  |   0.0116 |
| AI_complex_dir_21d    | Logistic_L1_Sparse   |    1407 |  0.2438 |       -0.0134 |     0.689  |     0.467 |      0.628 |     0.384 |   0.7013 |     1.16  |   0.1229 |
| AI_complex_dir_21d    | RandomForest_Shallow |    1407 |  0.2419 |       -0.0054 |     0.6862 |     0.433 |      0.648 |     0.271 |   0.7862 |    -0.065 |   0.5257 |
| AI_complex_dir_21d    | Ensemble_Blend       |    1407 |  0.2405 |        0.0002 |     0.6832 |     0.446 |      0.655 |    -0.011 |   0.9911 |     3.758 |   0.0001 |
| AI_complex_dir_21d    | Causal_Climatology   |    1407 |  0.2406 |        0      |     0.682  |     0.5   |      0.649 |   nan     | nan      |   nan     | nan      |
| AI_complex_dir_21d    | Constant_0.50        |    1407 |  0.25   |       -0.0392 |     0.6931 |     0.5   |      0.649 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Logistic_L2          |    1407 |  0.1412 |        0.0582 |     0.4812 |     0.558 |      0.829 |    -1.307 |   0.1912 |     4.306 |   0      |
| AI_complex_tail_21d   | Logistic_L1_Sparse   |    1407 |  0.1425 |        0.0494 |     0.4745 |     0.552 |      0.822 |    -0.78  |   0.4354 |     2.857 |   0.0021 |
| AI_complex_tail_21d   | RandomForest_Shallow |    1407 |  0.1463 |        0.0241 |     0.4933 |     0.495 |      0.828 |    -0.793 |   0.4279 |     0     |   1      |
| AI_complex_tail_21d   | Ensemble_Blend       |    1407 |  0.143  |        0.0461 |     0.4842 |     0.53  |      0.828 |    -1.245 |   0.2132 |     0     |   1      |
| AI_complex_tail_21d   | Causal_Climatology   |    1407 |  0.1499 |        0      |     0.5056 |     0.5   |      0.828 |   nan     | nan      |   nan     | nan      |
| AI_complex_tail_21d   | Constant_0.15        |    1407 |  0.1429 |        0.047  |     0.4609 |     0.5   |      0.828 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Logistic_L2          |    1407 |  0.2479 |        0.0042 |     0.6973 |     0.467 |      0.623 |    -0.176 |   0.86   |     2.563 |   0.0052 |
| AI_complex_excess_21d | Logistic_L1_Sparse   |    1407 |  0.2495 |       -0.0023 |     0.6986 |     0.456 |      0.606 |     0.078 |   0.9375 |     0.417 |   0.3384 |
| AI_complex_excess_21d | RandomForest_Shallow |    1407 |  0.2529 |       -0.0158 |     0.7067 |     0.415 |      0.613 |     0.896 |   0.3701 |    -0.017 |   0.5066 |
| AI_complex_excess_21d | Ensemble_Blend       |    1407 |  0.2496 |       -0.0027 |     0.6999 |     0.442 |      0.612 |     0.14  |   0.8885 |     0.077 |   0.4694 |
| AI_complex_excess_21d | Causal_Climatology   |    1407 |  0.249  |        0      |     0.6979 |     0.5   |      0.624 |   nan     | nan      |   nan     | nan      |
| AI_complex_excess_21d | Constant_0.50        |    1407 |  0.25   |       -0.0042 |     0.6931 |     0.5   |      0.624 |   nan     | nan      |   nan     | nan      |

## Economic Utility Backtest (2021-03-29 to 2026-12-02, 10 bps tc)
| Strategy               |   total_return_pct |   cagr_pct |   ann_vol_pct |   sharpe |   sortino |   max_drawdown_pct |   calmar |   ann_turnover |    psr |    dsr |
|:-----------------------|-------------------:|-----------:|--------------:|---------:|----------:|-------------------:|---------:|---------------:|-------:|-------:|
| BubbleWatch_RiskScaled |             402.12 |      32.94 |         25.46 |    1.246 |     1.766 |             -32.35 |    1.019 |           1.53 | 0.9983 | 0.9709 |
| AI_Complex_BuyHold     |             427.92 |      34.13 |         30.04 |    1.128 |     1.603 |             -39.24 |    0.87  |           0    | 0.9962 | 0.9962 |
| SPY_Benchmark          |             100.79 |      13.09 |         16.9  |    0.812 |     1.115 |             -24.5  |    0.534 |           0    | 0.9738 | 0.9738 |

## Alerts
- Hyperscaler CapEx exceeds 100% of operating cash flow (115%; FCF $-26.4B in 2026Q3)
- Causal HMM detects elevated turbulence regime (P_stress = 100%)

## Source status (this run)
| Source | Status | Rows | Detail |
|---|---|---|---|
| equities | ok | 422 | total=72265 start=2026-11-18 new_days=2 src=yfinance |
| fred | ok | 1630 | total=10632 latest={'breakeven_10y': '2026-12-03', 'hy_oas': '2026-12-02', 'ig_oas': '2026 |
| sec_edgar | ok | 27 | total=27 latest=2026Q3 errs=0 |
| capex | ok | 27 | total=27 latest_period=2026Q3 src=sec_edgar+manual |
| narrative | ok | 70 | total=1434 latest=2026-12-04 arxiv=432749 |

## Live Append-Only Prediction Scoreboard (vs permanent baselines)
| target              | model      |   n |   brier |     bss |   accuracy |
|:--------------------|:-----------|----:|--------:|--------:|-----------:|
| AI_complex_dir_21d  | p_model    |   4 |  0.5825 | -1.3302 |      0     |
| AI_complex_dir_21d  | p_constant |   4 |  0.25   |  0      |      0     |
| AI_complex_dir_5d   | p_model    |  95 |  0.2776 | -0.1103 |      0.326 |
| AI_complex_dir_5d   | p_constant |  95 |  0.25   |  0      |      0.421 |
| AI_complex_tail_21d | p_model    |   4 |  0.6258 | -0.143  |      0.25  |
| AI_complex_tail_21d | p_constant |   4 |  0.5475 |  0      |      0.25  |

---
*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*