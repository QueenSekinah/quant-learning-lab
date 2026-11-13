# 🔬 Python 06 – scipy, statsmodels, scikit-learn

> **Goal:** Use the scientific Python stack confidently and **correctly**: distributions,
> optimization, regression, time-series tests, a machine-learning scaffold.
> **Duration:** ~2 weeks · **Prerequisites:** [03_numpy](../03_numpy/README.md), [04_pandas](../04_pandas/README.md) · **Phase:** 2
> **Files:** [`ex_scientific.py`](ex_scientific.py) · [`test_ex_scientific.py`](test_ex_scientific.py)

```powershell
pytest basics/python/06_scientific
```

> In [basics/math](../../math/README.md) you build many of these methods **yourself**. Here the point is
> to know the professional tools and to avoid their pitfalls. On the job you (almost) always use the library.
> In an interview you need to be able to explain what it does.

---

## 🎯 Learning Objectives

- [ ] `scipy.stats`: distributions (pdf/cdf/ppf/rvs/fit), tests, `loc`/`scale` parametrization
- [ ] `scipy.optimize`: `minimize` (with/without gradient, with constraints), `brentq`, `least_squares`
- [ ] `scipy.integrate` & `scipy.interpolate`
- [ ] `statsmodels`: OLS with full statistics, time-series models (AR, ARIMA), ADF test
- [ ] `scikit-learn`: the `fit`/`predict` API, pipelines, PCA, Ridge/Lasso, **temporally correct** cross-validation
- [ ] Know which library to use when (inference → statsmodels, prediction → sklearn)

## 📖 Theory Overview

| Topic | Key idea / pitfall |
|---|---|
| `loc`/`scale` | scipy parametrizes almost everything via `loc` and `scale`. `stats.expon(scale=1/λ)`, not `λ`! |
| `fit` | Maximum likelihood. For the t distribution, df, loc and scale are estimated – this can be unstable |
| `minimize` | Without a gradient, derivatives are computed numerically, which is slow and inaccurate. With `jac=` it is faster and more robust |
| Constraints | `SLSQP` and `trust-constr` handle equality and inequality constraints, `BFGS` does not |
| OLS in statsmodels | **No automatic constant** – you need `sm.add_constant(x)`. A classic mistake! |
| sklearn vs. statsmodels | sklearn gives no p-values and is meant for prediction. statsmodels is meant for inference |
| CV for time series | `KFold` with `shuffle=True` on time series is **leakage**, because the future is used for training. `TimeSeriesSplit`, purging and embargo come in [finance/04](../../finance/04_quant_research/README.md) |
| ADF test | H0 is "unit root", i.e. non-stationary. A small p-value speaks for stationarity |

## 🧪 Coding Exercises (with tests) → `ex_scientific.py`

| # | Function | Library | ⭐ |
|---|---|---|---|
| 1 | `fit_distributions` | `stats.norm/t.fit`, log-likelihood comparison | ⭐⭐ |
| 2 | `jarque_bera_test` | Normality test | ⭐ |
| 3 | `minimize_rosenbrock` | `optimize.minimize` + gradient | ⭐ |
| 4 | `min_variance_weights_constrained` | SLSQP with bounds & a constraint | ⭐⭐⭐ |
| 5 | `implied_vol` | `brentq`, no-arbitrage bounds | ⭐⭐ |
| 6 | `ols_with_stats` | `statsmodels.OLS` (constant!) | ⭐⭐ |
| 7 | `adf_pvalue` | Stationarity test | ⭐⭐ |
| 8 | `fit_ar1` | `AutoReg` | ⭐⭐ |
| 9 | `pca_explained_variance` | `sklearn.decomposition.PCA` | ⭐ |
| 10 | `walk_forward_splits`, `cv_scores_ridge` | `TimeSeriesSplit`, `Ridge`, R² | ⭐⭐⭐ |
| 11 | `call_price_by_integration` | `integrate.quad`, option price as an expectation | ⭐⭐ |
| 12 | `spline_yield_curve` | `CubicSpline` | ⭐ |
| 13 | `kde_mode` | `gaussian_kde` | ⭐ |

## 📊 Visualization Exercises

1. **Fat tails:** Histogram (log y!) of t(3) data with the fitted normal and t densities. Where is the difference?
2. **Optimization path:** Contour plot of the Rosenbrock function and the iterates of `minimize`. You get the points via `callback`.
   Compare Nelder-Mead, BFGS without a gradient and BFGS with a gradient. How many function evaluations does each method need?
3. **Making overfitting visible:** Polynomial regression (degree 1 to 15) on noisy data. Plot R² on the training set and
   on a walk-forward test set against the degree. When do the curves separate?
4. **Yield curve:** The spline from exercise 12 together with linear interpolation and the knots.

## 🎯 Bonus Exercises

1. **sklearn pipeline** ⭐⭐ – `Pipeline([("scale", StandardScaler()), ("model", Lasso())])` plus `GridSearchCV` with
   `TimeSeriesSplit`. Why must the scaler sit **inside** the pipeline? *(Leakage!)*
2. **ARIMA forecast** ⭐⭐ – Fit `ARIMA(1,0,1)` to simulated data. Forecast 20 steps with a confidence interval and plot the result.
3. **Monte Carlo vs. quadrature** ⭐ – Compare exercise 11 with a Monte Carlo estimate. How many paths do you need for 4 decimal places?
4. **Robust regression** ⭐⭐ – Add 5 % extreme outliers and compare OLS with `HuberRegressor` / `sm.RLM`.

## ✍️ Comprehension Questions

1. Why does `sm.OLS(y, x)` without `add_constant` give a different result than `np.polyfit`?
2. What **exactly** does a p-value of 0.03 for a regression coefficient mean? What does it *not* mean?
3. Why is `KFold(shuffle=True)` wrong for financial time series, even if the returns are uncorrelated? *(Keywords: overlapping labels, regimes)*
4. Why does BFGS converge faster and more accurately with an analytical gradient?
5. What is the difference between Ridge and Lasso? When do you prefer which?
6. Why does `brentq` need an interval with a sign change, and why is that guaranteed for implied volatility?

## 📚 Resources

- [SciPy User Guide](https://docs.scipy.org/doc/scipy/tutorial/index.html): stats, optimize, integrate
- [statsmodels Examples](https://www.statsmodels.org/stable/examples/index.html)
- [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html), especially "Common pitfalls"
- *An Introduction to Statistical Learning with Python* (ISLP, [free](https://www.statlearning.com/))

## ✅ Completion Checklist

- [ ] `pytest basics/python/06_scientific` → all green
- [ ] Visualizations 1–3 done
- [ ] At least bonus 1
- [ ] Comprehension questions answered
