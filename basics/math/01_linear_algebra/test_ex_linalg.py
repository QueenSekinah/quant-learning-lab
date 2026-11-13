"""Tests for math 01 – Linear algebra.  Run: pytest basics/math/01_linear_algebra"""

import numpy as np
import pytest
from numpy.testing import assert_allclose

from ex_linalg import (
    back_substitution,
    cholesky,
    condition_number,
    correlated_normals,
    gram_schmidt,
    is_positive_definite,
    least_squares_qr,
    low_rank_approx,
    pca,
    power_iteration,
    projection_matrix,
    qr_householder,
    stationary_distribution,
)


@pytest.fixture
def rng():
    return np.random.default_rng(7)


@pytest.fixture
def spd(rng):
    m = rng.normal(size=(5, 5))
    return m @ m.T + 5 * np.eye(5)


# Exercise 1
def test_gram_schmidt(rng):
    a = rng.normal(size=(6, 4))
    q = gram_schmidt(a)
    assert q.shape == (6, 4)
    assert_allclose(q.T @ q, np.eye(4), atol=1e-12)
    # same column space: the projection of a onto span(q) is a itself
    assert_allclose(q @ (q.T @ a), a, atol=1e-10)
    with pytest.raises(ValueError):
        gram_schmidt(np.array([[1.0, 2.0], [2.0, 4.0]]))


# Exercise 2
@pytest.mark.parametrize("shape", [(4, 4), (6, 3), (5, 1)])
def test_qr_householder(rng, shape):
    a = rng.normal(size=shape)
    q, r = qr_householder(a)
    assert q.shape == (shape[0], shape[0]) and r.shape == shape
    assert_allclose(q.T @ q, np.eye(shape[0]), atol=1e-12)
    assert_allclose(q @ r, a, atol=1e-12)
    assert_allclose(np.tril(r, -1), 0, atol=1e-12)


# Exercise 3
def test_back_substitution(rng):
    r = np.triu(rng.normal(size=(5, 5))) + 3 * np.eye(5)
    b = rng.normal(size=5)
    assert_allclose(r @ back_substitution(r, b), b, atol=1e-12)
    with pytest.raises(ValueError):
        back_substitution(np.array([[1.0, 2.0], [0.0, 0.0]]), np.ones(2))


# Exercise 4
def test_least_squares_qr(rng):
    x = np.column_stack([np.ones(100), rng.normal(size=(100, 3))])
    y = x @ np.array([1.0, -2.0, 0.5, 3.0]) + rng.normal(scale=0.1, size=100)
    expected, *_ = np.linalg.lstsq(x, y, rcond=None)
    assert_allclose(least_squares_qr(x, y), expected, atol=1e-10)


# Exercise 5
def test_power_iteration(spd, rng):
    value, vector = power_iteration(spd, 500, rng)
    eigvals, eigvecs = np.linalg.eigh(spd)
    assert value == pytest.approx(eigvals[-1], rel=1e-8)
    assert np.linalg.norm(vector) == pytest.approx(1.0)
    assert abs(vector @ eigvecs[:, -1]) == pytest.approx(1.0, abs=1e-6)


# Exercise 6
def test_cholesky(spd):
    low = cholesky(spd)
    assert_allclose(low, np.tril(low))
    assert_allclose(low @ low.T, spd, atol=1e-10)
    assert_allclose(low, np.linalg.cholesky(spd), atol=1e-10)


def test_cholesky_rejects_and_pd_check():
    not_pd = np.array([[1.0, 2.0], [2.0, 1.0]])  # eigenvalues 3 and -1
    with pytest.raises(ValueError):
        cholesky(not_pd)
    with pytest.raises(ValueError):
        cholesky(np.array([[2.0, 1.0], [0.0, 2.0]]))  # not symmetric
    assert not is_positive_definite(not_pd)
    assert is_positive_definite(np.eye(3))


# Exercise 7
def test_correlated_normals():
    cov = np.array([[1.0, 0.8, 0.2], [0.8, 1.0, 0.4], [0.2, 0.4, 1.0]]) * 0.04
    x = correlated_normals(cov, 200_000, np.random.default_rng(1))
    assert x.shape == (200_000, 3)
    assert_allclose(np.cov(x, rowvar=False), cov, atol=0.002)


# Exercise 8
def test_pca(rng):
    factor = rng.normal(size=(2000, 1))
    loadings = np.array([[1.0, 0.9, 0.8, 0.7, 0.6]])
    x = factor @ loadings + 0.2 * rng.normal(size=(2000, 5))
    comps, ratio = pca(x, 2)
    assert comps.shape == (2, 5) and ratio.shape == (2,)
    assert_allclose(np.linalg.norm(comps, axis=1), 1.0)
    eigvals, eigvecs = np.linalg.eigh(np.cov(x, rowvar=False))
    assert ratio[0] == pytest.approx(eigvals[-1] / eigvals.sum(), rel=1e-8)
    assert abs(comps[0] @ eigvecs[:, -1]) == pytest.approx(1.0, abs=1e-8)


# Exercise 9
def test_low_rank_and_condition(rng):
    a = rng.normal(size=(8, 6))
    s = np.linalg.svd(a, compute_uv=False)
    approx = low_rank_approx(a, 2)
    assert np.linalg.matrix_rank(approx) == 2
    assert np.linalg.norm(a - approx) == pytest.approx(np.sqrt((s[2:] ** 2).sum()))
    assert condition_number(a) == pytest.approx(np.linalg.cond(a))
    hilbert = 1.0 / (np.arange(1, 9)[:, None] + np.arange(8)[None, :])
    assert condition_number(hilbert) > 1e9  # notoriously ill-conditioned


# Exercise 10
def test_projection_matrix(rng):
    a = rng.normal(size=(5, 2))
    p = projection_matrix(a)
    assert_allclose(p @ p, p, atol=1e-12)
    assert_allclose(p, p.T, atol=1e-12)
    assert_allclose(p @ a, a, atol=1e-12)
    assert np.trace(p) == pytest.approx(2.0)  # trace = rank


# Exercise 11
def test_stationary_distribution():
    p = np.array([[0.9, 0.075, 0.025], [0.15, 0.8, 0.05], [0.25, 0.25, 0.5]])
    pi = stationary_distribution(p)
    assert pi.sum() == pytest.approx(1.0)
    assert_allclose(pi @ p, pi, atol=1e-12)
    assert_allclose(pi, [0.625, 0.3125, 0.0625], atol=1e-12)
