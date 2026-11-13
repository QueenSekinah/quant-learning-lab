"""Tests for module 03 – NumPy.  Run: pytest basics/python/03_numpy"""

import time

import numpy as np
import pytest
from numpy.testing import assert_allclose, assert_array_equal

from ex_numpy import (
    correlation_from_covariance,
    covariance_matrix,
    drawdown,
    ewma,
    least_squares,
    log_returns,
    mandelbrot_counts,
    monte_carlo_pi,
    one_hot,
    pairwise_distances,
    portfolio_volatility,
    rolling_mean,
    simulate_random_walks,
    top_k_indices,
    winsorize_std,
    zscore,
)


@pytest.fixture
def rng():
    return np.random.default_rng(12345)


@pytest.fixture
def returns(rng):
    # 500 days, 4 correlated assets
    cov = np.array([[0.04, 0.01, 0.0, 0.002], [0.01, 0.09, 0.02, 0.0],
                    [0.0, 0.02, 0.0625, 0.01], [0.002, 0.0, 0.01, 0.01]]) / 252
    return rng.multivariate_normal(np.zeros(4), cov, size=500)


# Exercise 1
def test_log_returns_1d_and_2d():
    p = np.array([100.0, 110.0, 99.0])
    assert_allclose(log_returns(p), np.log([1.1, 0.9]))
    p2 = np.column_stack([p, 2 * p])
    out = log_returns(p2)
    assert out.shape == (2, 2)
    assert_allclose(out[:, 0], out[:, 1])


# Exercise 2
def test_rolling_mean_values():
    assert_allclose(rolling_mean(np.array([1, 2, 3, 4, 5]), 2), [1.5, 2.5, 3.5, 4.5])
    assert_allclose(rolling_mean(np.arange(5.0), 5), [2.0])
    assert rolling_mean(np.arange(3.0), 4).size == 0
    with pytest.raises(ValueError):
        rolling_mean(np.arange(3.0), 0)


def test_rolling_mean_is_vectorized(rng):
    x = rng.normal(size=2_000_000)
    start = time.perf_counter()
    out = rolling_mean(x, 1000)
    elapsed = time.perf_counter() - start
    assert out.shape == (2_000_000 - 999,)
    assert out[0] == pytest.approx(x[:1000].mean())
    assert elapsed < 0.5, f"too slow ({elapsed:.2f}s) – do not use a Python loop"


# Exercise 3
def test_zscore_axes(returns):
    z0 = zscore(returns, axis=0)
    assert_allclose(z0.mean(axis=0), 0, atol=1e-12)
    assert_allclose(z0.std(axis=0, ddof=1), 1)
    z1 = zscore(returns, axis=1)
    assert_allclose(z1.mean(axis=1), 0, atol=1e-12)
    assert_allclose(z1.std(axis=1, ddof=1), 1)


# Exercise 4 + 5
def test_covariance_and_correlation(returns):
    cov = covariance_matrix(returns)
    assert cov.shape == (4, 4)
    assert_allclose(cov, np.cov(returns, rowvar=False))
    corr = correlation_from_covariance(cov)
    assert_allclose(corr, np.corrcoef(returns, rowvar=False))
    assert_allclose(np.diag(corr), 1.0)


# Exercise 6
def test_pairwise_distances_small():
    a = np.array([[0.0, 0.0], [1.0, 1.0]])
    b = np.array([[3.0, 4.0], [0.0, 0.0], [1.0, 0.0]])
    expected = np.array([[5.0, 0.0, 1.0], [np.sqrt(13), np.sqrt(2), 1.0]])
    assert_allclose(pairwise_distances(a, b), expected)


def test_pairwise_distances_fast(rng):
    a, b = rng.normal(size=(1500, 3)), rng.normal(size=(1200, 3))
    start = time.perf_counter()
    d = pairwise_distances(a, b)
    assert time.perf_counter() - start < 1.0
    assert d.shape == (1500, 1200)
    assert d[17, 42] == pytest.approx(np.linalg.norm(a[17] - b[42]))


# Exercise 7
def test_random_walks_properties():
    paths = simulate_random_walks(2000, 400, np.random.default_rng(7))
    assert paths.shape == (2000, 401)
    assert_array_equal(paths[:, 0], 0)
    assert set(np.unique(np.diff(paths, axis=1))) == {-1, 1}
    # E[S_n] = 0, Var[S_n] = n
    final = paths[:, -1]
    assert abs(final.mean()) < 3 * np.sqrt(400 / 2000)
    assert final.var() == pytest.approx(400, rel=0.1)


