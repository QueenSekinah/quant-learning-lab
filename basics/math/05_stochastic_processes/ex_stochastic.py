"""Math 05 – Stochastic processes: simulate, estimate, understand.

Run: ``pytest basics/math/05_stochastic_processes``

Convention for path simulations: return (times, paths) with
times.shape == (n_steps + 1,) and paths.shape == (n_paths, n_steps + 1);
column 0 is the starting value. Everything vectorized (no loop over paths).
"""

from __future__ import annotations

from statistics import NormalDist

import numpy as np


# ---------------------------------------------------------------------------
# Exercise 1 ⭐ – Brownian motion
# ---------------------------------------------------------------------------
def brownian_motion(n_paths: int, n_steps: int, t: float,
                    rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """W_0 = 0, independent increments W_{t+dt} - W_t ~ N(0, dt)."""
    raise NotImplementedError("TODO: brownian_motion")


# ---------------------------------------------------------------------------
# Exercise 2 ⭐⭐ – Geometric Brownian motion (exact solution)
# ---------------------------------------------------------------------------
def gbm_paths(s0: float, mu: float, sigma: float, t: float, n_steps: int, n_paths: int,
              rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """dS = μS dt + σS dW  =>  S_t = S_0 exp((μ - σ²/2) t + σ W_t).

    Use the EXACT solution (no Euler) – then there is no discretization
    error. E[S_t] = S_0 e^{μt}.
    """
    raise NotImplementedError("TODO: gbm_paths")


# ---------------------------------------------------------------------------
# Exercise 3 ⭐⭐ – Ornstein-Uhlenbeck (mean reversion), exact discretization
# ---------------------------------------------------------------------------
def ou_paths(x0: float, theta: float, mu: float, sigma: float, t: float, n_steps: int,
             n_paths: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """dX = θ(μ - X) dt + σ dW.  Exactly:

    X_{t+dt} = μ + (X_t - μ) e^{-θ dt} + σ sqrt((1 - e^{-2θ dt}) / (2θ)) Z

    In the long run: mean μ, variance σ² / (2θ). A model for spreads, interest rates, volatility.
    """
    raise NotImplementedError("TODO: ou_paths")


# ---------------------------------------------------------------------------
# Exercise 4 ⭐ – Poisson process
# ---------------------------------------------------------------------------
def poisson_arrivals(rate: float, t: float, rng: np.random.Generator) -> np.ndarray:
    """Arrival times in [0, t] via exponential inter-arrival times (mean 1/rate).

    A model for order arrivals in the order book. Returns: a sorted array.
    """
    raise NotImplementedError("TODO: poisson_arrivals")


# ---------------------------------------------------------------------------
# Exercise 5 ⭐⭐ – Quadratic variation & Itô vs. Stratonovich
# ---------------------------------------------------------------------------
def quadratic_variation(path: np.ndarray) -> float:
    """Σ (X_{k+1} - X_k)². For Brownian motion -> t (not 0!)."""
    raise NotImplementedError("TODO: quadratic_variation")


def ito_integral_w_dw(w: np.ndarray) -> float:
    """Itô sum Σ W_k (W_{k+1} - W_k) (LEFT point).  -> (W_T² - T) / 2"""
    raise NotImplementedError("TODO: ito_integral_w_dw")


def stratonovich_integral_w_dw(w: np.ndarray) -> float:
    """Stratonovich sum Σ (W_k + W_{k+1})/2 (W_{k+1} - W_k)  -> W_T² / 2"""
    raise NotImplementedError("TODO: stratonovich_integral_w_dw")


# ---------------------------------------------------------------------------
# Exercise 6 ⭐⭐ – Simulating a Markov chain
# ---------------------------------------------------------------------------
def simulate_markov_chain(p: np.ndarray, x0: int, n_steps: int,
                          rng: np.random.Generator) -> np.ndarray:
    """State sequence (length n_steps + 1) of a chain with transition matrix p.

    Hint: cumulative rows ``np.cumsum(p, axis=1)`` + ``np.searchsorted``.
    """
    raise NotImplementedError("TODO: simulate_markov_chain")


# ---------------------------------------------------------------------------
# Exercise 7 ⭐⭐⭐ – Estimating OU parameters (AR(1) regression)
# ---------------------------------------------------------------------------
def estimate_ou(x: np.ndarray, dt: float) -> tuple[float, float, float]:
    """Estimate (θ, μ, σ) from a discretely observed OU path.

    Regress x_{k+1} = a + b x_k + ε (OLS). Then
      θ = -ln(b) / dt,   μ = a / (1 - b),   σ = std(ε) * sqrt(2θ / (1 - b²))
    The basis of every mean-reversion strategy (half-life = ln 2 / θ).
    """
    raise NotImplementedError("TODO: estimate_ou")


# ---------------------------------------------------------------------------
# Exercise 8 ⭐⭐ – Reflection principle
# ---------------------------------------------------------------------------
def prob_max_exceeds(a: float, t: float) -> float:
    """P(max_{s<=t} W_s >= a) = 2 P(W_t >= a) = 2 (1 - Φ(a / √t))  for a > 0.

    Application: the probability that a barrier / a stop-loss is touched.
    """
    raise NotImplementedError("TODO: prob_max_exceeds")


def simulate_max_exceeds(a: float, t: float, n_paths: int, n_steps: int,
                         rng: np.random.Generator) -> float:
    """Monte Carlo estimate of :func:`prob_max_exceeds`.
    (Why is it systematically too LOW on a coarse grid?)"""
    raise NotImplementedError("TODO: simulate_max_exceeds")


# ---------------------------------------------------------------------------
# Exercise 9 ⭐ – Brownian bridge
# ---------------------------------------------------------------------------
def brownian_bridge(n_paths: int, n_steps: int, rng: np.random.Generator) -> np.ndarray:
    """B_t = W_t - t W_1 on [0, 1]: starts AND ends at 0. Var(B_t) = t(1 - t).

    Returns: paths only, shape (n_paths, n_steps + 1).
    """
    raise NotImplementedError("TODO: brownian_bridge")
