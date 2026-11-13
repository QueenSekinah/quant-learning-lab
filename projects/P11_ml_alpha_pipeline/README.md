# P11 – ML Alpha Pipeline (Research Project)

| | |
|---|---|
| **Difficulty** | ⭐⭐⭐ |
| **Duration** | ~4–5 weeks |
| **Languages / tools** | Python, pandas/Polars, scikit-learn, LightGBM, (SHAP), your backtester |
| **Phase** | 4 (after [finance/04](../../basics/finance/04_quant_research/README.md), [python/06](../../basics/python/06_scientific/README.md), [P04](../P04_backtester/README.md)) |
| **Roles** | QR ⭐⭐⭐ · QT ⭐ · QD ⭐ |

## 🎯 Goal

A **leakage-free** machine learning pipeline for cross-sectional forecasts: build features, define targets, train models with purged
walk-forward CV, evaluate signals with IC and a long-short backtest. At the end there is an honest research memo that holds the
results up against a simple baseline and against the danger of overfitting.

## 💼 Why It Matters

Machine learning is everywhere in quant research, but extremely error-prone on financial data (noise, non-stationarity, leakage).
If you can show that you **validate correctly** and soberly compare a model against a linear baseline, you stand out clearly.

## 🧰 Prerequisites

- [finance/04_quant_research](../../basics/finance/04_quant_research/README.md) (IC, neutralization, purged k-fold, deflated Sharpe)
- [python/06_scientific](../../basics/python/06_scientific/README.md), [python/09_data](../../basics/python/09_data/README.md)
- [P04](../P04_backtester/README.md) for the portfolio backtest

## 📋 Milestones

### M1 – Dataset
- [ ] A panel of 300–1000 assets over 8+ years (stocks) **or** many crypto coins (e.g. [data.binance.vision](https://data.binance.vision/), hourly/daily)
- [ ] A point-in-time universe: only assets that were tradable on the respective date (survivorship!)
- [ ] The target: the forward return over h periods, optionally residualized against the market, as a cross-sectional rank

### M2 – Features
- [ ] ≥ 20 features: momentum (various horizons), short-term reversal, volatility, volume/liquidity, distance to the high, beta …
- [ ] Normalize per date (rank or z-score, winsorize). **Every feature uses only data up to t**
- [ ] An automated test that checks for every feature that data after t does not change it

### M3 – Models & validation
- [ ] Baseline: an equal-weighted combination of standardized features, then ridge regression
- [ ] LightGBM (or a random forest) with conservative hyperparameters
- [ ] **Purged walk-forward CV with an embargo**. Hyperparameter search *only* within the training windows
- [ ] The last 1–2 years as a true holdout, used only at the very end

### M4 – Evaluation
- [ ] IC, IC-IR, IC decay, quantile spreads, turnover per model
- [ ] A long-short portfolio with costs and turnover control (signal smoothing), net Sharpe, drawdown
- [ ] Feature importance (permutation, optionally SHAP) and its **stability** over time
- [ ] Deflated Sharpe, or a comparison with `expected_max_sharpe(number of variants tested)`

### M5 – Memo
- [ ] A research memo ([template](../../docs/templates/RESEARCH_MEMO_TEMPLATE.md)): what does the complex model add *over the baseline*? Is the difference significant and stable?

## ✅ Definition of Done

- The pipeline runs reproducibly with one command, all seeds fixed
- Leakage tests pass, the holdout result is reported
- A memo with an honest conclusion, README (in English) with IC and equity charts

## 🚀 Extensions

- An ensemble of linear and tree models, a neural net comparison (MLP)
- Regime features (vol regime, market breadth), meta-labeling
- Take part in a financial forecasting competition on Kaggle, with a write-up
- Polars/DuckDB for large datasets ([python/09](../../basics/python/09_data/README.md))

## ⚠️ Typical Pitfalls

- Random k-fold on time series
- Normalizing with statistics over the whole period
- Too many hyperparameter trials without correction
- Accuracy instead of IC or PnL as the metric
- Selling a model that only works in one sub-period as "robust"

## 🗣️ Afterwards, in an Interview You Can …

- list the sources of leakage in financial ML and how you prevented them
- explain why ridge often keeps up with boosting when the signal-to-noise ratio is low
- describe your validation strategy precisely

## 📚 Resources

- *Advances in Financial Machine Learning* and *Machine Learning for Asset Managers* (López de Prado)
- Gu, Kelly & Xiu (2020): *"Empirical Asset Pricing via Machine Learning"*
- *Finding Alphas* (Tulchinsky et al.)
- [LightGBM documentation](https://lightgbm.readthedocs.io/)

## 📝 Lessons Learned *(fill in when finished)*

- What was harder than expected?
- Where did leakage almost sneak in?
- Which 3 sentences do I say about this project in an interview?
