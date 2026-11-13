"""Math 01 – Linear algebra: build the algorithms yourself, then visualize them.

Run: ``pytest basics/math/01_linear_algebra``

Rule: use NumPy arrays and ``@``, but NOT the ready-made decompositions
from ``np.linalg`` (qr, cholesky, eig, solve, inv, lstsq) – unless an exercise
explicitly allows it. ``np.linalg.norm`` is always allowed.
The tests compare your results with ``np.linalg``.
"""

from __future__ import annotations

import numpy as np


# ---------------------------------------------------------------------------
# Exercise 1 ⭐⭐ – (Modified) Gram-Schmidt
# ---------------------------------------------------------------------------
def gram_schmidt(a: np.ndarray) -> np.ndarray:
    """Orthonormalize the columns of a (m, n), m >= n -> Q (m, n), QᵀQ = I.

    Use the *modified* variant (numerically more stable): subtract the projection
    onto each finished q from the remainder immediately. If a column is (almost)
    linearly dependent (norm < 1e-12), raise ``ValueError``.
    """
    raise NotImplementedError("TODO: gram_schmidt")


# ---------------------------------------------------------------------------
# Exercise 2 ⭐⭐⭐ – QR decomposition with Householder reflections
# ---------------------------------------------------------------------------
def qr_householder(a: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """A (m, n) = Q R with Q (m, m) orthogonal and R (m, n) upper triangular.

    For each column k: v = x + sign(x_0) ||x|| e_1, H = I - 2 vvᵀ / vᵀv.
    (The sign avoids cancellation – why?)
    """
    raise NotImplementedError("TODO: qr_householder")


# ---------------------------------------------------------------------------
# Exercise 3 ⭐ – Back substitution
# ---------------------------------------------------------------------------
def back_substitution(r: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Solve R x = b for an upper triangular matrix R (n, n).

    Diagonal entry (almost) 0 -> ``ValueError``.
    """
    raise NotImplementedError("TODO: back_substitution")


# ---------------------------------------------------------------------------
# Exercise 4 ⭐⭐ – Least squares via QR (instead of the normal equations)
# ---------------------------------------------------------------------------
def least_squares_qr(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """β = argmin ||Xβ - y||² via X = QR  =>  R β = Qᵀ y  (only the first n rows).

    Use your functions from exercises 2 and 3.
    """
    raise NotImplementedError("TODO: least_squares_qr")


# ---------------------------------------------------------------------------
# Exercise 5 ⭐⭐ – Power iteration
# ---------------------------------------------------------------------------
def power_iteration(
    a: np.ndarray, n_iter: int, rng: np.random.Generator
) -> tuple[float, np.ndarray]:
    """Eigenvalue of largest magnitude and its eigenvector (norm 1) of a symmetric matrix.

    Start with a random vector, then repeatedly v <- Av / ||Av||. Eigenvalue via the
    Rayleigh quotient vᵀAv. Convergence rate ~ |λ2/λ1| (see the 📊 exercise).
    """
    raise NotImplementedError("TODO: power_iteration")


# ---------------------------------------------------------------------------
# Exercise 6 ⭐⭐ – Cholesky decomposition
# ---------------------------------------------------------------------------
def cholesky(a: np.ndarray) -> np.ndarray:
    """A = L Lᵀ for symmetric positive definite A; L lower triangular.

    Not symmetric or not positive definite -> ``ValueError``.
    """
    raise NotImplementedError("TODO: cholesky")


def is_positive_definite(a: np.ndarray) -> bool:
    """True if and only if a is symmetric and positive definite (hint: Cholesky)."""
    raise NotImplementedError("TODO: is_positive_definite")


# ---------------------------------------------------------------------------
# Exercise 7 ⭐⭐ – Simulating correlated normal variables
# ---------------------------------------------------------------------------
def correlated_normals(cov: np.ndarray, n: int, rng: np.random.Generator) -> np.ndarray:
    """n draws from N(0, cov) -> array (n, d).

    Idea: z ~ N(0, I), then x = L z has covariance L Lᵀ = cov.
    THE standard technique for multi-asset Monte Carlo.
    """
    raise NotImplementedError("TODO: correlated_normals")


# ---------------------------------------------------------------------------
# Exercise 8 ⭐⭐ – PCA via SVD (np.linalg.svd is allowed here)
# ---------------------------------------------------------------------------
def pca(x: np.ndarray, k: int) -> tuple[np.ndarray, np.ndarray]:
    """Principal components of data x (n_samples, d).

    Returns: (components (k, d) with unit-norm rows, explained_variance_ratio (k,)).
    Center the data first!
    """
    raise NotImplementedError("TODO: pca")


# ---------------------------------------------------------------------------
# Exercise 9 ⭐⭐ – Best rank-k approximation (Eckart–Young, svd allowed)
# ---------------------------------------------------------------------------
def low_rank_approx(a: np.ndarray, k: int) -> np.ndarray:
    """Best rank-k approximation of a in the Frobenius norm: U_k Σ_k V_kᵀ."""
    raise NotImplementedError("TODO: low_rank_approx")


def condition_number(a: np.ndarray) -> float:
    """κ(A) = σ_max / σ_min (svd allowed). Large κ = numerically delicate."""
    raise NotImplementedError("TODO: condition_number")


# ---------------------------------------------------------------------------
# Exercise 10 ⭐⭐ – Orthogonal projection
# ---------------------------------------------------------------------------
def projection_matrix(a: np.ndarray) -> np.ndarray:
    """Projection matrix onto the column space of a (m, n): P = Q Qᵀ.

    Q from your Gram-Schmidt. Properties: P² = P, Pᵀ = P, P a = a.
    """
    raise NotImplementedError("TODO: projection_matrix")


# ---------------------------------------------------------------------------
# Exercise 11 ⭐⭐ – Stationary distribution of a Markov chain (solve allowed)
# ---------------------------------------------------------------------------
def stationary_distribution(p: np.ndarray) -> np.ndarray:
    """π with π P = π and Σπ = 1 for a row-stochastic matrix P.

    Hint: (Pᵀ - I) πᵀ = 0 is underdetermined – replace one equation with
    Σπ = 1 and solve with ``np.linalg.solve`` (allowed here).
    """
    raise NotImplementedError("TODO: stationary_distribution")
