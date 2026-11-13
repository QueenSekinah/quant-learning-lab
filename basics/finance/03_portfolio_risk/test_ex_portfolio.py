"""Tests for finance 03 – Portfolio & risk.  Run: pytest basics/finance/03_portfolio_risk"""

import numpy as np
import pytest
from numpy.testing import assert_allclose

from ex_portfolio import (
    annualize_return,
    annualize_vol,
    beta_alpha,
    calmar_ratio,
    efficient_frontier,
    frontier_weights,
    historical_cvar,
    historical_var,
    kelly_weights,
    max_drawdown,
    parametric_var,
    portfolio_stats,
    risk_contributions,
    risk_parity_weights,
    sharpe_ratio,
    shrink_covariance,
    sortino_ratio,
)

MU = np.array([0.05, 0.08, 0.12, 0.07])
VOL = np.array([0.10, 0.15, 0.25, 0.12])
CORR = np.array([[1.0, 0.3, 0.2, 0.1], [0.3, 1.0, 0.5, 0.2], [0.2, 0.5, 1.0, 0.3],
                 [0.1, 0.2, 0.3, 1.0]])
COV = np.outer(VOL, VOL) * CORR


@pytest.fixture
def rng():
    return np.random.default_rng(8)


# Exercise 1
def test_annualization():
    r = np.full(252, 0.001)
    assert annualize_return(r) == pytest.approx(1.001**252 - 1)
    assert annualize_return(np.full(126, 0.001)) == pytest.approx(1.001**252 - 1)
    assert annualize_vol(np.array([0.01, -0.01] * 126)) == pytest.approx(
        np.std([0.01, -0.01] * 126, ddof=1) * np.sqrt(252))


# Exercise 2
def test_ratios(rng):
    r = rng.normal(0.0005, 0.01, 2520)
    sr = sharpe_ratio(r)
    assert sr == pytest.approx(r.mean() / r.std(ddof=1) * np.sqrt(252))
    assert sharpe_ratio(r, rf=0.02) < sr
    downside = np.sqrt(np.mean(np.minimum(r, 0) ** 2))
    assert sortino_ratio(r) == pytest.approx(r.mean() / downside * np.sqrt(252))
    assert max_drawdown(np.array([1.0, 1.2, 0.9, 1.3, 0.65])) == pytest.approx(0.5)
    r2 = np.array([0.1, -0.5, 0.2])
    eq = np.array([1.0, 1.1, 0.55, 0.66])
    assert calmar_ratio(r2, periods=3) == pytest.approx(annualize_return(r2, 3) / 0.5)
    assert max_drawdown(eq) == pytest.approx(0.5)


# Exercise 3
def test_beta_alpha(rng):
    market = rng.normal(0.0004, 0.01, 5000)
    asset = 0.0001 + 1.3 * market + rng.normal(0, 0.005, 5000)
    beta, alpha = beta_alpha(asset, market)
    ref_beta, ref_alpha = np.polyfit(market, asset, 1)  # independent OLS reference
    assert beta == pytest.approx(ref_beta)
    assert alpha == pytest.approx(ref_alpha * 252)  # annualized
    assert beta == pytest.approx(1.3, abs=0.03)


# Exercise 4
def test_frontier_weights_and_curve(rng):
    for target in (0.06, 0.09, 0.15):
        w = frontier_weights(MU, COV, target)
        assert w.sum() == pytest.approx(1.0)
        assert w @ MU == pytest.approx(target)
        # no other fully invested portfolio with the same return has lower vol
        _, vol = portfolio_stats(w, MU, COV)
        for _ in range(200):
            d = rng.normal(size=4)
            d -= d.mean()  # sum 0
            d -= (d @ (MU - MU.mean())) / ((MU - MU.mean()) @ (MU - MU.mean())) * (MU - MU.mean())
            other = w + 0.1 * d
            assert portfolio_stats(other, MU, COV)[1] >= vol - 1e-12
    vols = efficient_frontier(MU, COV, np.linspace(0.04, 0.16, 25))
    assert vols.shape == (25,)
    assert np.argmin(vols) not in (0, 24)  # the minimum-variance point lies inside (the "nose")


# Exercise 5
def test_var_cvar(rng):
    r = rng.normal(0.0, 0.01, 200_000)
    assert historical_var(r, 0.05) == pytest.approx(0.01645, rel=0.02)
    assert historical_cvar(r, 0.05) == pytest.approx(0.0206, rel=0.02)  # φ(1.645)/0.05 * σ
    assert historical_cvar(r) > historical_var(r)
    assert parametric_var(0.0, 0.01, 0.05) == pytest.approx(0.016449, rel=1e-4)
    assert parametric_var(0.001, 0.01, 0.01) == pytest.approx(0.023263 - 0.001, rel=1e-4)
    fat = rng.standard_t(3, 200_000) * 0.01 / np.sqrt(3)  # same vol, fat tails
    assert historical_cvar(fat, 0.01) > historical_cvar(r, 0.01)


# Exercise 6
def test_risk_contributions_and_parity():
    w = np.full(4, 0.25)
    rc = risk_contributions(w, COV)
    assert rc.sum() == pytest.approx(portfolio_stats(w, MU, COV)[1])
    rp = risk_parity_weights(COV)
    assert rp.sum() == pytest.approx(1.0) and (rp > 0).all()
    rc_rp = risk_contributions(rp, COV)
    assert_allclose(rc_rp, rc_rp.mean(), rtol=1e-6)
    assert rp[2] < rp[0]  # the most volatile asset gets the smallest weight


# Exercise 7
def test_shrinkage(rng):
    x = rng.normal(size=(30, 50))  # T < N  -> singular sample covariance
    s = np.cov(x, rowvar=False)
    assert np.linalg.eigvalsh(s).min() < 1e-10
    shrunk = shrink_covariance(s, 0.3)
    assert np.linalg.eigvalsh(shrunk).min() > 0
    assert np.trace(shrunk) == pytest.approx(np.trace(s))
    assert_allclose(shrink_covariance(s, 0.0), s)
    with pytest.raises(ValueError):
        shrink_covariance(s, 1.5)


# Exercise 8
def test_kelly_weights():
    w = kelly_weights(MU, COV, rf=0.02)
    grad = (MU - 0.02) - COV @ w  # the derivative of the growth rate must be 0
    assert_allclose(grad, 0.0, atol=1e-12)
    g = lambda v: v @ (MU - 0.02) - 0.5 * v @ COV @ v  # noqa: E731
    assert g(w) > g(0.5 * w) and g(w) > g(2 * w)
