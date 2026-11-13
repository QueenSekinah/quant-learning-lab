"""Tests for math 06 – Numerical methods.  Run: pytest basics/math/06_numerical_methods"""

import math

import numpy as np
import pytest
from numpy.testing import assert_allclose

from ex_numerics import (
    bisection,
    central_difference,
    euler,
    kahan_sum,
    lagrange_interpolate,
    log_sum_exp,
    machine_epsilon,
    monte_carlo_integral,
    naive_variance,
    newton_raphson,
    richardson_derivative,
    rk4,
    secant,
    simpson,
    trapezoid,
    welford_variance,
)

F = lambda x: x**3 - 2 * x - 5  # noqa: E731  (Newton's own example, root ≈ 2.0945515)
DF = lambda x: 3 * x**2 - 2  # noqa: E731
ROOT = 2.0945514815423265


# Exercises 1–3
def test_root_finders():
    x_b, it_b = bisection(F, 2.0, 3.0)
    x_n, it_n = newton_raphson(F, DF, 2.0)
    x_s, it_s = secant(F, 2.0, 3.0)
    for x in (x_b, x_n, x_s):
        assert x == pytest.approx(ROOT, abs=1e-10)
    assert it_n < it_s < it_b  # quadratic < superlinear < linear
    assert it_b >= 35


def test_root_finder_errors():
    with pytest.raises(ValueError):
        bisection(F, 3.0, 4.0)
    with pytest.raises(RuntimeError):
        newton_raphson(lambda x: x**2 + 1, lambda x: 2 * x, 0.0)  # f'(0) = 0
    with pytest.raises(RuntimeError):
        newton_raphson(lambda x: x**2 + 1, lambda x: 2 * x, 0.5, max_iter=30)  # no root


# Exercise 4
def test_integration_orders():
    exact = 2.0  # ∫_0^π sin = 2
    e_t1 = abs(trapezoid(np.sin, 0, math.pi, 16) - exact)
    e_t2 = abs(trapezoid(np.sin, 0, math.pi, 32) - exact)
    e_s1 = abs(simpson(np.sin, 0, math.pi, 16) - exact)
    e_s2 = abs(simpson(np.sin, 0, math.pi, 32) - exact)
    assert e_t1 / e_t2 == pytest.approx(4, rel=0.01)  # O(h²)
    assert e_s1 / e_s2 == pytest.approx(16, rel=0.01)  # O(h⁴)
    assert simpson(lambda x: x**3, 0, 2, 2) == pytest.approx(4.0)  # exact for cubics
    with pytest.raises(ValueError):
        simpson(np.sin, 0, 1, 3)


# Exercise 5
def test_floating_point():
    assert machine_epsilon() == np.finfo(float).eps
    values = [1.0] + [1e-16] * 1_000_000
    naive = 0.0
    for v in values:  # careful: Python's sum() itself is compensated since 3.12!
        naive += v
    assert naive == 1.0  # naive: all small summands are swallowed
    assert kahan_sum(values) == pytest.approx(1.0 + 1e-10, rel=1e-12)
    big = np.array([1000.0, 1000.0])
    assert log_sum_exp(big) == pytest.approx(1000 + math.log(2))
    assert log_sum_exp(np.array([-1e5, 0.0])) == pytest.approx(0.0)


def test_variance_stability():
    rng = np.random.default_rng(0)
    x = (1e9 + rng.normal(size=10_000)).tolist()
    true_var = float(np.var(np.array(x) - 1e9))
    assert abs(naive_variance(x) - true_var) > 0.1  # cancellation!
    assert welford_variance(x) == pytest.approx(true_var, rel=1e-6)


# Exercise 6
def test_ode_solvers():
    t = np.linspace(0, 1, 11)
    exact = math.e
    y_e = euler(lambda t_, y: y, np.array([1.0]), t)
    y_r = rk4(lambda t_, y: y, np.array([1.0]), t)
    assert y_e.shape == (11, 1)
    assert abs(y_e[-1, 0] - exact) > 0.1  # Euler: crude
    assert abs(y_r[-1, 0] - exact) < 3e-6  # RK4: very accurate


def test_rk4_harmonic_oscillator_energy():
    # y'' = -y as a system; the energy y² + y'² must be conserved
    f = lambda t_, s: np.array([s[1], -s[0]])  # noqa: E731
    t = np.linspace(0, 20 * math.pi, 2001)
    s_e = euler(f, np.array([1.0, 0.0]), t)
    s_r = rk4(f, np.array([1.0, 0.0]), t)
    energy = lambda s: s[:, 0] ** 2 + s[:, 1] ** 2  # noqa: E731
    assert energy(s_e)[-1] > 2.0  # Euler pumps energy in
    assert energy(s_r)[-1] == pytest.approx(1.0, abs=1e-3)


# Exercise 7
def test_lagrange():
    xs = np.array([0.0, 1.0, 2.0, 3.0])
    ys = xs**3 - xs
    grid = np.linspace(-1, 4, 11)
    assert_allclose(lagrange_interpolate(xs, ys, grid), grid**3 - grid, atol=1e-10)
    assert_allclose(lagrange_interpolate(xs, ys, xs), ys)


# Exercise 8
def test_monte_carlo_antithetic():
    rng = np.random.default_rng(5)
    est, se = monte_carlo_integral(np.exp, 0, 1, 200_000, rng)
    est_a, se_a = monte_carlo_integral(np.exp, 0, 1, 200_000, rng, antithetic=True)
    exact = math.e - 1
    assert est == pytest.approx(exact, abs=4 * se)
    assert est_a == pytest.approx(exact, abs=4 * se_a)
    assert se_a < se / 4  # monotone f: antithetic sampling reduces the variance drastically


# Exercise 9
def test_richardson():
    x = 1.0
    exact = math.cos(x)
    plain = abs(central_difference(math.sin, x, 1e-2) - exact)
    rich = abs(richardson_derivative(math.sin, x, 1e-2) - exact)
    assert rich < plain / 1000
