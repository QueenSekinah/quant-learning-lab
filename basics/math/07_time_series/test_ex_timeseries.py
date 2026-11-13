"""Tests for math 07 – Time series.  Run: pytest basics/math/07_time_series"""

import numpy as np
import pytest
from numpy.testing import assert_allclose
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.stattools import acf as sm_acf

from ex_timeseries import (
    acf,
    ewma_volatility,
    fit_ar1,
    garch11_neg_loglik,
    half_life,
    hedge_ratio,
    ljung_box,
    periodogram,
    rolling_zscore,
    simulate_ar1,
    simulate_garch11,
    variance_ratio,
)


@pytest.fixture
def rng():
    return np.random.default_rng(17)


# Exercise 1
def test_acf_matches_statsmodels(rng):
    x = rng.normal(size=500).cumsum()
    assert_allclose(acf(x, 10), sm_acf(x, nlags=10, fft=False), atol=1e-12)


# Exercise 2
def test_ar1_simulate_fit_halflife(rng):
    x = simulate_ar1(0.8, 1.0, 20_000, rng, c=0.5)
    assert x.shape == (20_000,) and x[0] == 0.0
    c, phi, sigma = fit_ar1(x)
    assert phi == pytest.approx(0.8, abs=0.015)
    assert c / (1 - phi) == pytest.approx(2.5, abs=0.15)  # long-run mean c / (1 - φ)
    assert sigma == pytest.approx(1.0, rel=0.03)
    assert acf(x, 3)[1:] == pytest.approx([0.8, 0.64, 0.512], abs=0.03)
    assert half_life(0.5) == pytest.approx(1.0)
    assert half_life(0.9) == pytest.approx(6.578813, abs=1e-5)
    with pytest.raises(ValueError):
        half_life(1.0)


# Exercise 3
def test_ljung_box(rng):
    white = rng.normal(size=1000)
    q, p = ljung_box(white, 10)
    ref = acorr_ljungbox(white, lags=[10])
    assert q == pytest.approx(float(ref["lb_stat"].iloc[0]))
    assert p == pytest.approx(float(ref["lb_pvalue"].iloc[0]))
    _, p_ar = ljung_box(simulate_ar1(0.3, 1.0, 1000, rng), 10)
    assert p_ar < 1e-6


# Exercise 4
def test_garch_simulation(rng):
    r, s2 = simulate_garch11(1e-6, 0.08, 0.9, 50_000, rng)
    assert r.shape == s2.shape == (50_000,)
    assert r.var() == pytest.approx(1e-6 / 0.02, rel=0.15)
    # volatility clustering: returns are uncorrelated, squared returns are not
    assert abs(acf(r, 1)[1]) < 0.03
    assert acf(r**2, 1)[1] > 0.1
    with pytest.raises(ValueError):
        simulate_garch11(1e-6, 0.5, 0.6, 10, rng)


def test_garch_likelihood(rng):
    r, _ = simulate_garch11(1e-6, 0.08, 0.9, 5000, rng)
    true_ll = garch11_neg_loglik(np.array([1e-6, 0.08, 0.9]), r)
    assert np.isfinite(true_ll)
    assert true_ll < garch11_neg_loglik(np.array([5e-5, 0.0, 0.0]), r)  # constant volatility is worse
    assert garch11_neg_loglik(np.array([1e-6, 0.5, 0.6]), r) == np.inf
    assert garch11_neg_loglik(np.array([-1.0, 0.1, 0.1]), r) == np.inf


# Exercise 5
def test_ewma_no_lookahead():
    r = np.array([0.01, -0.02, 0.03, 0.0])
    vol = ewma_volatility(r, lam=0.9)
    s2_1 = 0.9 * 0.01**2 + 0.1 * 0.01**2
    s2_2 = 0.9 * s2_1 + 0.1 * 0.02**2
    assert_allclose(vol[:3], np.sqrt([0.01**2, s2_1, s2_2]))
    r2 = r.copy()
    r2[3] = 10.0  # a shock TODAY must not change today's forecast
    assert ewma_volatility(r2, 0.9)[3] == vol[3]


# Exercise 6
def test_hedge_ratio_and_zscore(rng):
    x = 100 + rng.normal(size=2000).cumsum()
    spread_true = simulate_ar1(0.9, 0.5, 2000, rng)
    y = 5.0 + 1.5 * x + spread_true
    alpha, beta, spread = hedge_ratio(y, x)
    assert beta == pytest.approx(1.5, abs=0.02)
    assert spread.mean() == pytest.approx(0.0, abs=1e-8)
    z = rolling_zscore(spread, 50)
    assert np.isnan(z[:49]).all() and not np.isnan(z[49:]).any()
    w = spread[100:150]
    assert z[149] == pytest.approx((spread[149] - w.mean()) / w.std(ddof=1))


# Exercise 7
def test_variance_ratio(rng):
    iid = rng.normal(size=20_000)
    assert variance_ratio(iid, 10) == pytest.approx(1.0, abs=0.08)
    mean_reverting = np.diff(simulate_ar1(0.5, 1.0, 20_001, rng))  # returns of a stationary price
    assert variance_ratio(mean_reverting, 10) < 0.3
    trending = simulate_ar1(0.3, 1.0, 20_000, rng)  # positively autocorrelated returns
    assert variance_ratio(trending, 10) > 1.4


# Exercise 8
def test_periodogram_finds_cycle(rng):
    t = np.arange(1000)
    x = np.sin(2 * np.pi * t / 20) + 0.5 * rng.normal(size=1000)
    freqs, power = periodogram(x)
    assert freqs[0] > 0 and freqs[-1] == pytest.approx(0.5)
    assert freqs[np.argmax(power)] == pytest.approx(1 / 20)