def test_random_walks_reproducible():
    a = simulate_random_walks(5, 10, np.random.default_rng(1))
    b = simulate_random_walks(5, 10, np.random.default_rng(1))
    assert_array_equal(a, b)


# Exercise 8
def test_monte_carlo_pi():
    est = monte_carlo_pi(1_000_000, np.random.default_rng(0))
    assert est == pytest.approx(np.pi, abs=0.01)


# Exercise 9
def test_top_k_indices():
    x = np.array([5.0, 1.0, 9.0, 3.0, 7.0])
    assert_array_equal(top_k_indices(x, 3), [2, 4, 0])
    assert_array_equal(top_k_indices(x, 1), [2])
    assert_array_equal(top_k_indices(x, 5), [2, 4, 0, 3, 1])


# Exercise 10
def test_ewma():
    x = np.array([1.0, 2.0, 3.0, 4.0])
    expected = [1.0, 1.5, 2.25, 3.125]
    assert_allclose(ewma(x, 0.5), expected)
    assert_allclose(ewma(x, 1.0), x)
    with pytest.raises(ValueError):
        ewma(x, 0.0)
    with pytest.raises(ValueError):
        ewma(x, 1.5)


# Exercise 11
def test_one_hot():
    out = one_hot(np.array([0, 2, 1, 2]), 3)
    assert_array_equal(out, [[1, 0, 0], [0, 0, 1], [0, 1, 0], [0, 0, 1]])
    with pytest.raises(ValueError):
        one_hot(np.array([0, 3]), 3)


# Exercise 12
def test_portfolio_volatility():
    cov = np.diag([0.04, 0.09])
    assert portfolio_volatility(np.array([1.0, 0.0]), cov) == pytest.approx(0.2)
    assert portfolio_volatility(np.array([0.5, 0.5]), cov) == pytest.approx(
        np.sqrt(0.25 * 0.04 + 0.25 * 0.09))
    full = np.array([[0.04, 0.03], [0.03, 0.09]])
    w = np.array([0.6, 0.4])
    assert portfolio_volatility(w, full) == pytest.approx(
        np.sqrt(0.36 * 0.04 + 0.16 * 0.09 + 2 * 0.24 * 0.03))


# Exercise 13
def test_least_squares(rng):
    x = np.column_stack([np.ones(200), rng.normal(size=(200, 2))])
    beta_true = np.array([0.5, -2.0, 3.0])
    assert_allclose(least_squares(x, x @ beta_true), beta_true)
    y = x @ beta_true + rng.normal(scale=0.1, size=200)
    beta_hat = least_squares(x, y)
    assert_allclose(beta_hat, np.linalg.solve(x.T @ x, x.T @ y))


# Exercise 14
def test_winsorize_std_does_not_mutate():
    x = np.array([1.0, 2.0, 3.0, 4.0, 100.0])
    original = x.copy()
    out = winsorize_std(x, 1.0)
    mu, sd = original.mean(), original.std(ddof=1)
    assert_allclose(out, np.clip(original, mu - sd, mu + sd))
    assert out[-1] < 100
    assert_array_equal(x, original)


def test_drawdown_vectorized(rng):
    assert_allclose(drawdown(np.array([100, 120, 90, 130, 65])), [0, 0, 0.25, 0, 0.5])
    prices = np.exp(np.cumsum(rng.normal(0, 0.001, size=3_000_000)))
    start = time.perf_counter()
    dd = drawdown(prices)
    assert time.perf_counter() - start < 0.5
    assert dd.min() >= 0 and dd.max() < 1


# Exercise 15
def test_mandelbrot_known_points():
    c = np.array([0, 1, 2, 3, -1, -2, 1j, 0.5])
    assert_array_equal(mandelbrot_counts(c, 50), [50, 3, 2, 1, 50, 50, 50, 5])


def test_mandelbrot_grid_shape_and_speed():
    xs = np.linspace(-2, 1, 600)
    ys = np.linspace(-1.5, 1.5, 400)
    grid = xs[None, :] + 1j * ys[:, None]
    start = time.perf_counter()
    counts = mandelbrot_counts(grid, 50)
    assert time.perf_counter() - start < 3.0, "do not iterate over the pixels"
    assert counts.shape == (400, 600)
    assert counts.dtype.kind == "i"
    # The set is symmetric about the real axis
    assert_array_equal(counts, counts[::-1])
