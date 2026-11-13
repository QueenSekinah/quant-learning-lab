"""Math 06 – Numerical methods & floating point.

Run: ``pytest basics/math/06_numerical_methods``

No ready-made solvers from scipy (optimize, integrate) – you build them yourself.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence

import numpy as np

Fn = Callable[[float], float]


# ---------------------------------------------------------------------------
# Exercise 1 ⭐ – Bisection
# ---------------------------------------------------------------------------
def bisection(f: Fn, a: float, b: float, tol: float = 1e-12,
              max_iter: int = 200) -> tuple[float, int]:
    """Root of f in [a, b] -> (x, number of iterations).

    No sign change between f(a) and f(b) -> ``ValueError``.
    Stop when the interval width is <= tol.
    """
    raise NotImplementedError("TODO: bisection")


# ---------------------------------------------------------------------------
# Exercise 2 ⭐⭐ – Newton-Raphson
# ---------------------------------------------------------------------------
def newton_raphson(f: Fn, df: Fn, x0: float, tol: float = 1e-12,
                   max_iter: int = 50) -> tuple[float, int]:
    """x_{k+1} = x_k - f(x_k) / f'(x_k)  ->  (x, iterations).

    Stop when |x_{k+1} - x_k| <= tol. f'(x) == 0 or no convergence
    -> ``RuntimeError``. Convergence is quadratic near a simple root.
    """
    raise NotImplementedError("TODO: newton_raphson")


# ---------------------------------------------------------------------------
# Exercise 3 ⭐⭐ – Secant method (derivative-free)
# ---------------------------------------------------------------------------
def secant(f: Fn, x0: float, x1: float, tol: float = 1e-12,
           max_iter: int = 100) -> tuple[float, int]:
    """Like Newton, but f' ≈ (f(x1) - f(x0)) / (x1 - x0). Order of convergence ≈ 1.618."""
    raise NotImplementedError("TODO: secant")


# ---------------------------------------------------------------------------
# Exercise 4 ⭐⭐ – Numerical integration
# ---------------------------------------------------------------------------
def trapezoid(f: Callable[[np.ndarray], np.ndarray], a: float, b: float, n: int) -> float:
    """Composite trapezoidal rule with n subintervals. Error O(h²)."""
    raise NotImplementedError("TODO: trapezoid")


def simpson(f: Callable[[np.ndarray], np.ndarray], a: float, b: float, n: int) -> float:
    """Composite Simpson rule, n even (otherwise ``ValueError``). Error O(h⁴)."""
    raise NotImplementedError("TODO: simpson")


# ---------------------------------------------------------------------------
# Exercise 5 ⭐⭐ – Floating point: machine epsilon, Kahan, log-sum-exp
# ---------------------------------------------------------------------------
def machine_epsilon() -> float:
    """Smallest power of two eps with 1.0 + eps != 1.0 – via a loop (halving)."""
    raise NotImplementedError("TODO: machine_epsilon")


def kahan_sum(values: Sequence[float]) -> float:
    """Compensated summation (Kahan): keeps track of the rounding error of every step."""
    raise NotImplementedError("TODO: kahan_sum")


def log_sum_exp(x: np.ndarray) -> float:
    """log(Σ e^{x_i}) without overflow: m = max(x), result m + log(Σ e^{x_i - m})."""
    raise NotImplementedError("TODO: log_sum_exp")


def naive_variance(x: Sequence[float]) -> float:
    """E[x²] - E[x]² (sample, ddof=0) – deliberately unstable! [given]"""
    n = len(x)
    s = sum(x)
    s2 = sum(v * v for v in x)
    return s2 / n - (s / n) ** 2


def welford_variance(x: Sequence[float]) -> float:
    """Stable variance (ddof=0) in a single pass (Welford)."""
    raise NotImplementedError("TODO: welford_variance")


# ---------------------------------------------------------------------------
# Exercise 6 ⭐⭐ – Ordinary differential equations
# ---------------------------------------------------------------------------
OdeFn = Callable[[float, np.ndarray], np.ndarray]


def euler(f: OdeFn, y0: np.ndarray, t: np.ndarray) -> np.ndarray:
    """Explicit Euler for y' = f(t, y) on the grid t -> array (len(t), dim)."""
    raise NotImplementedError("TODO: euler")


def rk4(f: OdeFn, y0: np.ndarray, t: np.ndarray) -> np.ndarray:
    """Classic 4th-order Runge-Kutta -> array (len(t), dim)."""
    raise NotImplementedError("TODO: rk4")


# ---------------------------------------------------------------------------
# Exercise 7 ⭐⭐ – Lagrange interpolation
# ---------------------------------------------------------------------------
def lagrange_interpolate(xs: np.ndarray, ys: np.ndarray, x: np.ndarray) -> np.ndarray:
    """Interpolating polynomial through (xs, ys), evaluated at x (vectorized over x).

    p(x) = Σ_j y_j Π_{m≠j} (x - x_m) / (x_j - x_m)
    """
    raise NotImplementedError("TODO: lagrange_interpolate")


# ---------------------------------------------------------------------------
# Exercise 8 ⭐⭐ – Monte Carlo integration with antithetic variates
# ---------------------------------------------------------------------------
def monte_carlo_integral(f: Callable[[np.ndarray], np.ndarray], a: float, b: float, n: int,
                         rng: np.random.Generator,
                         antithetic: bool = False) -> tuple[float, float]:
    """∫_a^b f ≈ (b - a) * mean(f(U)) -> (estimate, standard error).

    antithetic=True: draw n/2 values u and use the pairs (u, a + b - u);
    the standard error is then computed from the n/2 pair MEANS.
    """
    raise NotImplementedError("TODO: monte_carlo_integral")


# ---------------------------------------------------------------------------
# Exercise 9 ⭐⭐ – Richardson extrapolation
# ---------------------------------------------------------------------------
def richardson_derivative(f: Fn, x: float, h: float = 1e-2) -> float:
    """Improve the central difference quotient D(h) (error O(h²)) to
    (4 D(h/2) - D(h)) / 3 (error O(h⁴))."""
    raise NotImplementedError("TODO: richardson_derivative")


def central_difference(f: Fn, x: float, h: float) -> float:
    """(f(x+h) - f(x-h)) / (2h). [given]"""
    return (f(x + h) - f(x - h)) / (2 * h)
