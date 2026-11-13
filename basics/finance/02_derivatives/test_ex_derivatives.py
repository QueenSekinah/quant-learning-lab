"""Tests for finance 02 – Derivatives.  Run: pytest basics/finance/02_derivatives"""

import math

import numpy as np
import pytest
from numpy.testing import assert_allclose

from ex_derivatives import (
    binomial_crr,
    black_scholes,
    bs_greeks,
    bull_call_spread_payoff,
    call_payoff,
    delta_hedge_pnl,
    forward_price,
    implied_vol,
    mc_european,
    norm_cdf,
    put_from_parity,
    put_payoff,
    straddle_payoff,
)

S, K, T, R, SIG = 100.0, 100.0, 1.0, 0.05, 0.2


def gbm(s0, mu, sigma, t, n_steps, n_paths, rng):
    dt = t / n_steps
    z = rng.standard_normal((n_paths, n_steps))
    log_paths = np.cumsum((mu - 0.5 * sigma**2) * dt + sigma * math.sqrt(dt) * z, axis=1)
    return s0 * np.exp(np.column_stack([np.zeros(n_paths), log_paths]))


# Exercise 1
def test_payoffs():
    s = np.array([80.0, 100.0, 120.0])
    assert_allclose(call_payoff(s, 100), [0, 0, 20])
    assert_allclose(put_payoff(s, 100), [20, 0, 0])
    assert_allclose(straddle_payoff(s, 100), [20, 0, 20])
    assert_allclose(bull_call_spread_payoff(np.array([90.0, 105.0, 130.0]), 100, 110), [0, 5, 10])


# Exercise 2
def test_no_arbitrage_relations():
    assert forward_price(100, 0.05, 2.0) == pytest.approx(100 * math.exp(0.1))
    assert forward_price(100, 0.05, 1.0, q=0.05) == pytest.approx(100.0)
    call = black_scholes(S, K, T, R, SIG, "call")
    assert put_from_parity(call, S, K, R, T) == pytest.approx(black_scholes(S, K, T, R, SIG, "put"))


# Exercise 3
def test_black_scholes_reference_values():
    assert norm_cdf(0.0) == 0.5
    assert norm_cdf(1.96) == pytest.approx(0.9750021, abs=1e-6)
    assert black_scholes(S, K, T, R, SIG, "call") == pytest.approx(10.450584, abs=1e-5)
    assert black_scholes(S, K, T, R, SIG, "put") == pytest.approx(5.573526, abs=1e-5)
    assert black_scholes(110, 100, 0.0, R, SIG, "call") == 10.0  # expiry: intrinsic value
    with pytest.raises(ValueError):
        black_scholes(S, K, T, R, SIG, "straddle")


def test_black_scholes_bounds():
    for k in (50.0, 90.0, 100.0, 150.0):
        c = black_scholes(S, k, T, R, SIG, "call")
        assert max(S - k * math.exp(-R * T), 0) <= c <= S


# Exercise 4
@pytest.mark.parametrize("option", ["call", "put"])
def test_greeks_vs_finite_differences(option):
    g = bs_greeks(S, 105.0, 0.75, R, 0.25, option)
    v = lambda **kw: black_scholes(**{"s": S, "k": 105.0, "t": 0.75, "r": R, "sigma": 0.25,  # noqa: E731
                                     "option": option, **kw})
    h = 1e-4
    assert g["delta"] == pytest.approx((v(s=S + h) - v(s=S - h)) / (2 * h), rel=1e-5)
    assert g["gamma"] == pytest.approx((v(s=S + 0.01) - 2 * v() + v(s=S - 0.01)) / 1e-4, rel=1e-3)
    assert g["vega"] == pytest.approx((v(sigma=0.25 + h) - v(sigma=0.25 - h)) / (2 * h), rel=1e-5)
    assert g["theta"] == pytest.approx(-(v(t=0.75 + h) - v(t=0.75 - h)) / (2 * h), rel=1e-4)
    assert g["rho"] == pytest.approx((v(r=R + h) - v(r=R - h)) / (2 * h), rel=1e-5)


def test_greeks_relations():
    gc = bs_greeks(S, K, T, R, SIG, "call")
    gp = bs_greeks(S, K, T, R, SIG, "put")
    assert gc["delta"] - gp["delta"] == pytest.approx(1.0)  # from parity
    assert gc["gamma"] == pytest.approx(gp["gamma"])
    assert gc["vega"] == pytest.approx(gp["vega"])


# Exercise 5
@pytest.mark.parametrize(("k", "sigma", "option"),
                         [(100, 0.2, "call"), (60, 0.5, "call"), (140, 0.15, "call"),
                          (90, 0.35, "put"), (120, 0.05, "put"), (100, 1.5, "call")])
def test_implied_vol_roundtrip(k, sigma, option):
    price = black_scholes(S, k, T, R, sigma, option)
    assert implied_vol(price, S, k, T, R, option) == pytest.approx(sigma, abs=1e-7)


def test_implied_vol_rejects_arbitrage():
    with pytest.raises(ValueError):
        implied_vol(100.5, S, K, T, R, "call")  # more expensive than the stock
    with pytest.raises(ValueError):
        implied_vol(1.0, S, 50.0, T, R, "call")  # below the intrinsic value


# Exercise 6
def test_binomial_converges_and_american_premium():
    euro = binomial_crr(S, K, T, R, SIG, 1000, "call")
    assert euro == pytest.approx(black_scholes(S, K, T, R, SIG, "call"), abs=0.01)
    # American call without dividends = European call (early exercise never pays off)
    assert binomial_crr(S, K, T, R, SIG, 500, "call", american=True) == pytest.approx(
        binomial_crr(S, K, T, R, SIG, 500, "call"), abs=1e-10)
    am_put = binomial_crr(S, K, T, R, SIG, 500, "put", american=True)
    eu_put = binomial_crr(S, K, T, R, SIG, 500, "put")
    assert am_put > eu_put + 0.2  # early-exercise premium of the put
    assert am_put == pytest.approx(6.09, abs=0.02)


# Exercise 7
def test_monte_carlo_pricing():
    rng = np.random.default_rng(11)
    exact = black_scholes(S, K, T, R, SIG, "call")
    price, se = mc_european(S, K, T, R, SIG, 400_000, rng, "call")
    assert price == pytest.approx(exact, abs=4 * se)
    price_a, se_a = mc_european(S, K, T, R, SIG, 400_000, rng, "call", antithetic=True)
    assert price_a == pytest.approx(exact, abs=4 * se_a)
    assert se_a < se
    put, se_p = mc_european(S, K, T, R, SIG, 200_000, rng, "put")
    assert put == pytest.approx(black_scholes(S, K, T, R, SIG, "put"), abs=4 * se_p)


# Exercise 8
def test_delta_hedging_error_shrinks():
    rng = np.random.default_rng(3)
    coarse = delta_hedge_pnl(gbm(S, 0.1, SIG, T, 12, 4000, rng), K, T, R, SIG)
    fine = delta_hedge_pnl(gbm(S, 0.1, SIG, T, 252, 4000, rng), K, T, R, SIG)
    assert coarse.shape == (4000,)
    assert abs(fine.mean()) < 0.1  # no profit/loss on average (correct vol)
    assert fine.std() < coarse.std() / 2.5  # error ~ 1/sqrt(number of hedges)
    assert fine.std() < 0.6
