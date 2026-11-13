"""Tests for math 05 – Stochastic processes.  Run: pytest basics/math/05_stochastic_processes"""

import numpy as np
import pytest
from numpy.testing import assert_allclose

from ex_stochastic import (
    brownian_bridge,
    brownian_motion,
    estimate_ou,
    gbm_paths,
    ito_integral_w_dw,
    ou_paths,
    poisson_arrivals,
    prob_max_exceeds,
    quadratic_variation,
    simulate_markov_chain,
    simulate_max_exceeds,
    stratonovich_integral_w_dw,
)


@pytest.fixture
def rng():
    return np.random.default_rng(31)


# Exercise 1
def test_brownian_motion(rng):
    times, w = brownian_motion(20_000, 100, 2.0, rng)
    assert times.shape == (101,) and w.shape == (20_000, 101)
    assert times[0] == 0.0 and times[-1] == pytest.approx(2.0)
    assert_allclose(w[:, 0], 0.0)
    assert w[:, -1].mean() == pytest.approx(0.0, abs=0.05)
    assert w[:, -1].var() == pytest.approx(2.0, rel=0.05)
    # independent increments: Cov(W_1, W_2 - W_1) ≈ 0
    assert abs(np.cov(w[:, 50], w[:, 100] - w[:, 50])[0, 1]) < 0.03


# Exercise 2
def test_gbm(rng):
    times, s = gbm_paths(100.0, 0.08, 0.3, 1.0, 50, 200_000, rng)
    assert s.shape == (200_000, 51)
    assert_allclose(s[:, 0], 100.0)
    assert (s > 0).all()
    assert s[:, -1].mean() == pytest.approx(100 * np.exp(0.08), rel=0.01)
    log_ret = np.log(s[:, -1] / 100)
    assert log_ret.mean() == pytest.approx(0.08 - 0.5 * 0.09, abs=0.005)
    assert log_ret.std() == pytest.approx(0.3, rel=0.01)


# Exercise 3
def test_ou_long_run(rng):
    _, x = ou_paths(5.0, 2.0, 1.0, 0.5, 10.0, 500, 20_000, rng)
    end = x[:, -1]
    assert end.mean() == pytest.approx(1.0, abs=0.01)
    assert end.var() == pytest.approx(0.25 / 4.0, rel=0.05)
    assert_allclose(x[:, 0], 5.0)


# Exercise 4
def test_poisson(rng):
    counts = [len(poisson_arrivals(3.0, 10.0, rng)) for _ in range(4000)]
    assert np.mean(counts) == pytest.approx(30.0, rel=0.02)
    assert np.var(counts) == pytest.approx(30.0, rel=0.1)  # Poisson: variance = mean
    arr = poisson_arrivals(5.0, 1.0, rng)
    assert np.all(np.diff(arr) > 0) and (arr <= 1.0).all()


# Exercise 5
def test_quadratic_variation_and_integrals(rng):
    _, w = brownian_motion(1, 200_000, 1.0, rng)
    path = w[0]
    assert quadratic_variation(path) == pytest.approx(1.0, rel=0.01)
    wt = path[-1]
    assert ito_integral_w_dw(path) == pytest.approx((wt**2 - 1.0) / 2, abs=0.01)
    assert stratonovich_integral_w_dw(path) == pytest.approx(wt**2 / 2, abs=1e-10)
    smooth = np.sin(np.linspace(0, 1, 100_001))
    assert quadratic_variation(smooth) < 1e-4  # smooth paths: QV -> 0


# Exercise 6
def test_markov_chain_frequencies(rng):
    p = np.array([[0.9, 0.075, 0.025], [0.15, 0.8, 0.05], [0.25, 0.25, 0.5]])
    states = simulate_markov_chain(p, 0, 300_000, rng)
    assert states.shape == (300_001,) and states[0] == 0
    freq = np.bincount(states, minlength=3) / states.size
    assert_allclose(freq, [0.625, 0.3125, 0.0625], atol=0.01)


# Exercise 7
def test_estimate_ou(rng):
    dt = 1 / 252
    _, x = ou_paths(0.0, 5.0, 2.0, 0.8, 100.0, 100 * 252, 1, rng)
    theta, mu, sigma = estimate_ou(x[0], dt)
    assert theta == pytest.approx(5.0, rel=0.25)
    assert mu == pytest.approx(2.0, abs=0.1)
    assert sigma == pytest.approx(0.8, rel=0.05)


# Exercise 8
def test_reflection_principle(rng):
    assert prob_max_exceeds(1.0, 1.0) == pytest.approx(0.317311, abs=1e-6)
    assert prob_max_exceeds(2.0, 4.0) == pytest.approx(prob_max_exceeds(1.0, 1.0))  # scaling
    sim = simulate_max_exceeds(1.0, 1.0, 10_000, 1000, rng)
    assert sim == pytest.approx(0.3173, abs=0.03)
    assert sim < prob_max_exceeds(1.0, 1.0) + 0.01  # a discrete grid underestimates


# Exercise 9
def test_brownian_bridge(rng):
    b = brownian_bridge(50_000, 100, rng)
    assert_allclose(b[:, 0], 0.0)
    assert_allclose(b[:, -1], 0.0, atol=1e-12)
    assert b[:, 50].var() == pytest.approx(0.25, rel=0.05)
    assert b[:, 25].var() == pytest.approx(0.25 * 0.75, rel=0.05)
