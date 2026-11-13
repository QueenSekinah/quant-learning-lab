# 📈 Math 02 – Calculus & Optimization

> **Goal:** Understand derivatives, Taylor expansions and optimization methods well enough to implement,
> visualize and derive them in an interview. Portfolio optimization, model calibration and machine learning
> are, in the end, all optimization problems.
> **Duration:** ~2–3 weeks · **Prerequisites:** [01_linear_algebra](../01_linear_algebra/README.md) · **Phase:** 2
> **Files:** [`ex_optimization.py`](ex_optimization.py) · [`test_ex_optimization.py`](test_ex_optimization.py)

```powershell
pytest basics/math/02_calculus_optimization
```

---

## 🎯 Learning Objectives

- [ ] Derivative, gradient, Hessian, chain rule (also for matrices: ∂(xᵀAx)/∂x = (A + Aᵀ)x)
- [ ] Taylor expansion: approximation and error term. The basis of delta/gamma hedging and Newton's method
- [ ] Convexity: why convex problems are "well-behaved"
- [ ] Gradient descent, momentum, Adam, Newton: convergence behavior and conditioning
- [ ] **Lagrange multipliers** and the KKT conditions
- [ ] Numerical differentiation and its sources of error

## 📖 Theory Overview

| Concept | Key idea |
|---|---|
| Taylor | f(x+h) ≈ f(x) + f'(x)h + ½f''(x)h². Delta-gamma approximation of an option price: ΔV ≈ Δ·ΔS + ½Γ·ΔS² |
| Convexity | Every local minimum is global. Hessian PSD ⟺ convex (for C² functions) |
| GD step size | On a quadratic, GD converges only for lr < 2/λ_max. The speed depends on κ = λ_max/λ_min |
| Momentum | "Heavy ball": damps the zigzag in ill-conditioned valleys |
| Newton | Quadratic convergence near the minimum, needs the Hessian (n² entries) |
| Lagrange | At the optimum ∇f is parallel to ∇g: ∇f = λ∇g. λ = "shadow price" of the constraint |
| KKT | Lagrange for inequalities: complementarity λᵢgᵢ(x) = 0 |

## 🧪 Coding Exercises (with tests) → `ex_optimization.py`

| # | Function | ⭐ |
|---|---|---|
| 1 | `derivative` (forward/backward/central) | ⭐ |
| 2 | `gradient`, `hessian` | ⭐⭐ |
| 3 | `gradient_descent` | ⭐ |
| 4 | `momentum` | ⭐⭐ |
| 5 | `adam` | ⭐⭐ |
| 6 | `newton_optimize` | ⭐⭐ |
| 7 | `golden_section` | ⭐⭐ |
| 8 | `taylor_exp`, `taylor_sin` | ⭐ |
| 9 | `min_variance_weights`, `tangency_weights` | ⭐⭐ |
| 10 | `solve_equality_qp` (KKT system) | ⭐⭐⭐ |

`rosenbrock`, `rosenbrock_grad` and `rosenbrock_hess` are given for the plots.

## 📊 Visualization Exercises → `plots.py`

1. **Optimizer race** ⭐⭐ – Contour plot of the Rosenbrock function (log-scaled levels) with the paths of GD, momentum,
   Adam and Newton starting from (−1.2, 1). Next to it, f(xₖ) vs. k (log y). Who wins, and why does GD take so long in the "banana valley"?
2. **Learning-rate phase diagram** ⭐⭐ – GD on f(x) = ½xᵀAx with A = diag(10, 1) for lr = 0.05, 0.15, 0.19 and 0.21. Four panels with
   the paths in the contour plot. Mark the theoretical limit 2/λ_max.
3. **Taylor approximations** ⭐ – sin(x) on [−2π, 2π] together with the Taylor polynomials of order 1, 3, 5, 7, 9. Where does each
   polynomial break away? Additionally e^x with the error |e^x − Tₙ(x)| on a log-y axis.
4. **Lagrange geometrically** ⭐⭐ – Contours of f(x, y) = x² + 2y² and the line x + y = 1. Mark the point of tangency and draw
   ∇f and ∇g there as arrows. They are parallel!
5. **Convex vs. non-convex (3D)** ⭐⭐ – `plot_surface` of x² + y² (convex) and a function with several local minima, e.g.
   Rastrigin. Start GD from 20 random points and show where the runs end up.
6. **Delta-gamma approximation** ⭐⭐ – For a call (Black-Scholes, e.g. from [python/05 `sample_data.bs_call`](../../python/05_matplotlib/sample_data.py)):
   the true price vs. S, plus the tangent (delta) and the parabola (delta + gamma) around S₀ = 100. How large is the error at ±10 %?

## ✍️ Theory & Derivations (on paper)

1. Derive the minimum-variance portfolio w = Σ⁻¹1 / (1ᵀΣ⁻¹1) using Lagrange multipliers.
2. Derive the tangency portfolio (max Sharpe). Why is it scale-invariant, and why is w ∝ Σ⁻¹(μ − r_f) enough?
3. Show: GD on ½xᵀAx converges if and only if 0 < lr < 2/λ_max.
4. Why can the minimum of a smooth function only be located numerically to about √ε ≈ 10⁻⁸, while a root
   can be located to ε ≈ 10⁻¹⁶? *(Hint: Taylor around the minimum)*
5. Show that f(x) = log(Σ eˣⁱ) is convex.

## 🎯 Interview Questions

1. What is the derivative of xˣ? *(A classic. Hint: take the logarithm)*
2. Without a calculator: roughly how large is √101? And e^0.1? *(Taylor!)*
3. You need to minimize a function, but you don't know its gradient and every evaluation takes a minute. Which methods come into question?
4. Why does training neural networks need momentum or Adam instead of plain GD?
5. What happens to mean-variance optimization when two assets are almost perfectly correlated? *(Conditioning → extreme long/short weights)*

## 📚 Resources

- *Convex Optimization* (Boyd & Vandenberghe, [free](https://web.stanford.edu/~boyd/cvxbook/)), ch. 1–5 and 9–10
- [Why Momentum Really Works](https://distill.pub/2017/momentum/) (Distill), interactive and brilliant
- 3Blue1Brown: *Essence of Calculus*
- *Numerical Optimization* (Nocedal & Wright) as a reference

## ✅ Completion Checklist

- [ ] `pytest basics/math/02_calculus_optimization` → all green
- [ ] Visualizations 1, 2, 4 and 6
- [ ] Derivations 1–3 on paper
- [ ] Interview questions answered out loud
