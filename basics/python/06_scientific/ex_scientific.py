"""Module 06 – The scientific stack: scipy, statsmodels, scikit-learn.

Run: ``pytest basics/python/06_scientific``

This module is NOT about building algorithms yourself (you do that in
basics/math), but about using the standard libraries confidently and
correctly – including their pitfalls (parametrization, constants in
regressions, leakage in cross-validation).
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
from scipy import integrate, interpolate, optimize, stats


def bs_call_price(s: float, k: float, t: float, r: float, sigma: float) -> float:
    """Black-Scholes price of a European call. [given]"""
    d1 = (np.log(s / k) + (r + 0.5 * sigma**2) * t) / (sigma * np.sqrt(t))
    d2 = d1 - sigma * np.sqrt(t)
    return float(s * stats.norm.cdf(d1) - k * np.exp(-r * t) * stats.norm.cdf(d2))


# ===========================================================================
# Exercise 1 ⭐⭐ – Fitting distributions (scipy.stats)
# ===========================================================================
def fit_distributions(x: np.ndarray) -> dict[str, dict[str, float]]:
    """Fit a normal and a Student-t distribution by maximum likelihood.

    Returns::

        {"normal": {"loc": ..., "scale": ..., "loglik": ...},
         "t":      {"df": ..., "loc": ..., "scale": ..., "loglik": ...}}

    loglik = sum of the log densities at the data points with the fitted
    parameters. Hint: ``stats.norm.fit``, ``stats.t.fit``, ``.logpdf``.
    """
    raise NotImplementedError("TODO: fit_distributions")


# ===========================================================================
# Exercise 2 ⭐ – Normality test
# ===========================================================================
def jarque_bera_test(x: np.ndarray) -> tuple[float, float]:
    """(statistic, p-value) of the Jarque-Bera test (skewness & kurtosis)."""
    raise NotImplementedError("TODO: jarque_bera_test")


# ===========================================================================
# Exercise 3 ⭐ – Numerical optimization
# ===========================================================================
def minimize_rosenbrock(x0: np.ndarray) -> np.ndarray:
    """Minimize the n-dimensional Rosenbrock function starting from x0.

    Use ``optimize.minimize`` with method "BFGS" and the analytical
    gradient ``optimize.rosen_der``. Returns: the x that was found.
    """
    raise NotImplementedError("TODO: minimize_rosenbrock")


# ===========================================================================
# Exercise 4 ⭐⭐⭐ – Constrained optimization: portfolio
# ===========================================================================
def min_variance_weights_constrained(cov: np.ndarray, max_weight: float = 1.0) -> np.ndarray:
    """Minimum-variance portfolio: min wᵀΣw  s.t.  Σw = 1,  0 <= w_i <= max_weight.

    Use ``optimize.minimize(method="SLSQP")`` with ``bounds`` and an
    equality constraint. Pass the gradient 2Σw to the optimizer.
    Tighten the tolerance with ``options={"ftol": 1e-12}``: with the default
    (1e-6) SLSQP stops while the weights are still off by ~1e-4, because the
    objective (a variance of order 0.01) barely changes near the optimum.
    """
    raise NotImplementedError("TODO: min_variance_weights_constrained")


# ===========================================================================
# Exercise 5 ⭐⭐ – Root finding: implied volatility
# ===========================================================================
def implied_vol(price: float, s: float, k: float, t: float, r: float) -> float:
    """Implied volatility of a call: find σ with bs_call_price(..., σ) = price.

    Use ``optimize.brentq`` on the interval [1e-6, 5]. If the price is
    outside the no-arbitrage bounds (max(s - k e^{-rt}, 0) <= price < s),
    raise ``ValueError``.
    """
    raise NotImplementedError("TODO: implied_vol")


# ===========================================================================
# Exercise 6 ⭐⭐ – Regression with statsmodels
# ===========================================================================
def ols_with_stats(y: np.ndarray, x: np.ndarray) -> dict[str, np.ndarray | float]:
    """OLS of y on x WITH a constant (``sm.add_constant``!).

    Returns: ``{"params", "tvalues", "pvalues"}`` as arrays (constant at
    position 0) and ``"rsquared"`` as a float.
    """
    raise NotImplementedError("TODO: ols_with_stats")


# ===========================================================================
# Exercise 7 ⭐⭐ – Stationarity (augmented Dickey-Fuller)
# ===========================================================================
def adf_pvalue(series: np.ndarray) -> float:
    """p-value of the ADF test (H0: unit root = NOT stationary).

    Hint: ``statsmodels.tsa.stattools.adfuller`` – index 1 of the result.
    Newer statsmodels versions warn that the return type is changing
    (``result_object=True`` -> ``.pvalue``); either is fine.
    """
    raise NotImplementedError("TODO: adf_pvalue")


# ===========================================================================
# Exercise 8 ⭐⭐ – Estimating an AR(1) model
# ===========================================================================
def fit_ar1(series: np.ndarray) -> tuple[float, float]:
    """Estimate x_t = c + φ x_{t-1} + ε_t and return (c, φ).

    Hint: ``statsmodels.tsa.ar_model.AutoReg(series, lags=1, trend="c")``.
    """
    raise NotImplementedError("TODO: fit_ar1")


# ===========================================================================
# Exercise 9 ⭐ – PCA with scikit-learn
# ===========================================================================
def pca_explained_variance(returns: np.ndarray, k: int) -> np.ndarray:
    """Explained variance ratio of the first k principal components (array of length k)."""
    raise NotImplementedError("TODO: pca_explained_variance")


# ===========================================================================
# Exercise 10 ⭐⭐⭐ – Cross-validation for time series
# ===========================================================================
def walk_forward_splits(n_samples: int, n_splits: int) -> list[tuple[np.ndarray, np.ndarray]]:
    """Expanding-window splits: training always BEFORE test, no overlap.

    Hint: ``sklearn.model_selection.TimeSeriesSplit``. Return the list of
    (train_idx, test_idx) pairs.
    """
    raise NotImplementedError("TODO: walk_forward_splits")


def cv_scores_ridge(x: np.ndarray, y: np.ndarray, n_splits: int, alpha: float = 1.0) -> list[float]:
    """R² of a ``Ridge(alpha)`` model on every test fold of :func:`walk_forward_splits`."""
    raise NotImplementedError("TODO: cv_scores_ridge")


# ===========================================================================
# Exercise 11 ⭐⭐ – Numerical integration: option price as an expectation
# ===========================================================================
def call_price_by_integration(s: float, k: float, t: float, r: float, sigma: float) -> float:
    """C = e^{-rT} ∫ max(S_T - K, 0) f(S_T) dS_T with the lognormal density f.

    Under the risk-neutral measure, ln S_T ~ N(ln s + (r - σ²/2) T, σ² T).
    Use ``stats.lognorm.pdf(x, s=σ√T, scale=exp(μ))`` and ``integrate.quad``
    from K to ∞. The result must match ``bs_call_price``.
    """
    raise NotImplementedError("TODO: call_price_by_integration")


# ===========================================================================
# Exercise 12 ⭐ – Interpolation: yield curve
# ===========================================================================
def spline_yield_curve(tenors: np.ndarray, rates: np.ndarray) -> Callable[..., np.ndarray]:
    """Return a callable that evaluates the yield curve at arbitrary maturities
    using a cubic spline ("natural" boundary condition).

    The callable must also accept an optional derivative order as its second
    argument: ``curve(x, 2)`` is the second derivative. Simply returning the
    ``interpolate.CubicSpline(..., bc_type="natural")`` object does exactly that.
    """
    raise NotImplementedError("TODO: spline_yield_curve")


# ===========================================================================
# Exercise 13 ⭐ – Kernel density estimation
# ===========================================================================
def kde_mode(x: np.ndarray, grid_size: int = 2001) -> float:
    """Mode (point of maximum density) of a Gaussian KDE (``stats.gaussian_kde``),
    evaluated on an evenly spaced grid between min(x) and max(x).
    """
    raise NotImplementedError("TODO: kde_mode")
