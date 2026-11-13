"""Math 07 – Time series analysis.

Run: ``pytest basics/math/07_time_series``

NumPy implementations; ``scipy.stats`` only for distribution functions
(e.g. chi² p-values). Watch out for look-ahead everywhere: a value at time t
may only use data up to and including t (or t-1).
"""

from __future__ import annotations

import numpy as np
from scipy import stats


# ---------------------------------------------------------------------------
# Exercise 1 ⭐ – Autocorrelation function
# ---------------------------------------------------------------------------
def acf(x: np.ndarray, max_lag: int) -> np.ndarray:
    """ρ̂(k) for k = 0..max_lag (ρ̂(0) = 1), the standard estimator dividing by n:

    ρ̂(k) = Σ_{t=k}^{n-1} (x_t - x̄)(x_{t-k} - x̄) / Σ (x_t - x̄)²
    """
    raise NotImplementedError("TODO: acf")


# ---------------------------------------------------------------------------
# Exercise 2 ⭐ – Simulating and estimating an AR(1)
# ---------------------------------------------------------------------------
def simulate_ar1(phi: float, sigma: float, n: int, rng: np.random.Generator,
                 c: float = 0.0, x0: float = 0.0) -> np.ndarray:
    """x_t = c + φ x_{t-1} + σ ε_t,  x_0 = x0,  length n."""
    raise NotImplementedError("TODO: simulate_ar1")


def fit_ar1(x: np.ndarray) -> tuple[float, float, float]:
    """OLS of x_t on (1, x_{t-1}) -> (c, φ, σ) with σ = std of the residuals (ddof=2)."""
    raise NotImplementedError("TODO: fit_ar1")


def half_life(phi: float) -> float:
    """Half-life of the mean reversion in periods: -ln 2 / ln φ. φ ∉ (0, 1) -> ValueError."""
    raise NotImplementedError("TODO: half_life")


# ---------------------------------------------------------------------------
# Exercise 3 ⭐⭐ – Ljung-Box test for autocorrelation
# ---------------------------------------------------------------------------
def ljung_box(x: np.ndarray, lags: int) -> tuple[float, float]:
    """Q = n(n+2) Σ_{k=1}^{lags} ρ̂(k)² / (n - k),  p = P(χ²_lags > Q)."""
    raise NotImplementedError("TODO: ljung_box")


# ---------------------------------------------------------------------------
# Exercise 4 ⭐⭐⭐ – GARCH(1,1): volatility clustering
# ---------------------------------------------------------------------------
def simulate_garch11(omega: float, alpha: float, beta: float, n: int,
                     rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """r_t = σ_t z_t,  σ²_t = ω + α r²_{t-1} + β σ²_{t-1}.

    Start: σ²_0 = ω / (1 - α - β) (the unconditional variance; require α + β < 1,
    otherwise ValueError). Returns (r, σ²), both of length n.
    """
    raise NotImplementedError("TODO: simulate_garch11")


def garch11_neg_loglik(params: np.ndarray, r: np.ndarray) -> float:
    """Negative Gaussian log-likelihood of GARCH(1,1) for params = (ω, α, β).

    σ²_0 = sample variance of r; then the recursion as above.
    -LL = ½ Σ [log(2π) + log σ²_t + r_t² / σ²_t].
    Invalid parameters (ω <= 0, α < 0, β < 0, α + β >= 1) -> np.inf.
    Afterwards, minimize it with scipy.optimize (📊 exercise in the README).
    """
    raise NotImplementedError("TODO: garch11_neg_loglik")


# ---------------------------------------------------------------------------
# Exercise 5 ⭐⭐ – EWMA volatility (RiskMetrics) WITHOUT look-ahead
# ---------------------------------------------------------------------------
def ewma_volatility(r: np.ndarray, lam: float = 0.94) -> np.ndarray:
    """Volatility FORECAST for every day t from data up to t-1:

    σ²_0 = r_0²;  σ²_t = λ σ²_{t-1} + (1 - λ) r²_{t-1}.  Returns: σ_t (length n).
    """
    raise NotImplementedError("TODO: ewma_volatility")


# ---------------------------------------------------------------------------
# Exercise 6 ⭐⭐ – Hedge ratio & spread (the basis of pairs trading)
# ---------------------------------------------------------------------------
def hedge_ratio(y: np.ndarray, x: np.ndarray) -> tuple[float, float, np.ndarray]:
    """OLS y = α + β x + ε -> (α, β, spread = y - α - β x)."""
    raise NotImplementedError("TODO: hedge_ratio")


def rolling_zscore(x: np.ndarray, window: int) -> np.ndarray:
    """z_t = (x_t - mean(x_{t-w+1..t})) / std(..., ddof=1); the first w-1 values are NaN.

    Vectorized (e.g. with cumsum or sliding_window_view).
    """
    raise NotImplementedError("TODO: rolling_zscore")


# ---------------------------------------------------------------------------
# Exercise 7 ⭐⭐ – Variance ratio (random walk or not?)
# ---------------------------------------------------------------------------
def variance_ratio(returns: np.ndarray, q: int) -> float:
    """VR(q) = Var(q-period returns) / (q · Var(1-period returns)).

    q-period returns as OVERLAPPING sums of q consecutive returns.
    VR ≈ 1: random walk; < 1: mean reversion; > 1: momentum.
    """
    raise NotImplementedError("TODO: variance_ratio")


# ---------------------------------------------------------------------------
# Exercise 8 ⭐⭐ – Periodogram (spectral analysis via FFT)
# ---------------------------------------------------------------------------
def periodogram(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(frequencies in cycles per period, power |FFT|²/n) for frequencies
    0 < f <= 0.5 (i.e. without the zero frequency). Hint: np.fft.rfft / rfftfreq."""
    raise NotImplementedError("TODO: periodogram")
