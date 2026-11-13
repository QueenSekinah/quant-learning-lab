"""Tests for math 04 – Statistics.  Run: pytest basics/math/04_statistics"""

import numpy as np
import pytest
from numpy.testing import assert_allclose
from scipy import stats

from ex_statistics import (
    benjamini_hochberg,
    bonferroni,
    bootstrap_ci,
    correlation_ci,
    gaussian_kde,
    ks_statistic,
    mle_exponential,
    mle_normal,
    ols,
    permutation_test,
    qq_points,
    sharpe_ratio_se,
    t_test,
)


@pytest.fixture
def rng():
    return np.random.default_rng(99)


# Exercise 1
def test_bootstrap_ci(rng):
    x = rng.normal(0, 1, 400)
    lo, hi = bootstrap_ci(x, np.mean, 3000, 0.05, rng)
    assert lo < x.mean() < hi
    assert hi - lo == pytest.approx(2 * 1.96 / np.sqrt(400), rel=0.15)


# Exercise 2
def test_t_test(rng):
    x = rng.normal(0.1, 1, 200)
    t_stat, p = t_test(x, 0.0)
    ref = stats.ttest_1samp(x, 0.0)
    assert t_stat == pytest.approx(ref.statistic)
    assert p == pytest.approx(ref.pvalue)


# Exercise 3
def test_ols_matches_linregress(rng):
    x = rng.normal(size=300)
    y = 0.5 + 1.5 * x + rng.normal(scale=0.8, size=300)
    res = ols(x, y)
    ref = stats.linregress(x, y)
    assert_allclose(res["beta"], [ref.intercept, ref.slope])
    assert_allclose(res["se"], [ref.intercept_stderr, ref.stderr])
    assert res["r2"] == pytest.approx(ref.rvalue**2)
    assert res["t"][1] == pytest.approx(ref.slope / ref.stderr)


def test_ols_multivariate(rng):
    x = rng.normal(size=(500, 3))
    y = 1.0 + x @ np.array([2.0, 0.0, -1.0]) + rng.normal(size=500)
    res = ols(x, y)
    assert res["beta"].shape == (4,)
    assert abs(res["t"][2]) < 3.5  # true coefficient is 0
    assert abs(res["t"][1]) > 20


# Exercise 4
def test_mle(rng):
    x = rng.normal(3, 2, 10_000)
    mu, sigma = mle_normal(x)
    assert mu == pytest.approx(x.mean())
    assert sigma == pytest.approx(x.std(ddof=0))
    e = rng.exponential(scale=1 / 4.0, size=20_000)
    assert mle_exponential(e) == pytest.approx(4.0, rel=0.03)


# Exercise 5
def test_permutation_test(rng):
    a = rng.normal(0, 1, 60)
    b = rng.normal(1, 1, 60)
    assert permutation_test(a, b, 2000, rng) < 0.01
    c = rng.normal(0, 1, 60)
    d = rng.normal(0, 1, 60)
    assert permutation_test(c, d, 500, rng) > 0.01


# Exercise 6
def test_multiple_testing():
    p = np.array([0.01, 0.04, 0.03, 0.005, 0.20])
    # Bonferroni: threshold 0.05 / 5 = 0.01 (the edge case p = 0.01 is rejected: p <= threshold)
    assert bonferroni(p, 0.05).tolist() == [True, False, False, True, False]
    # BH with q = 0.05: sorted 0.005, 0.01, 0.03, 0.04, 0.2 vs. 0.01, 0.02, 0.03, 0.04, 0.05
    assert benjamini_hochberg(p, 0.05).tolist() == [True, True, True, True, False]
    assert not benjamini_hochberg(np.array([0.5, 0.9]), 0.05).any()


def test_bh_controls_false_discoveries(rng):
    # 1000 useless "strategies": under H0, p-values are uniformly distributed
    p_null = rng.random(1000)
    assert (p_null < 0.05).sum() > 30  # naive: many "discoveries" – all false!
    assert benjamini_hochberg(p_null, 0.05).sum() <= 3


# Exercise 7
def test_qq_points(rng):
    x = rng.normal(5, 3, 2000)
    theo, sample = qq_points(x)
    assert theo.shape == sample.shape == (2000,)
    assert np.all(np.diff(theo) > 0) and np.all(np.diff(sample) >= 0)
    assert np.corrcoef(theo, sample)[0, 1] > 0.999
    _, fat = qq_points(rng.standard_t(2, 2000))
    assert fat[-1] > theo[-1] * 1.5  # fat tails: extreme quantiles lie far out


# Exercise 8
def test_gaussian_kde(rng):
    x = rng.normal(size=500)
    grid = np.linspace(-6, 6, 2001)
    dens = gaussian_kde(x, grid, 0.3)
    assert np.trapezoid(dens, grid) == pytest.approx(1.0, abs=1e-3)
    ref = stats.gaussian_kde(x, bw_method=0.3 / x.std(ddof=1))(grid)
    assert_allclose(dens, ref, atol=1e-10)


# Exercise 9
def test_ks_statistic(rng):
    x = rng.normal(size=500)
    assert ks_statistic(x, stats.norm.cdf) == pytest.approx(stats.kstest(x, "norm").statistic)
    assert ks_statistic(rng.standard_t(2, 3000) * 0.7, stats.norm.cdf) > 0.03


# Exercise 10
def test_uncertainty_of_estimates():
    assert sharpe_ratio_se(0.0, 100) == pytest.approx(0.1)
    assert sharpe_ratio_se(0.1, 252) == pytest.approx(np.sqrt(1.005 / 252))
    lo, hi = correlation_ci(0.5, 103)
    assert lo == pytest.approx(np.tanh(np.arctanh(0.5) - 1.959964 * 0.1), abs=1e-6)
    assert lo < 0.5 < hi
    lo_big, hi_big = correlation_ci(0.5, 10_003)
    assert hi_big - lo_big < hi - lo
