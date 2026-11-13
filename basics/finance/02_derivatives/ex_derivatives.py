"""Finance 02 – Derivatives: payoffs, Black-Scholes, Greeks, trees, Monte Carlo, hedging.

Run: ``pytest basics/finance/02_derivatives``

Rules: no scipy – build the normal distribution yourself from ``math.erf``. Times
in years, continuously compounded rates, annualized volatility.
option is "call" or "put" (otherwise ValueError).
"""

from __future__ import annotations

import math

import numpy as np


# ---------------------------------------------------------------------------
# Exercise 1 ⭐ – Payoffs (vectorized)
# ---------------------------------------------------------------------------
def call_payoff(s: np.ndarray, k: float) -> np.ndarray:
    """max(S - K, 0)."""
    raise NotImplementedError("TODO: call_payoff")


def put_payoff(s: np.ndarray, k: float) -> np.ndarray:
    """max(K - S, 0)."""
    raise NotImplementedError("TODO: put_payoff")


def straddle_payoff(s: np.ndarray, k: float) -> np.ndarray:
    """Long call + long put with the same strike: a bet on movement, in either direction."""
    raise NotImplementedError("TODO: straddle_payoff")


def bull_call_spread_payoff(s: np.ndarray, k1: float, k2: float) -> np.ndarray:
    """Long call K1, short call K2 (K1 < K2): capped profit if the price rises."""
    raise NotImplementedError("TODO: bull_call_spread_payoff")


# ---------------------------------------------------------------------------
# Exercise 2 ⭐ – No-arbitrage relations
# ---------------------------------------------------------------------------
def forward_price(s: float, r: float, t: float, q: float = 0.0) -> float:
    """Fair forward price F = S e^{(r - q) T} (q = continuous dividend yield)."""
    raise NotImplementedError("TODO: forward_price")


def put_from_parity(call: float, s: float, k: float, r: float, t: float) -> float:
    """Put-call parity: C - P = S - K e^{-rT}  ->  P = C - S + K e^{-rT}."""
    raise NotImplementedError("TODO: put_from_parity")


# ---------------------------------------------------------------------------
# Exercise 3 ⭐⭐ – Black-Scholes
# ---------------------------------------------------------------------------
def norm_cdf(x: float) -> float:
    """Φ(x) = ½ (1 + erf(x / √2))."""
    raise NotImplementedError("TODO: norm_cdf")


def norm_pdf(x: float) -> float:
    """φ(x) = e^{-x²/2} / √(2π)."""
    raise NotImplementedError("TODO: norm_pdf")


def _check_option(option: str) -> None:
    """Checks the option type. [given]"""
    if option not in ("call", "put"):
        raise ValueError(f"option must be 'call' or 'put', not {option!r}")


def black_scholes(s: float, k: float, t: float, r: float, sigma: float,
                  option: str = "call") -> float:
    """European option. t <= 0 -> intrinsic value.

    d1 = (ln(S/K) + (r + σ²/2) T) / (σ√T),  d2 = d1 - σ√T
    Call = S Φ(d1) - K e^{-rT} Φ(d2),  Put = K e^{-rT} Φ(-d2) - S Φ(-d1)
    """
    raise NotImplementedError("TODO: black_scholes")


# ---------------------------------------------------------------------------
# Exercise 4 ⭐⭐ – Greeks (analytical)
# ---------------------------------------------------------------------------
def bs_greeks(s: float, k: float, t: float, r: float, sigma: float,
              option: str = "call") -> dict[str, float]:
    """{"delta", "gamma", "vega", "theta", "rho"}.

    * vega: per 1.0 of volatility (so ×0.01 for "per vol point")
    * theta: derivative with respect to CALENDAR time per year (usually negative), i.e. -∂V/∂T
    * rho: per 1.0 of interest rate
    """
    raise NotImplementedError("TODO: bs_greeks")


# ---------------------------------------------------------------------------
# Exercise 5 ⭐⭐⭐ – Implied volatility (Newton + bisection as a fallback)
# ---------------------------------------------------------------------------
def implied_vol(price: float, s: float, k: float, t: float, r: float,
                option: str = "call", tol: float = 1e-10) -> float:
    """σ with black_scholes(..., σ) == price.

    First check the no-arbitrage bounds (call: max(S - Ke^{-rT}, 0) < price < S;
    put: max(Ke^{-rT} - S, 0) < price < Ke^{-rT}) -> otherwise ValueError.
    Newton with vega; if Newton leaves the interval [1e-6, 5] or vega is
    tiny, bisect.
    """
    raise NotImplementedError("TODO: implied_vol")


# ---------------------------------------------------------------------------
# Exercise 6 ⭐⭐ – Binomial tree (Cox-Ross-Rubinstein), European & American
# ---------------------------------------------------------------------------
def binomial_crr(s: float, k: float, t: float, r: float, sigma: float, n: int,
                 option: str = "call", american: bool = False) -> float:
    """u = e^{σ√Δt}, d = 1/u, p = (e^{rΔt} - d) / (u - d).

    Backward induction (vectorized over the nodes of one level).
    american=True: at every node, max(continuation value, intrinsic value).
    """
    raise NotImplementedError("TODO: binomial_crr")


# ---------------------------------------------------------------------------
# Exercise 7 ⭐⭐ – Monte Carlo pricing
# ---------------------------------------------------------------------------
def mc_european(s: float, k: float, t: float, r: float, sigma: float, n_paths: int,
                rng: np.random.Generator, option: str = "call",
                antithetic: bool = False) -> tuple[float, float]:
    """(price, standard error) by simulating S_T under the risk-neutral measure:
    S_T = S exp((r - σ²/2) T + σ √T Z).

    antithetic=True: n_paths/2 normal draws z, use z and -z; standard error
    from the pair means.
    """
    raise NotImplementedError("TODO: mc_european")


# ---------------------------------------------------------------------------
# Exercise 8 ⭐⭐⭐ – Simulating discrete delta hedging
# ---------------------------------------------------------------------------
def delta_hedge_pnl(s_paths: np.ndarray, k: float, t: float, r: float, sigma: float) -> np.ndarray:
    """PnL of a trader who SELLS a call at the BS price at t=0 and delta-hedges
    it discretely. s_paths: (n_paths, n_steps + 1), equally spaced over [0, T].

    t=0: cash = C_0 - Δ_0 S_0.  Every step: cash accrues interest (e^{rΔt}),
    new Δ (BS with the remaining time to expiry), cash -= (Δ_new - Δ_old) S.
    End: PnL = cash + Δ S_T - max(S_T - K, 0).  Returns: array (n_paths,).

    With continuous hedging the PnL would be 0 – with discrete hedging it is
    noisy, with a standard deviation ∝ 1/√(n_steps).
    """
    raise NotImplementedError("TODO: delta_hedge_pnl")
