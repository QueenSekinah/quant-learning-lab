"""Tests for math 02 – Calculus & optimization.  Run: pytest basics/math/02_calculus_optimization"""

import math

import numpy as np
import pytest
from numpy.testing import assert_allclose

from ex_optimization import (
    adam,
    derivative,
    golden_section,
    gradient,
    gradient_descent,
    hessian,
    min_variance_weights,
    momentum,
    newton_optimize,
    rosenbrock,
    rosenbrock_grad,
    rosenbrock_hess,
    solve_equality_qp,
    tangency_weights,
    taylor_exp,
    taylor_sin,
)

# Ill-conditioned quadratic f(x) = ½ xᵀ A x, minimum at 0
A = np.array([[10.0, 0.0], [0.0, 1.0]])


def quad_grad(x):
    return A @ x


# Exercise 1
def test_derivative_orders():
    f, x, exact = math.sin, 1.0, math.cos(1.0)
    err_fwd = abs(derivative(f, x, 1e-3, "forward") - exact)
    err_ctr = abs(derivative(f, x, 1e-3, "central") - exact)
    assert err_ctr < 1e-6 < err_fwd  # central is orders of magnitude more accurate
    assert derivative(f, x, 1e-3, "backward") == pytest.approx(exact, abs=1e-3)
    with pytest.raises(ValueError):
        derivative(f, x, method="magic")


# Exercise 2
def test_gradient_and_hessian():
    x0 = np.array([0.5, -0.3])
    assert_allclose(gradient(rosenbrock, x0), rosenbrock_grad(x0), rtol=1e-6)
    assert_allclose(hessian(rosenbrock, x0), rosenbrock_hess(x0), rtol=1e-4)
    h = hessian(lambda v: v[0] ** 2 * v[1] + 3 * v[1] ** 2, np.array([1.0, 2.0]))
    assert_allclose(h, [[4.0, 2.0], [2.0, 6.0]], atol=1e-5)


# Exercise 3
def test_gradient_descent_converges_and_diverges():
    path = gradient_descent(quad_grad, np.array([1.0, 1.0]), lr=0.1, n_steps=200)
    assert path.shape == (201, 2)
    assert_allclose(path[0], [1.0, 1.0])
    assert np.linalg.norm(path[-1]) < 1e-8
    # lr > 2 / λ_max = 0.2  ->  divergence in the steep direction
    bad = gradient_descent(quad_grad, np.array([1.0, 1.0]), lr=0.21, n_steps=200)
    assert abs(bad[-1, 0]) > 1.0


# Exercise 4
def test_momentum_is_faster_on_ill_conditioned():
    x0 = np.array([1.0, 1.0])
    plain = gradient_descent(quad_grad, x0, lr=0.05, n_steps=100)
    heavy = momentum(quad_grad, x0, lr=0.05, beta=0.8, n_steps=100)
    assert heavy.shape == (101, 2)
    assert np.linalg.norm(heavy[-1]) < np.linalg.norm(plain[-1])
    assert np.linalg.norm(heavy[-1]) < 1e-3


# Exercise 5
def test_adam():
    path = adam(quad_grad, np.array([1.0, 1.0]), lr=0.05, n_steps=1000)
    assert path.shape == (1001, 2)
    assert np.linalg.norm(path[-1]) < 1e-2
    # first step: thanks to bias correction exactly lr * sign(g) (up to eps)
    assert_allclose(path[1], [0.95, 0.95], atol=1e-6)


# Exercise 6
def test_newton():
    path = newton_optimize(quad_grad, lambda x: A, np.array([3.0, -2.0]), 1)
    assert_allclose(path[-1], [0.0, 0.0], atol=1e-12)  # quadratic: one step
    rpath = newton_optimize(rosenbrock_grad, rosenbrock_hess, np.array([-1.2, 1.0]), 20)
    assert_allclose(rpath[-1], [1.0, 1.0], atol=1e-8)


# Exercise 7
def test_golden_section():
    # More accurate than ~sqrt(machine epsilon) ≈ 1e-8 is impossible in principle (README, derivation 4)
    assert golden_section(lambda x: (x - 2.5) ** 2 + 1, 0, 10) == pytest.approx(2.5, abs=1e-6)
    assert golden_section(lambda x: -x * math.exp(-x), 0, 5) == pytest.approx(1.0, abs=1e-6)


# Exercise 8
def test_taylor():
    assert taylor_exp(1.0, 20) == pytest.approx(math.e, rel=1e-15)
    assert taylor_exp(0.0, 1) == 1.0
    assert taylor_exp(2.0, 3) == pytest.approx(1 + 2 + 2)
    assert taylor_sin(math.pi / 2, 10) == pytest.approx(1.0, abs=1e-12)
    assert taylor_sin(0.1, 1) == pytest.approx(0.1)


# Exercise 9
def test_portfolio_lagrange():
    cov = np.array([[0.04, 0.006, 0.002], [0.006, 0.09, 0.009], [0.002, 0.009, 0.0625]])
    w = min_variance_weights(cov)
    assert w.sum() == pytest.approx(1.0)
    # first-order condition: Σw is proportional to 1 (equal marginal risks)
    marginal = cov @ w
    assert_allclose(marginal, marginal[0])
    mu = np.array([0.06, 0.10, 0.08])
    t = tangency_weights(mu, cov, rf=0.02)
    assert t.sum() == pytest.approx(1.0)
    sharpe = lambda x: (x @ mu - 0.02) / np.sqrt(x @ cov @ x)  # noqa: E731
    rng = np.random.default_rng(0)
    for _ in range(200):
        other = rng.dirichlet(np.ones(3))
        assert sharpe(t) >= sharpe(other) - 1e-12


# Exercise 10
def test_equality_qp():
    # min x² + y²  s.t.  x + y = 1  ->  (0.5, 0.5), λ = -1
    x, lam = solve_equality_qp(2 * np.eye(2), np.zeros(2), np.array([[1.0, 1.0]]), np.array([1.0]))
    assert_allclose(x, [0.5, 0.5])
    assert_allclose(lam, [-1.0])
    # Same result as min_variance_weights (Q = 2Σ)
    cov = np.array([[0.04, 0.01], [0.01, 0.09]])
    xw, _ = solve_equality_qp(2 * cov, np.zeros(2), np.ones((1, 2)), np.array([1.0]))
    assert_allclose(xw, min_variance_weights(cov))
