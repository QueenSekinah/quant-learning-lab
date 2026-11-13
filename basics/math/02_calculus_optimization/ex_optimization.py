"""Math 02 – Calculus & optimization.

Run: ``pytest basics/math/02_calculus_optimization``

All optimizers return the complete **path** (array of shape
(n_steps + 1, d), row 0 = starting point) – so you can compare them
afterwards in a contour plot (📊 exercise 1 in the README).
``np.linalg.solve`` is allowed in this module.
"""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

Vector = np.ndarray
ScalarFn = Callable[[Vector], float]
GradFn = Callable[[Vector], Vector]


# ---------------------------------------------------------------------------
# Exercise 1 ⭐ – Numerical derivative
# ---------------------------------------------------------------------------
def derivative(f: Callable[[float], float], x: float, h: float = 1e-5,
               method: str = "central") -> float:
    """Difference quotient: "forward" (f(x+h)-f(x))/h, "backward", "central"
    (f(x+h)-f(x-h))/(2h). Unknown method -> ``ValueError``.
    Error order: forward/backward O(h), central O(h²).
    """
    raise NotImplementedError("TODO: derivative")


# ---------------------------------------------------------------------------
# Exercise 2 ⭐⭐ – Numerical gradient and Hessian
# ---------------------------------------------------------------------------
def gradient(f: ScalarFn, x: Vector, h: float = 1e-6) -> Vector:
    """Central differences in every coordinate."""
    raise NotImplementedError("TODO: gradient")


def hessian(f: ScalarFn, x: Vector, h: float = 1e-4) -> Vector:
    """Hessian via central differences; symmetrize the result."""
    raise NotImplementedError("TODO: hessian")


# ---------------------------------------------------------------------------
# Exercise 3 ⭐ – Gradient descent
# ---------------------------------------------------------------------------
def gradient_descent(grad: GradFn, x0: Vector, lr: float, n_steps: int) -> np.ndarray:
    """x_{k+1} = x_k - lr * grad(x_k). Returns: path (n_steps + 1, d)."""
    raise NotImplementedError("TODO: gradient_descent")


# ---------------------------------------------------------------------------
# Exercise 4 ⭐⭐ – Momentum (heavy ball)
# ---------------------------------------------------------------------------
def momentum(grad: GradFn, x0: Vector, lr: float, beta: float, n_steps: int) -> np.ndarray:
    """v_{k+1} = beta * v_k + grad(x_k);  x_{k+1} = x_k - lr * v_{k+1};  v_0 = 0."""
    raise NotImplementedError("TODO: momentum")


# ---------------------------------------------------------------------------
# Exercise 5 ⭐⭐ – Adam
# ---------------------------------------------------------------------------
def adam(grad: GradFn, x0: Vector, lr: float, n_steps: int, beta1: float = 0.9,
         beta2: float = 0.999, eps: float = 1e-8) -> np.ndarray:
    """Adam with bias correction (Kingma & Ba, 2014). Step t starts at 1:

    m = β1 m + (1-β1) g;  v = β2 v + (1-β2) g²
    m̂ = m / (1-β1^t);     v̂ = v / (1-β2^t);   x -= lr * m̂ / (sqrt(v̂) + eps)
    """
    raise NotImplementedError("TODO: adam")


# ---------------------------------------------------------------------------
# Exercise 6 ⭐⭐ – Newton's method
# ---------------------------------------------------------------------------
def newton_optimize(grad: GradFn, hess: Callable[[Vector], np.ndarray], x0: Vector,
                    n_steps: int) -> np.ndarray:
    """x_{k+1} = x_k - H(x_k)^{-1} grad(x_k)  (via np.linalg.solve, never inv!)."""
    raise NotImplementedError("TODO: newton_optimize")


# ---------------------------------------------------------------------------
# Exercise 7 ⭐⭐ – Golden-section search (1D, derivative-free)
# ---------------------------------------------------------------------------
def golden_section(f: Callable[[float], float], a: float, b: float, tol: float = 1e-10) -> float:
    """Minimum of a unimodal function on [a, b]; the interval shrinks by a
    factor of 1/φ ≈ 0.618 per step."""
    raise NotImplementedError("TODO: golden_section")


# ---------------------------------------------------------------------------
# Exercise 8 ⭐ – Taylor series
# ---------------------------------------------------------------------------
def taylor_exp(x: float, n_terms: int) -> float:
    """Σ_{k=0}^{n_terms-1} x^k / k!  (without math.factorial – build the terms recursively)."""
    raise NotImplementedError("TODO: taylor_exp")


def taylor_sin(x: float, n_terms: int) -> float:
    """Σ_{k=0}^{n_terms-1} (-1)^k x^(2k+1) / (2k+1)!"""
    raise NotImplementedError("TODO: taylor_sin")


# ---------------------------------------------------------------------------
# Exercise 9 ⭐⭐ – Lagrange multipliers in portfolio theory
# ---------------------------------------------------------------------------
def min_variance_weights(cov: np.ndarray) -> np.ndarray:
    """min wᵀΣw  s.t.  1ᵀw = 1   =>   w = Σ⁻¹1 / (1ᵀΣ⁻¹1).

    Derive the formula on paper with the Lagrange approach first (README)!
    """
    raise NotImplementedError("TODO: min_variance_weights")


def tangency_weights(mu: np.ndarray, cov: np.ndarray, rf: float = 0.0) -> np.ndarray:
    """Portfolio with the maximum Sharpe ratio (fully invested): w ∝ Σ⁻¹(μ - rf)."""
    raise NotImplementedError("TODO: tangency_weights")


# ---------------------------------------------------------------------------
# Exercise 10 ⭐⭐⭐ – Quadratic program with equality constraints (KKT)
# ---------------------------------------------------------------------------
def solve_equality_qp(q: np.ndarray, c: np.ndarray, a: np.ndarray,
                      b: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """min ½ xᵀQx + cᵀx  s.t.  Ax = b  via the KKT system

        [Q  Aᵀ] [x]   [-c]
        [A  0 ] [λ] = [ b]

    Returns: (x, λ). Q (n,n) positive definite, A (m,n) with full row rank.
    """
    raise NotImplementedError("TODO: solve_equality_qp")


# Given test functions for the plots -------------------------------------------
def rosenbrock(x: Vector) -> float:
    """f(x, y) = (1 - x)² + 100 (y - x²)², minimum at (1, 1). [given]"""
    return float((1 - x[0]) ** 2 + 100 * (x[1] - x[0] ** 2) ** 2)


def rosenbrock_grad(x: Vector) -> Vector:
    """Analytical gradient of the Rosenbrock function. [given]"""
    return np.array([-2 * (1 - x[0]) - 400 * x[0] * (x[1] - x[0] ** 2), 200 * (x[1] - x[0] ** 2)])


def rosenbrock_hess(x: Vector) -> np.ndarray:
    """Analytical Hessian of the Rosenbrock function. [given]"""
    return np.array([[2 - 400 * (x[1] - 3 * x[0] ** 2), -400 * x[0]], [-400 * x[0], 200.0]])
