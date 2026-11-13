# P06 – Portfolio Optimizer & Risk Engine (Python)

| | |
|---|---|
| **Difficulty** | ⭐⭐ |
| **Duration** | ~3 weeks |
| **Languages / tools** | Python, NumPy, scikit-learn (Ledoit-Wolf), cvxpy, pandas |
| **Phase** | 2–3 (after [finance/03](../../basics/finance/03_portfolio_risk/README.md), [math/02](../../basics/math/02_calculus_optimization/README.md)) |
| **Roles** | QR ⭐⭐⭐ · QT ⭐ · QD ⭐ |

## 🎯 Goal

A tool that robustly estimates covariances for a multi-asset universe, optimizes portfolios under realistic constraints,
compares them in a backtest and produces a **risk report** (VaR, CVaR, stress tests, risk contributions).

## 💼 Why It Matters

Portfolio construction and risk management are the backbone of multi-manager funds. The key insight "estimation error dominates
the optimization" shows a maturity that many applicants lack.

## 🧰 Prerequisites

- [finance/03_portfolio_risk](../../basics/finance/03_portfolio_risk/README.md), [math/01](../../basics/math/01_linear_algebra/README.md), [math/02](../../basics/math/02_calculus_optimization/README.md)
- Data from [P01](../P01_market_data_explorer/README.md) (e.g. 10–20 ETFs across equities, bonds, commodities, regions)

## 📋 Milestones

### M1 – Covariance estimation
- [ ] Sample, EWMA, Ledoit-Wolf (`sklearn.covariance.LedoitWolf`), a PCA factor model (k factors + diagonal residual)
- [ ] Out-of-sample comparison: how well does each estimate predict the realized portfolio vol of the minimum-variance portfolio?

### M2 – Optimizers
- [ ] Minimum variance, mean-variance (with simple return forecasts), risk parity, equal weight, inverse vol
- [ ] With `cvxpy`: long-only, weight bounds, group bounds (e.g. max. 60 % equities), a turnover penalty
- [ ] Optional: hierarchical risk parity (López de Prado)

### M3 – Backtest
- [ ] Monthly rebalancing, transaction costs, rolling estimation windows (no future data!)
- [ ] A comparison table: return, vol, Sharpe, max drawdown, turnover per method
- [ ] A chart: weights over time (stacked area) per method

### M4 – Risk report
- [ ] VaR and CVaR (historical, parametric, Monte Carlo with your Cholesky simulation from [math/01](../../basics/math/01_linear_algebra/README.md))
- [ ] Stress tests: historical scenarios (2008, March 2020, 2022) and hypothetical ones (rates +200 bp, equities −30 %)
- [ ] Risk contributions per asset/group, factor exposures

### M5 – Tool
- [ ] A CLI: `python -m riskengine report --portfolio portfolio.toml` produces a report (Markdown/HTML)
- [ ] Tests for all metrics (compared with your verified functions from finance/03)

## ✅ Definition of Done

- An out-of-sample comparison of the covariance estimators with a clear conclusion
- A backtest comparison of ≥ 5 methods including costs
- A risk report with stress tests, README (in English)

## 🚀 Extensions

- Black-Litterman: market equilibrium + your own views
- Robust optimization (uncertainty sets for μ)
- Regime-dependent allocation, volatility targeting at the portfolio level
- Random-matrix cleaning of the correlation matrix (see [math/08 challenge 10](../../basics/math/08_playground/README.md))

## ⚠️ Typical Pitfalls

- Estimating μ from the past and optimizing naively gives extreme, unstable weights
- Estimating covariances with data from after the rebalancing date
- Stress tests using only correlations from "normal" times (correlations rise in crises!)

## 🗣️ Afterwards, in an Interview You Can …

- explain why Markowitz is hard in practice and what to do about it
- discuss VaR vs. CVaR and how to estimate them
- talk about shrinkage and factor models

## 📚 Resources

- Ledoit & Wolf (2004), *"Honey, I Shrunk the Sample Covariance Matrix"*
- López de Prado (2016), *"Building Diversified Portfolios that Outperform Out-of-Sample"* (HRP)
- *Quantitative Portfolio Management* (Isichenko)
- [cvxpy portfolio examples](https://www.cvxpy.org/examples/index.html)

## 📝 Lessons Learned *(fill in when finished)*

- What was harder than expected?
- Which method surprised me, and why?
- Which 3 sentences do I say about this project in an interview?
