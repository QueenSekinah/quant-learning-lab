# 📐 Math 01 – Linear Algebra

> **Goal:** Understand matrices as *maps*, implement the standard decompositions (QR, Cholesky, eigen, SVD) yourself
> and know what they mean in finance: covariance matrices, factor models, PCA, regression
> and correlated simulation.
> **Duration:** ~3 weeks · **Prerequisites:** [python/03_numpy](../../python/03_numpy/README.md) · **Phase:** 1
> **Files:** [`ex_linalg.py`](ex_linalg.py) · [`test_ex_linalg.py`](test_ex_linalg.py) · your plots: `plots.py` → `figures/`

```powershell
pytest basics/math/01_linear_algebra
```

---

## 🎯 Learning Objectives

- [ ] Matrix = linear map. Determinant = volume factor, rank, kernel, image
- [ ] Orthogonality, projections, Gram-Schmidt, QR
- [ ] Eigenvalues/eigenvectors, the **spectral theorem** for symmetric matrices
- [ ] Positive (semi-)definite matrices. Why every covariance matrix is PSD
- [ ] **SVD**, its geometric meaning and applications (PCA, rank-k approximation, condition number)
- [ ] Least squares as a projection, and why QR is better than the normal equations
- [ ] Markov chains as matrices

## 📖 Theory Overview

| Concept | Key idea | Where in quant? |
|---|---|---|
| Eigendecomposition | Σ = V Λ Vᵀ for symmetric Σ (real eigenvalues, orthogonal vectors) | Risk factors, portfolio variance |
| PSD | xᵀΣx ≥ 0 for all x, because that is a portfolio variance and it is never negative | Is this a valid correlation matrix? |
| Cholesky | Σ = L Lᵀ, the "square root" of a covariance matrix | Correlated Monte Carlo paths |
| SVD | A = U Σ Vᵀ: rotation, stretch, rotation. Every matrix has one | PCA, noise filtering, rank |
| Projection | ŷ = Py, residual ⟂ column space | Regression = projection |
| Conditioning | κ(A) = σ_max/σ_min. Errors are amplified by up to κ | Unstable regressions, portfolio optimization |
| Normal equations | κ(XᵀX) = κ(X)², the condition number is **squared** | That is why QR/lstsq instead of `inv(XᵀX)` |

## 🧪 Coding Exercises (with tests) → `ex_linalg.py`

| # | Function | ⭐ |
|---|---|---|
| 1 | `gram_schmidt` (modified) | ⭐⭐ |
| 2 | `qr_householder` | ⭐⭐⭐ |
| 3 | `back_substitution` | ⭐ |
| 4 | `least_squares_qr` | ⭐⭐ |
| 5 | `power_iteration` | ⭐⭐ |
| 6 | `cholesky`, `is_positive_definite` | ⭐⭐ |
| 7 | `correlated_normals` | ⭐⭐ |
| 8 | `pca` (via SVD) | ⭐⭐ |
| 9 | `low_rank_approx`, `condition_number` | ⭐⭐ |
| 10 | `projection_matrix` | ⭐⭐ |
| 11 | `stationary_distribution` | ⭐⭐ |

## 📊 Visualization Exercises → `plots.py`

1. **Seeing linear maps** ⭐⭐ – 2×2 panels for four matrices (rotation, shear, scaling and a symmetric
   matrix). For each, show the unit grid and the unit circle before (light) and after (bold). Draw the
   eigenvectors, scaled by their eigenvalues, as arrows. How do the semi-axes of the ellipse relate to the
   singular values?
2. **SVD image compression** ⭐⭐ – Load the sample image (`matplotlib.cbook.get_sample_data("grace_hopper.jpg")`) and
   convert it to grayscale. Show the rank-k approximations for k = 1, 5, 20, 50 and the original. Next to it, the
   singular values (log y) and the cumulative "energy" Σσᵢ² / Σσ². At which k is 99 % reached?
3. **PCA of a yield curve** ⭐⭐⭐ – Simulate daily changes of a yield curve for maturities τ = 0.25 … 30 years as
   Δy(τ) = L·1 + S·e^(−τ/2) + C·(τ/2)e^(−τ/2) + noise, with random factors L, S, C. Run your `pca` and plot
   the first 3 components against τ. You should recognize **level, slope, curvature** – a classic
   interview question in rates.
4. **Convergence of the power method** ⭐⭐ – Error |λ̂ₖ − λ₁| vs. iteration (log y) for matrices with λ₂/λ₁ = 0.5,
   0.9 and 0.99. Also draw the theoretical rate (λ₂/λ₁)^(2k).
5. **Regression as a projection (3D)** ⭐⭐ – Two columns of X span a plane in ℝ³. Draw y, ŷ = Py
   and the residual. Show that the residual is perpendicular to the plane.
6. **A Markov chain converges** ⭐ – Distribution πₜ = π₀Pᵗ for three different starting states over t = 0…30, with the
   stationary distribution as a dashed line.
7. **Conditioning in action** ⭐⭐ – Solve Hilbert systems Hx = b (known x) for n = 2…14. Plot the relative error and κ(H)
   (log y). Compare least squares via the normal equations and via QR on the same axis.

## ✍️ Theory & Proofs (on paper)

1. Show: the eigenvalues of a real symmetric matrix are real, and eigenvectors for distinct eigenvalues are orthogonal.
2. Show: every sample covariance matrix is positive semidefinite. When is it *not* positive definite? (T < N!)
3. Show that P = X(XᵀX)⁻¹Xᵀ is idempotent and symmetric.
4. Derive the normal equations XᵀXβ = Xᵀy (via differentiation **and** via orthogonality of the residual).
5. Why does κ(XᵀX) = κ(X)² hold?

## 🎯 Interview Questions (out loud, time limit ~5 min)

1. What are the eigenvalues of an n×n correlation matrix whose off-diagonal entries are all ρ? For which ρ is it valid?
   *(Check your answer: 1 + (n−1)ρ once and 1 − ρ (n−1) times. Valid for −1/(n−1) ≤ ρ ≤ 1.)*
2. Is the matrix with ρ₁₂ = 0.9, ρ₁₃ = 0.9 and ρ₂₃ = −0.9 a valid correlation matrix? Justify without a calculator.
3. You have 500 stocks and 250 days of data. What is wrong with the sample covariance matrix, and what do you do about it?
   *(Rank ≤ 249, shrinkage, factor model, see [math/08 random matrix theory](../08_playground/README.md))*
4. How do you simulate two stocks with correlation 0.7?
5. What does the first eigenvector of the correlation matrix of S&P 500 returns tell you?

## 📚 Resources

- [3Blue1Brown: Essence of Linear Algebra](https://www.3blue1brown.com/topics/linear-algebra), the intuition (watch it first!)
- Gilbert Strang, *MIT 18.06 Linear Algebra* ([OCW](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/))
- *Linear Algebra Done Right* (Axler, 4th ed., [free](https://linear.axler.net/)) for the theory
- *Numerical Linear Algebra* (Trefethen & Bau) for QR, SVD and conditioning if you want to go deeper

## ✅ Completion Checklist

- [ ] `pytest basics/math/01_linear_algebra` → all green
- [ ] At least 5 of the 7 visualizations in `figures/`
- [ ] Proofs 1–4 on paper
- [ ] Interview questions 1–4 answered out loud
