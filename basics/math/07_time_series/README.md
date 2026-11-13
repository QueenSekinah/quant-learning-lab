# ⏱️ Math 07 – Time Series Analysis

> **Goal:** Know and model the statistical properties of financial time series: stationarity, autocorrelation,
> mean reversion, volatility clustering (GARCH), cointegration and spectra. This is the toolbox for
> statistical arbitrage and risk forecasts.
> **Duration:** ~3 weeks · **Prerequisites:** [04_statistics](../04_statistics/README.md), [05_stochastic_processes](../05_stochastic_processes/README.md) · **Phase:** 3
> **Files:** [`ex_timeseries.py`](ex_timeseries.py) · [`test_ex_timeseries.py`](test_ex_timeseries.py)

```powershell
pytest basics/math/07_time_series
```

---

## 🎯 Learning Objectives

- [ ] Stationarity (weak/strict), unit roots, differencing
- [ ] Reading ACF/PACF, AR, MA and ARMA models
- [ ] Tests: Ljung-Box (autocorrelation), ADF (stationarity), variance ratio (random walk)
- [ ] **Stylized facts** of returns: hardly any autocorrelation, fat tails, volatility clustering, leverage effect
- [ ] Simulate GARCH(1,1) and estimate it by maximum likelihood, EWMA volatility
- [ ] Cointegration & hedge ratios (Engle-Granger), the foundation of pairs trading
- [ ] **Look-ahead-free** computation of rolling quantities
- [ ] Spectral analysis: periodogram, finding cycles

## 📖 Theory Overview

| Concept | Key idea | Practice |
|---|---|---|
| Stationarity | Mean, variance and autocovariance do not depend on time | Prices: not stationary. Returns: approximately stationary |
| Spurious regression | Two independent random walks often produce high R² and t-values | **Never regress prices on prices** without checking for cointegration |
| AR(1) | x_t = c + φx_{t−1} + ε, stationary for \|φ\| < 1 | A discrete OU process, half-life = −ln2 / ln φ |
| GARCH(1,1) | σ²_t = ω + αr²_{t−1} + βσ²_{t−1} | α + β close to 1 means very persistent volatility |
| EWMA | GARCH with ω = 0, α + β = 1 (RiskMetrics λ = 0.94) | A simple, robust volatility forecast |
| Cointegration | y_t − βx_t is stationary although x and y are not | Pairs trading, ETF arbitrage |
| Variance ratio | Var(q-day return) / (q · Var(1-day return)) | < 1 means mean reversion, > 1 momentum |

## 🧪 Coding Exercises (with tests) → `ex_timeseries.py`

| # | Function(s) | ⭐ |
|---|---|---|
| 1 | `acf` | ⭐ |
| 2 | `simulate_ar1`, `fit_ar1`, `half_life` | ⭐ |
| 3 | `ljung_box` | ⭐⭐ |
| 4 | `simulate_garch11`, `garch11_neg_loglik` | ⭐⭐⭐ |
| 5 | `ewma_volatility` (without look-ahead!) | ⭐⭐ |
| 6 | `hedge_ratio`, `rolling_zscore` | ⭐⭐ |
| 7 | `variance_ratio` | ⭐⭐ |
| 8 | `periodogram` | ⭐⭐ |

## 📊 Visualization Exercises → `plots.py`

1. **ACF gallery** ⭐ – ACF bar charts (lags 0–30, with a ±1.96/√n band) for white noise, an AR(1) with φ = 0.9, a random walk and
   an MA(1). Next to each, the time series.
2. **Stylized facts** ⭐⭐ – For GARCH-simulated (or real) daily returns in four panels: (a) the time series (clusters visible), (b) the ACF of r
   (≈ 0), (c) the ACF of |r| (slowly decaying), (d) a histogram with a normal overlay on a log-y axis.
3. **GARCH vs. constant volatility** ⭐⭐ – The true conditional volatility σ_t from the simulation, the EWMA forecast and the rolling 21-day std
   on top of each other. Which one reacts fastest?
4. **GARCH estimation** ⭐⭐⭐ – Minimize `garch11_neg_loglik` with `scipy.optimize.minimize` (method L-BFGS-B or SLSQP) on 20 simulated
   series. Scatter plot of the estimates (α̂, β̂) around the true values. How accurate is β̂ with 1000 vs. 10,000 observations?
5. **Spurious regression** ⭐⭐ – Regress a random walk on an *independent* other one 1000 times. Show the histogram of the t-statistics:
   far too wide! Then the same with returns.
6. **Pairs trading preview** ⭐⭐ – Two cointegrated prices (a common random walk + an OU spread). Top: the prices, middle: the spread,
   bottom: the rolling z-score with ±2 lines and marked entries and exits. This continues in [P05](../../../projects/P05_pairs_trading/README.md).
7. **Spectrum** ⭐ – Periodogram of a series with two cycles (periods 5 and 21 days) plus noise (log y). Do you find both peaks?

## ✍️ Theory & Derivations (on paper)

1. Show: for a stationary AR(1), Var(x) = σ²/(1 − φ²) and ρ(k) = φᵏ.
2. Derive the unconditional variance of GARCH(1,1): ω / (1 − α − β).
3. Why is a random walk not stationary? Compute Var(x_t).
4. Derive VR(2) = 1 + ρ(1).
5. Explain why the EWMA forecast for day t may only use r up to t − 1, and what happens in a backtest if you forget this.

## 🎯 Interview Questions

1. What is the difference between correlation and cointegration? Give an example of correlated but not cointegrated.
2. Why are returns almost uncorrelated while squared returns are strongly correlated? What does that mean for risk management?
3. How would you test whether a spread is mean-reverting? What are the pitfalls (look-ahead in the hedge ratio, regime changes)?
4. Explain GARCH(1,1) to a trader in 3 sentences.
5. A signal has a day-to-day autocorrelation of 0.95. What does that mean for the number of *independent* observations in your backtest?

## 📚 Resources

- *Analysis of Financial Time Series* (Ruey Tsay), **the** textbook on the subject
- *Time Series Analysis* (Hamilton), the reference
- *Forecasting: Principles and Practice* (Hyndman & Athanasopoulos, [free](https://otexts.com/fpp3/))
- Cont (2001): *"Empirical properties of asset returns: stylized facts and statistical issues"*
- *Algorithmic Trading* (Ernest Chan), chapters on mean reversion

## ✅ Completion Checklist

- [ ] `pytest basics/math/07_time_series` → all green
- [ ] Visualizations 1, 2, 4, 5 and 6
- [ ] Derivations 1, 2 and 5 on paper
- [ ] Interview questions answered out loud
