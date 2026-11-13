"""Module 03 – NumPy: vectorize instead of looping.

Run: ``pytest basics/python/03_numpy``

Golden rule: NO Python loops over data elements unless an exercise explicitly
allows it. Several tests measure the runtime – a loop over 10^6 elements
will fail.

Randomness: functions receive a ``np.random.Generator`` (``rng``),
e.g. ``np.random.default_rng(42)``. NEVER use ``np.random.seed`` / global
state – this keeps results reproducible and tests stable.
"""

from __future__ import annotations

import numpy as np


# ---------------------------------------------------------------------------
# Exercise 1 ⭐ – Log returns
# ---------------------------------------------------------------------------
def log_returns(prices: np.ndarray) -> np.ndarray:
    """r_t = ln(p_t / p_{t-1}) along axis 0.

    Works for 1D (T,) -> (T-1,) and 2D (T, N) -> (T-1, N).
    Hint: ``np.diff``, ``np.log``.
    """
    raise NotImplementedError("TODO: log_returns")


# ---------------------------------------------------------------------------
# Exercise 2 ⭐⭐ – Rolling mean with cumsum
# ---------------------------------------------------------------------------
def rolling_mean(x: np.ndarray, window: int) -> np.ndarray:
    """Moving average of a 1D array, length ``len(x) - window + 1``.

    ``window < 1`` -> ``ValueError``; ``window > len(x)`` -> empty array.
    Hint: with ``c = np.cumsum`` the window sum is ``c[i+w] - c[i]``
    (prepend a 0). Alternative: ``sliding_window_view``.
    """
    raise NotImplementedError("TODO: rolling_mean")


# ---------------------------------------------------------------------------
# Exercise 3 ⭐ – Standardization (broadcasting)
# ---------------------------------------------------------------------------
def zscore(x: np.ndarray, axis: int = 0) -> np.ndarray:
    """(x - mean) / standard deviation along ``axis`` (ddof=1).

    Hint: ``keepdims=True`` makes broadcasting trivial.
    """
    raise NotImplementedError("TODO: zscore")


# ---------------------------------------------------------------------------
# Exercise 4 ⭐⭐ – Compute the covariance matrix yourself
# ---------------------------------------------------------------------------
def covariance_matrix(returns: np.ndarray) -> np.ndarray:
    """Sample covariance matrix (N, N) from returns (T, N), ddof=1.

    Not allowed: ``np.cov``. Allowed: centering + matrix product ``X.T @ X``.
    """
    raise NotImplementedError("TODO: covariance_matrix")


# ---------------------------------------------------------------------------
# Exercise 5 ⭐⭐ – Covariance -> correlation
# ---------------------------------------------------------------------------
def correlation_from_covariance(cov: np.ndarray) -> np.ndarray:
    """corr_ij = cov_ij / (sigma_i * sigma_j) – without a loop.

    Hint: ``np.sqrt(np.diag(cov))`` and ``np.outer`` or broadcasting.
    """
    raise NotImplementedError("TODO: correlation_from_covariance")


