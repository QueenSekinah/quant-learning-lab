# 📊 Math 04 – Statistics & Inference

> **Goal:** Draw reliable conclusions from noisy data and recognize when you are fooling yourself.
> Financial data has an extremely poor signal-to-noise ratio. The most important skill of a quant researcher
> is therefore statistical **skepticism**: recognizing overfitting, multiple testing and fat tails.
> **Duration:** ~3–4 weeks · **Prerequisites:** [03_probability](../03_probability/README.md), [01_linear_algebra](../01_linear_algebra/README.md) · **Phase:** 2
> **Files:** [`ex_statistics.py`](ex_statistics.py) · [`test_ex_statistics.py`](test_ex_statistics.py)

```powershell
pytest basics/math/04_statistics
```

---

## 🎯 Learning Objectives

- [ ] Estimators: unbiasedness, variance, consistency, MSE = bias² + variance
- [ ] Maximum likelihood and the method of moments
- [ ] Confidence intervals and hypothesis tests: **what a p-value really is** (and what it is not)
- [ ] Linear regression: assumptions, standard errors, t-values, R², multicollinearity, heteroskedasticity
- [ ] Resampling: bootstrap, permutation tests
- [ ] **Multiple testing**: Bonferroni, false discovery rate (Benjamini-Hochberg), data snooping
- [ ] Distribution diagnostics: QQ plot, KDE, Kolmogorov-Smirnov, fat tails
- [ ] Uncertainty of statistics (Sharpe ratio, correlation)

## 📖 Theory Overview

| Concept | Key idea | Quant relevance |
|---|---|---|
| p-value | P(data at least this extreme \| H0 true). **Not** P(H0 \| data)! | A "significant" backtest proves little |
| Multiple testing | With 100 tests at the 5 % level you find ~5 hits, even if everything is noise | Test 1000 strategies and you are guaranteed to find a "great" one |
| FDR | Controls the *proportion* of false discoveries instead of the probability of a single one | The factor zoo in the literature |
| Bootstrap | The sample stands in for the population: resample with replacement | CIs for Sharpe, drawdown etc. For time series use the block bootstrap! |
| OLS assumptions | Linearity, exogenous errors, homoskedasticity, no autocorrelation | Financial data violates almost all of them, hence robust SEs (Newey-West, HAC) |
| SE of the Sharpe ratio | ≈ √((1 + SR²/2)/T) | An annual SR of 1 needs many years of data to be significant |

## 🧪 Coding Exercises (with tests) → `ex_statistics.py`

| # | Function(s) | ⭐ |
|---|---|---|
| 1 | `bootstrap_ci` | ⭐⭐ |
| 2 | `t_test` | ⭐ |
| 3 | `ols` (β, SE, t, R² by hand) | ⭐⭐⭐ |
| 4 | `mle_normal`, `mle_exponential` | ⭐ |
| 5 | `permutation_test` | ⭐⭐ |
| 6 | `bonferroni`, `benjamini_hochberg` | ⭐⭐⭐ |
| 7 | `qq_points` | ⭐ |
| 8 | `gaussian_kde` | ⭐⭐ |
| 9 | `ks_statistic` | ⭐⭐ |
| 10 | `sharpe_ratio_se`, `correlation_ci` | ⭐⭐ |

## 📊 Visualization Exercises → `plots.py`

1. **The overfitting machine** ⭐⭐⭐ *(the most important chart of this module!)* – Generate 1000 random "strategies" with pure
   noise as daily returns (μ = 0, σ = 1 %, 3 years). Plot (a) the histogram of all Sharpe ratios, (b) the equity curve of the
   **best** strategy (it looks great!) and (c) its performance over the following 3 years. What does this teach you about backtests?
2. **p-values under H0 and H1** ⭐⭐ – Histograms of the p-values of 10,000 t-tests, (a) when H0 is true (uniform!) and (b) with a
   small true effect. How does (b) change with the sample size?
3. **Bootstrap distribution of the Sharpe ratio** ⭐⭐ – For a simulated strategy with a true annual SR of 1.0: the bootstrap distribution after
   1, 3 and 10 years of data. From when on does the 95 % interval exclude zero?
4. **Regression with bands** ⭐⭐ – Scatter, OLS line, confidence band for E[y|x] and the wider prediction band. Next to it, the residual plot
   for heteroskedastic data (funnel shape).
5. **Fat tails** ⭐ – QQ plots of N(0,1), t(5), t(3) and real (or simulated GARCH) returns side by side.
6. **KDE bandwidth** ⭐ – The same bimodal data with h = 0.05, 0.2, 0.5 and 1.5. Under- vs. oversmoothing.
7. **Multiple testing** ⭐⭐ – 950 null hypotheses and 50 true effects. Sorted p-values vs. rank, plus the BH line k·q/m and
   the Bonferroni line. How many true effects does each method find?

## ✍️ Theory & Derivations (on paper)

1. Show that the sample variance with 1/(n−1) is unbiased, while the one with 1/n is not.
2. Derive the ML estimator of the exponential distribution, as well as the ML estimators of μ and σ² of the normal distribution.
3. Derive Var(β̂) = σ²(XᵀX)⁻¹ under the OLS assumptions.
4. Why does R² never decrease when you add regressors? What does adjusted R² do?
5. Show that p-values are uniformly distributed under H0 (for a continuous test statistic).
6. Bias-variance decomposition: MSE(θ̂) = bias² + var. Why can a *biased* estimator (e.g. shrinkage) be better?

## 🎯 Interview Questions

1. Your strategy has a backtest Sharpe of 2.5 over 2 years. What do you ask before you celebrate?
2. You regress the returns of stock A on stock B and get R² = 0.9. What could have gone wrong? *(Prices instead of returns → spurious regression!)*
3. What is the difference between correlation and causation? Give a finance example.
4. Roughly how many observations do you need to distinguish a correlation of 0.05 from 0? *(SE ≈ 1/√n)*
5. Explain to a non-statistician what a confidence interval is.
6. When do you use the median instead of the mean? What are robust statistics?

## 📚 Resources

- *All of Statistics* (Larry Wasserman), compact and complete
- *An Introduction to Statistical Learning* (ISLP, [free](https://www.statlearning.com/)), ch. 2, 3, 5
- *Statistical Rethinking* (McElreath), for the Bayesian view (lectures free on YouTube)
- Harvey, Liu & Zhu (2016): *"… and the Cross-Section of Expected Returns"*, multiple testing in factor research
- Bailey & López de Prado: *"The Deflated Sharpe Ratio"*, see [finance/04](../../finance/04_quant_research/README.md)

## ✅ Completion Checklist

- [ ] `pytest basics/math/04_statistics` → all green
- [ ] Visualization 1 (overfitting machine) and at least 3 more
- [ ] Derivations 1, 3 and 5 on paper
- [ ] Interview questions answered out loud
