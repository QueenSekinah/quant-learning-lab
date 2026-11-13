"""Math 04 – Statistics & inference.

Run: ``pytest basics/math/04_statistics``

Implement the methods yourself with NumPy. You may use ``scipy.stats`` only
for distribution functions (e.g. ``stats.t.sf`` for p-values), not for the
tests themselves. The unit tests compare against scipy/statsmodels.
"""

from __future__ import annotations

from collections.abc import Callable
from statistics import NormalDist

import numpy as np
from scipy import stats


# ---------------------------------------------------------------------------
# Exercise 1 ⭐⭐ – Bootstrap confidence interval (percentile method)
# ---------------------------------------------------------------------------
def bootstrap_ci(x: np.ndarray, stat: Callable[[np.ndarray], float], n_boot: int,
                 alpha: float, rng: np.random.Generator) -> tuple[float, float]:
    """Draw n_boot samples of length len(x) with replacement, compute stat
    for each and return the (alpha/2, 1 - alpha/2) quantiles.
    """
    raise NotImplementedError("TODO: bootstrap_ci")


# ---------------------------------------------------------------------------
# Exercise 2 ⭐ – t-test for the mean
# ---------------------------------------------------------------------------
def t_test(x: np.ndarray, mu0: float = 0.0) -> tuple[float, float]:
    """One-sample t-test: (t statistic, two-sided p-value).

    t = (x̄ - μ0) / (s / √n),  df = n - 1,  p = 2 * stats.t.sf(|t|, df)
    """
    raise NotImplementedError("TODO: t_test")


# ---------------------------------------------------------------------------
# Exercise 3 ⭐⭐⭐ – OLS completely by hand
# ---------------------------------------------------------------------------
def ols(x: np.ndarray, y: np.ndarray) -> dict[str, np.ndarray | float]:
    """Linear regression y = Xβ + ε WITH an intercept (prepend a column of ones).

    Returns (constant at index 0):
      "beta": β̂ = (XᵀX)⁻¹Xᵀy  (via lstsq/solve, not inv)
      "se":   standard errors sqrt(diag(σ̂² (XᵀX)⁻¹)) with σ̂² = RSS / (n - k)
      "t":    β̂ / se
      "r2":   1 - RSS / TSS
    x may be 1D (a single regressor) or 2D.
    """
    raise NotImplementedError("TODO: ols")


# ---------------------------------------------------------------------------
# Exercise 4 ⭐ – Maximum likelihood
# ---------------------------------------------------------------------------
def mle_normal(x: np.ndarray) -> tuple[float, float]:
    """ML estimators (μ̂, σ̂) of the normal distribution. Careful: σ̂ uses 1/n (biased!)."""
    raise NotImplementedError("TODO: mle_normal")


def mle_exponential(x: np.ndarray) -> float:
    """ML estimator λ̂ = 1 / x̄."""
    raise NotImplementedError("TODO: mle_exponential")


# ---------------------------------------------------------------------------
# Exercise 5 ⭐⭐ – Permutation test
# ---------------------------------------------------------------------------
def permutation_test(a: np.ndarray, b: np.ndarray, n_perm: int,
                     rng: np.random.Generator) -> float:
    """Two-sided p-value for H0 "same distribution", statistic |mean(a) - mean(b)|.

    Shuffle the pooled data n_perm times and count how often the statistic
    is >= the observed one. p = (hits + 1) / (n_perm + 1).
    """
    raise NotImplementedError("TODO: permutation_test")


# ---------------------------------------------------------------------------
# Exercise 6 ⭐⭐⭐ – Multiple testing (THE problem in quant research)
# ---------------------------------------------------------------------------
def bonferroni(pvalues: np.ndarray, alpha: float) -> np.ndarray:
    """Reject if p <= alpha / m. Returns: bool array."""
    raise NotImplementedError("TODO: bonferroni")


def benjamini_hochberg(pvalues: np.ndarray, q: float) -> np.ndarray:
    """Control the false discovery rate (Benjamini-Hochberg 1995).

    Sort p ascending: p_(1) <= ... <= p_(m). Find the largest k with
    p_(k) <= k/m * q and reject the hypotheses with the k smallest p.
    Returns: bool array in the ORIGINAL order.
    """
    raise NotImplementedError("TODO: benjamini_hochberg")


# ---------------------------------------------------------------------------
# Exercise 7 ⭐ – QQ plot points
# ---------------------------------------------------------------------------
def qq_points(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(theoretical N(0,1) quantiles, sorted standardized sample).

    Plotting positions (i - 0.5) / n for i = 1..n; quantile via
    ``statistics.NormalDist().inv_cdf``. Standardize with mean/std (ddof=1).
    """
    raise NotImplementedError("TODO: qq_points")


# ---------------------------------------------------------------------------
# Exercise 8 ⭐⭐ – Kernel density estimation by hand
# ---------------------------------------------------------------------------
def gaussian_kde(x: np.ndarray, grid: np.ndarray, bandwidth: float) -> np.ndarray:
    """f̂(g) = 1/(n h) Σ φ((g - xᵢ)/h) – vectorized via broadcasting (grid × x)."""
    raise NotImplementedError("TODO: gaussian_kde")


# ---------------------------------------------------------------------------
# Exercise 9 ⭐⭐ – Kolmogorov-Smirnov statistic
# ---------------------------------------------------------------------------
def ks_statistic(x: np.ndarray, cdf: Callable[[np.ndarray], np.ndarray]) -> float:
    """D = sup |F_n(t) - F(t)|. Check BOTH sides at every jump:
    max(i/n - F(x_(i)), F(x_(i)) - (i-1)/n)."""
    raise NotImplementedError("TODO: ks_statistic")


# ---------------------------------------------------------------------------
# Exercise 10 ⭐⭐ – Uncertainty of statistics
# ---------------------------------------------------------------------------
def sharpe_ratio_se(sr: float, n: int) -> float:
    """Standard error of the (per-period) Sharpe ratio for iid returns (Lo, 2002):
    SE ≈ sqrt((1 + SR² / 2) / n)."""
    raise NotImplementedError("TODO: sharpe_ratio_se")


def correlation_ci(r: float, n: int, alpha: float = 0.05) -> tuple[float, float]:
    """Confidence interval for a correlation coefficient via Fisher's z:
    z = atanh(r), SE = 1/sqrt(n - 3), interval z ± z_{1-α/2} SE, back-transform with tanh."""
    raise NotImplementedError("TODO: correlation_ci")