# ---------------------------------------------------------------------------
# Exercise 6 ⭐⭐ – Pairwise distances (broadcasting in 3D)
# ---------------------------------------------------------------------------
def pairwise_distances(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Euclidean distances between all rows of a (n, d) and b (m, d) -> (n, m).

    Hint: ``a[:, None, :] - b[None, :, :]`` has shape (n, m, d).
    Bonus: also solve it memory-efficiently via
    ``|a|^2 + |b|^2 - 2 a·b`` (why can this become slightly negative numerically?).
    """
    raise NotImplementedError("TODO: pairwise_distances")


# ---------------------------------------------------------------------------
# Exercise 7 ⭐⭐ – Simulate random walks
# ---------------------------------------------------------------------------
def simulate_random_walks(n_paths: int, n_steps: int, rng: np.random.Generator) -> np.ndarray:
    """Symmetric random walks with steps ±1 (each with probability 1/2).

    Returns: array (n_paths, n_steps + 1); column 0 is 0 everywhere.
    No loop – ``rng.choice`` or ``rng.integers`` + ``cumsum``.
    """
    raise NotImplementedError("TODO: simulate_random_walks")


# ---------------------------------------------------------------------------
# Exercise 8 ⭐ – Monte Carlo estimate of pi
# ---------------------------------------------------------------------------
def monte_carlo_pi(n: int, rng: np.random.Generator) -> float:
    """Draw n points uniformly in [0,1]^2; fraction inside the quarter circle * 4 ≈ π."""
    raise NotImplementedError("TODO: monte_carlo_pi")


# ---------------------------------------------------------------------------
# Exercise 9 ⭐⭐ – Top-k without a full sort
# ---------------------------------------------------------------------------
def top_k_indices(x: np.ndarray, k: int) -> np.ndarray:
    """Indices of the k largest values, sorted by value in descending order.

    Target O(n + k log k) instead of O(n log n): ``np.argpartition``.
    """
    raise NotImplementedError("TODO: top_k_indices")


# ---------------------------------------------------------------------------
# Exercise 10 ⭐⭐ – EWMA (a loop is allowed here)
# ---------------------------------------------------------------------------
def ewma(x: np.ndarray, alpha: float) -> np.ndarray:
    """Exponentially weighted moving average.

    y_0 = x_0,  y_t = alpha * x_t + (1 - alpha) * y_{t-1}
    ``alpha`` must lie in (0, 1], otherwise ``ValueError``.

    You may use a loop here (the recursion is sequential).
    Bonus: compare with ``pd.Series(x).ewm(alpha=alpha, adjust=False).mean()``.
    """
    raise NotImplementedError("TODO: ewma")


# ---------------------------------------------------------------------------
# Exercise 11 ⭐ – Fancy indexing
# ---------------------------------------------------------------------------
def one_hot(labels: np.ndarray, n_classes: int) -> np.ndarray:
    """Labels (n,) with values in [0, n_classes) -> matrix (n, n_classes) of 0/1.

    Labels out of range -> ``ValueError``.
    """
    raise NotImplementedError("TODO: one_hot")


# ---------------------------------------------------------------------------
# Exercise 12 ⭐ – Linear algebra: portfolio volatility
# ---------------------------------------------------------------------------
def portfolio_volatility(weights: np.ndarray, cov: np.ndarray) -> float:
    """sigma_p = sqrt(w^T Σ w)."""
    raise NotImplementedError("TODO: portfolio_volatility")


# ---------------------------------------------------------------------------
# Exercise 13 ⭐⭐ – Least squares
# ---------------------------------------------------------------------------
def least_squares(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Solve min_β ||Xβ - y||² and return β (k,).

    Allowed: ``np.linalg.lstsq``. Not allowed: ``np.linalg.inv`` (why? → README).
    """
    raise NotImplementedError("TODO: least_squares")


# ---------------------------------------------------------------------------
# Exercise 14 ⭐⭐ – Boolean masking: clipping outliers & drawdown
# ---------------------------------------------------------------------------
def winsorize_std(x: np.ndarray, n_std: float) -> np.ndarray:
    """Set values outside mean ± n_std * std (ddof=1) to the boundary.

    The original array must NOT be modified.
    """
    raise NotImplementedError("TODO: winsorize_std")


def drawdown(prices: np.ndarray) -> np.ndarray:
    """Drawdown series 1 - p_t / max(p_0..p_t) – vectorized.

    Hint: ``np.maximum.accumulate`` (a ufunc "accumulate").
    """
    raise NotImplementedError("TODO: drawdown")


# ---------------------------------------------------------------------------
# Exercise 15 ⭐⭐⭐ – Mandelbrot set (vectorized over all pixels)
# ---------------------------------------------------------------------------
def mandelbrot_counts(c: np.ndarray, max_iter: int) -> np.ndarray:
    """Escape times of the Mandelbrot iteration for an array of complex numbers ``c``.

    z_0 = 0,  z_{n+1} = z_n^2 + c.  Result per point: the smallest n >= 1 with
    |z_n| > 2, or ``max_iter`` if that never happens. Result: int array
    with the shape of ``c``.

    A loop over the *iterations* is allowed, but NOT over the pixels.
    Afterwards: 📊 plot the result with ``plt.imshow`` (see README).
    """
    raise NotImplementedError("TODO: mandelbrot_counts")
