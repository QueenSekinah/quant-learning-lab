"""Finance 03 – Portfolio theory & risk management.

Run: ``pytest basics/finance/03_portfolio_risk``

Returns r are simple per-period returns as a 1D array (or 2D: time × assets).
``periods`` = periods per year (252 for days). ``np.linalg.solve`` is allowed.
"""

from __future__ import annotations

from statistics import NormalDist

import numpy as np


# ---------------------------------------------------------------------------
# Exercise 1 ⭐ – Annualization
# ---------------------------------------------------------------------------
def annualize_return(r: np.ndarray, periods: int = 252) -> float:
    """Geometric: (Π(1 + r))^(periods / n) - 1."""
    raise NotImplementedError("TODO: annualize_return")


def annualize_vol(r: np.ndarray, periods: int = 252) -> float:
    """std(r, ddof=1) * sqrt(periods)  (the square-root-of-T rule, valid only for iid returns!)."""
    raise NotImplementedError("TODO: annualize_vol")


# ---------------------------------------------------------------------------
# Exercise 2 ⭐⭐ – Risk-adjusted metrics
# ---------------------------------------------------------------------------
def sharpe_ratio(r: np.ndarray, rf: float = 0.0, periods: int = 252) -> float:
    """Annualized Sharpe ratio: mean(r - rf/periods) / std(r, ddof=1) * sqrt(periods).
    rf is the ANNUAL risk-free rate."""
    raise NotImplementedError("TODO: sharpe_ratio")


def sortino_ratio(r: np.ndarray, target: float = 0.0, periods: int = 252) -> float:
    """mean(r - target) / downside_dev * sqrt(periods),
    downside_dev = sqrt(mean(min(r - target, 0)²)) (over ALL observations)."""
    raise NotImplementedError("TODO: sortino_ratio")


def max_drawdown(equity: np.ndarray) -> float:
    """Largest relative decline of an equity curve (a positive number)."""
    raise NotImplementedError("TODO: max_drawdown")


def calmar_ratio(r: np.ndarray, periods: int = 252) -> float:
    """annualize_return / max_drawdown of the equity curve Π(1 + r) (starting at 1)."""
    raise NotImplementedError("TODO: calmar_ratio")


# ---------------------------------------------------------------------------
# Exercise 3 ⭐ – CAPM beta & alpha
# ---------------------------------------------------------------------------
def beta_alpha(asset: np.ndarray, market: np.ndarray, periods: int = 252) -> tuple[float, float]:
    """OLS asset = α + β market + ε -> (β, annualized α = α * periods)."""
    raise NotImplementedError("TODO: beta_alpha")


# ---------------------------------------------------------------------------
# Exercise 4 ⭐⭐⭐ – Markowitz: the efficient frontier in closed form
# ---------------------------------------------------------------------------
def portfolio_stats(w: np.ndarray, mu: np.ndarray, cov: np.ndarray) -> tuple[float, float]:
    """(expected return wᵀμ, volatility sqrt(wᵀΣw))."""
    raise NotImplementedError("TODO: portfolio_stats")


def frontier_weights(mu: np.ndarray, cov: np.ndarray, target: float) -> np.ndarray:
    """Minimum-variance weights for the target return m (short selling allowed, Σw = 1).

    With a = Σ⁻¹1, b = Σ⁻¹μ, A = 1ᵀa, B = 1ᵀb, C = μᵀb, D = AC - B²:
    w = ((C - B m) a + (A m - B) b) / D
    """
    raise NotImplementedError("TODO: frontier_weights")


def efficient_frontier(mu: np.ndarray, cov: np.ndarray, targets: np.ndarray) -> np.ndarray:
    """Volatilities of the frontier portfolios for every target return (array)."""
    raise NotImplementedError("TODO: efficient_frontier")


# ---------------------------------------------------------------------------
# Exercise 5 ⭐⭐ – Value at risk & expected shortfall
# ---------------------------------------------------------------------------
def historical_var(r: np.ndarray, alpha: float = 0.05) -> float:
    """VaR as a positive loss number: -quantile_alpha(r) (np.quantile, default interpolation)."""
    raise NotImplementedError("TODO: historical_var")


def historical_cvar(r: np.ndarray, alpha: float = 0.05) -> float:
    """Expected shortfall: -mean of all r <= quantile_alpha(r)."""
    raise NotImplementedError("TODO: historical_cvar")


def parametric_var(mu: float, sigma: float, alpha: float = 0.05) -> float:
    """Normal VaR: -(μ + σ z_alpha)  with z_alpha = Φ⁻¹(alpha) (negative)."""
    raise NotImplementedError("TODO: parametric_var")


# ---------------------------------------------------------------------------
# Exercise 6 ⭐⭐⭐ – Risk contributions & risk parity
# ---------------------------------------------------------------------------
def risk_contributions(w: np.ndarray, cov: np.ndarray) -> np.ndarray:
    """RC_i = w_i (Σw)_i / σ_p.  Euler decomposition: Σ RC_i = σ_p."""
    raise NotImplementedError("TODO: risk_contributions")


def risk_parity_weights(cov: np.ndarray, n_iter: int = 500, tol: float = 1e-12) -> np.ndarray:
    """Long-only weights (Σw = 1) with EQUAL risk contributions.

    A simple fixed-point iteration converges well:
    w_i <- w_i * sqrt(σ_p / (N · RC_i))  ... normalize ... repeat.
    Start: inverse volatility.
    """
    raise NotImplementedError("TODO: risk_parity_weights")


# ---------------------------------------------------------------------------
# Exercise 7 ⭐⭐ – Covariance shrinkage
# ---------------------------------------------------------------------------
def shrink_covariance(sample_cov: np.ndarray, delta: float) -> np.ndarray:
    """(1 - δ) S + δ F  with the target matrix F = (trace(S) / N) · I.

    Makes a singular matrix (e.g. because T < N) positive definite and
    stabilizes the optimization. 0 <= δ <= 1, otherwise ValueError.
    """
    raise NotImplementedError("TODO: shrink_covariance")


# ---------------------------------------------------------------------------
# Exercise 8 ⭐⭐ – The growth-optimal (Kelly) portfolio
# ---------------------------------------------------------------------------
def kelly_weights(mu: np.ndarray, cov: np.ndarray, rf: float = 0.0) -> np.ndarray:
    """Maximizes the log growth rate g(w) ≈ rf + wᵀ(μ - rf) - ½ wᵀΣw  =>  w* = Σ⁻¹(μ - rf).
    (May be levered: Σw* does NOT have to be 1.)"""
    raise NotImplementedError("TODO: kelly_weights")
