"""Tests for module 06 – scipy / statsmodels / scikit-learn.

Run: pytest basics/python/06_scientific
"""

import numpy as np
import pytest
from numpy.testing import assert_allclose

from ex_scientific import (
    adf_pvalue,
    bs_call_price,
    call_price_by_integration,
    cv_scores_ridge,
    fit_ar1,
    fit_distributions,
    implied_vol,
    jarque_bera_test,
    kde_mode,
    min_variance_weights_constrained,
    minimize_rosenbrock,
    ols_with_stats,
    pca_explained_variance,
    spline_yield_curve,
    walk_forward_splits,
)


@pytest.fixture
def rng():
    return np.random.default_rng(2024)


def simulate_ar1(phi, n, rng, c=0.0):
    x = np.zeros(n)
    eps = rng.normal(size=n)
    for t in range(1, n):
        x[t] = c + phi * x[t - 1] + eps[t]
    return x


# Exercise 1
def test_fit_distributions_fat_tails(rng):
    x = rng.standard_t(3, size=4000) * 0.01
    fits = fit_distributions(x)
    assert set(fits) == {"normal", "t"}
    assert fits["t"]["loglik"] > fits["normal"]["loglik"]
    assert 2 < fits["t"]["df"] < 5
    assert fits["normal"]["scale"] == pytest.approx(x.std(), rel=1e-6)


def test_fit_distributions_normal_data(rng):
    x = rng.normal(5, 2, size=4000)
    fits = fit_distributions(x)
    assert fits["normal"]["loc"] == pytest.approx(5, abs=0.1)
    assert fits["normal"]["scale"] == pytest.approx(2, abs=0.1)


# Exercise 2
def test_jarque_bera(rng):
    _, p_normal = jarque_bera_test(rng.normal(size=3000))
    _, p_fat = jarque_bera_test(rng.standard_t(3, size=3000))
    assert p_normal > 0.01
    assert p_fat < 1e-6


# Exercise 3
@pytest.mark.parametrize("dim", [2, 5])
def test_minimize_rosenbrock(dim):
    x = minimize_rosenbrock(np.full(dim, -1.2))
    assert_allclose(x, np.ones(dim), atol=1e-4)


# Exercise 4
def test_min_variance_unconstrained_matches_closed_form():
    cov = np.array([[0.04, 0.006, 0.002], [0.006, 0.09, 0.009], [0.002, 0.009, 0.0625]])
    w = min_variance_weights_constrained(cov)
    inv1 = np.linalg.solve(cov, np.ones(3))
    assert_allclose(w, inv1 / inv1.sum(), atol=1e-5)


def test_min_variance_respects_bounds():
    cov = np.diag([0.01, 0.04, 0.09, 0.16])
    w = min_variance_weights_constrained(cov, max_weight=0.4)
    assert w.sum() == pytest.approx(1.0, abs=1e-8)
    assert (w >= -1e-9).all() and (w <= 0.4 + 1e-9).all()
    assert w[0] == pytest.approx(0.4, abs=1e-5)


# Exercise 5
@pytest.mark.parametrize("sigma", [0.05, 0.2, 0.8])
def test_implied_vol_roundtrip(sigma):
    s, k, t, r = 100.0, 105.0, 0.5, 0.03
    price = bs_call_price(s, k, t, r, sigma)
    assert implied_vol(price, s, k, t, r) == pytest.approx(sigma, abs=1e-8)


def test_implied_vol_arbitrage_bounds():
    with pytest.raises(ValueError):
        implied_vol(101.0, 100.0, 90.0, 1.0, 0.0)  # price > spot
    with pytest.raises(ValueError):
        implied_vol(5.0, 100.0, 90.0, 1.0, 0.0)  # below intrinsic value


# Exercise 6
def test_ols_with_stats(rng):
    x = rng.normal(size=(500, 2))
    y = 1.0 + 2.0 * x[:, 0] + 0.0 * x[:, 1] + rng.normal(scale=0.5, size=500)
    res = ols_with_stats(y, x)
    assert res["params"].shape == (3,)
    assert_allclose(res["params"], [1.0, 2.0, 0.0], atol=0.1)
    assert res["tvalues"][1] > 30
    assert res["pvalues"][1] < 1e-10
    assert res["pvalues"][2] > 0.001
    assert 0.8 < res["rsquared"] < 1.0


# Exercise 7
def test_adf(rng):
    random_walk = np.cumsum(rng.normal(size=1000))
    stationary = simulate_ar1(0.5, 1000, rng)
    assert adf_pvalue(random_walk) > 0.05
    assert adf_pvalue(stationary) < 0.01


# Exercise 8
def test_fit_ar1(rng):
    x = simulate_ar1(0.7, 5000, rng, c=1.0)
    c, phi = fit_ar1(x)
    assert phi == pytest.approx(0.7, abs=0.03)
    assert c == pytest.approx(1.0, abs=0.1)


# Exercise 9
def test_pca_explained_variance(rng):
    factor = rng.normal(size=(1000, 1))
    returns = factor @ np.ones((1, 10)) + 0.3 * rng.normal(size=(1000, 10))
    ratio = pca_explained_variance(returns, 3)
    assert ratio.shape == (3,)
    eig = np.sort(np.linalg.eigvalsh(np.cov(returns, rowvar=False)))[::-1]
    assert_allclose(ratio, eig[:3] / eig.sum(), rtol=1e-6)
    assert ratio[0] > 0.8  # one dominant "market" factor


# Exercise 10
def test_walk_forward_splits_no_leakage():
    splits = walk_forward_splits(100, 4)
    assert len(splits) == 4
    seen_test = set()
    for train, test in splits:
        assert train.max() < test.min(), "training must come before the test set"
        assert np.all(np.diff(test) == 1), "the test block must be contiguous"
        assert seen_test.isdisjoint(test.tolist())
        seen_test.update(test.tolist())
    assert splits[0][0].size < splits[-1][0].size  # Expanding Window


def test_cv_scores_ridge(rng):
    x = rng.normal(size=(400, 3))
    y = x @ np.array([1.0, -2.0, 0.5]) + rng.normal(scale=0.1, size=400)
    scores = cv_scores_ridge(x, y, n_splits=5, alpha=0.1)
    assert len(scores) == 5
    assert min(scores) > 0.95


# Exercise 11
@pytest.mark.parametrize(("k", "sigma"), [(100.0, 0.2), (80.0, 0.3), (130.0, 0.15)])
def test_call_price_by_integration(k, sigma):
    expected = bs_call_price(100.0, k, 1.0, 0.05, sigma)
    assert call_price_by_integration(100.0, k, 1.0, 0.05, sigma) == pytest.approx(expected,
                                                                                  rel=1e-6)


# Exercise 12
def test_spline_yield_curve():
    tenors = np.array([0.25, 1, 2, 5, 10, 30])
    rates = np.array([0.050, 0.047, 0.043, 0.040, 0.041, 0.043])
    curve = spline_yield_curve(tenors, rates)
    assert_allclose(curve(tenors), rates, atol=1e-12)
    mid = curve(np.array([3.0]))[0]
    assert 0.040 < mid < 0.043
    second_derivative = curve(np.array([0.25, 30.0]), 2)
    assert_allclose(second_derivative, 0, atol=1e-12)  # natural spline


# Exercise 13
def test_kde_mode(rng):
    x = np.concatenate([rng.normal(2.0, 0.5, 3000), rng.normal(-3.0, 1.0, 1000)])
    assert kde_mode(x) == pytest.approx(2.0, abs=0.15)
