# 🔧 Math 06 – Numerical Methods & Floating Point

> **Goal:** Understand how computers *really* compute. That includes floating-point errors, cancellation and orders of convergence,
> as well as the standard methods for root finding, integrals and differential equations. A large share of the
> "inexplicable" bugs in pricing and risk code are actually numerics.
> **Duration:** ~2–3 weeks · **Prerequisites:** [02_calculus_optimization](../02_calculus_optimization/README.md) · **Phase:** 2
> **Files:** [`ex_numerics.py`](ex_numerics.py) · [`test_ex_numerics.py`](test_ex_numerics.py)

```powershell
pytest basics/math/06_numerical_methods
```

---

## 🎯 Learning Objectives

- [ ] IEEE-754: mantissa, exponent, machine epsilon ε ≈ 2.2·10⁻¹⁶, rounding, `inf`/`nan`, subnormal numbers
- [ ] Recognize and avoid **catastrophic cancellation**
- [ ] Stable algorithms: Kahan summation, Welford, log-sum-exp, `log1p`/`expm1`
- [ ] Root finding: bisection (linear), secant (≈1.618), Newton (quadratic), and when each method fails
- [ ] Quadrature: trapezoid O(h²), Simpson O(h⁴), Monte Carlo O(n^−½)
- [ ] ODEs: Euler vs. Runge-Kutta 4, stability and energy conservation
- [ ] Interpolation and Runge's phenomenon
- [ ] Measuring the order of the error: log-log plots and slopes

## 📖 Theory Overview

| Phenomenon | Example | Remedy |
|---|---|---|
| Absorption | 1.0 + 10⁻¹⁶ == 1.0 | Kahan/Neumaier summation (Python's `sum()` does this since 3.12!) |
| Cancellation | E[x²] − E[x]² for values around 10⁹ | Welford, center before squaring |
| Overflow | e^1000 = inf | log-sum-exp, compute in log space |
| Small arguments | log(1 + x), eˣ − 1 for x ≈ 10⁻¹⁰ | `np.log1p`, `np.expm1` |
| Difference quotient | Error ≈ Ch² + ε/h. A too-small h makes it **worse** | optimal h ≈ ε^(1/3) for central differences |
| Comparisons | `0.1 + 0.2 == 0.3` is False | `math.isclose`, tolerances, integer ticks |

| Method | Order | Needs |
|---|---|---|
| Bisection | linear, halves the error per step | a sign change |
| Secant | ≈ 1.618 (the golden ratio!) | two starting values |
| Newton | quadratic, the number of correct digits doubles | f′ and a good starting value |
| Brent (scipy) | robust + fast | an interval with a sign change |

## 🧪 Coding Exercises (with tests) → `ex_numerics.py`

| # | Function(s) | ⭐ |
|---|---|---|
| 1 | `bisection` | ⭐ |
| 2 | `newton_raphson` | ⭐⭐ |
| 3 | `secant` | ⭐⭐ |
| 4 | `trapezoid`, `simpson` | ⭐⭐ |
| 5 | `machine_epsilon`, `kahan_sum`, `log_sum_exp`, `welford_variance` | ⭐⭐ |
| 6 | `euler`, `rk4` | ⭐⭐ |
| 7 | `lagrange_interpolate` | ⭐⭐ |
| 8 | `monte_carlo_integral` (with antithetic variates) | ⭐⭐ |
| 9 | `richardson_derivative` | ⭐⭐ |

## 📊 Visualization Exercises → `plots.py`

1. **The U-curve of differentiation** ⭐⭐ *(a classic!)* – Error of the forward and central difference for f = sin at x = 1 vs.
   h = 10⁻¹…10⁻¹⁶ (log-log). On the left the truncation error dominates (slope 1 and 2), on the right the rounding error (slope −1). Mark the
   theoretically optimal h.
2. **Convergence of root finders** ⭐⭐ – |xₖ − x*| vs. k (log y) for bisection, secant and Newton. Read off the orders.
   Second panel: Newton on f(x) = x^(1/3) diverges; on f(x) = (x − 1)² it converges only linearly (double root).
3. **Integration error** ⭐ – Error of trapezoid, Simpson and Monte Carlo vs. n (log-log) with reference slopes −2, −4, −½.
4. **Euler vs. RK4 in phase space** ⭐⭐ – Harmonic oscillator over 10 periods: Euler spirals outward, RK4 stays on the circle.
   Next to it, the energy over time.
5. **Runge's phenomenon** ⭐⭐ – Interpolate f(x) = 1/(1 + 25x²) on [−1, 1] with 5, 9 and 15 equispaced nodes and then with
   Chebyshev nodes cos((2k+1)π/2n). What happens at the boundary?
6. **Making cancellation visible** ⭐ – (1 − cos x)/x² vs. x ∈ [10⁻⁹, 10⁻¹] (log x), once naively and once stably as 2 sin²(x/2)/x².
   The true limit is ½.
7. **Monte Carlo variance reduction** ⭐⭐ – Histogram of 1000 MC estimates of ∫₀¹ eˣ dx, each with n = 1000, once naive and once antithetic.

## ✍️ Theory & Derivations (on paper)

1. Derive why the optimal step for the central difference quotient is h* ∝ ε^(1/3).
2. Show the quadratic convergence of Newton at a simple root (Taylor!). Why is it only linear at double roots?
3. Why do antithetic variates work for monotone functions? (Cov(f(U), f(1−U)) < 0)
4. What is the condition number of a function? Compute it for f(x) = x − 1 at x ≈ 1.

## 🎯 Interview Questions

1. Why is `0.1 + 0.2 != 0.3`? How do you compare floats correctly?
2. You sum 10⁹ small floats. What can go wrong, and how do you avoid it?
3. How do you compute the implied volatility of an option? Which method, which starting value, what can go wrong?
4. Why do exchanges store prices as integers?
5. What is the difference between `float32` and `float64` in precision and speed? When is `float32` enough?

## 📚 Resources

- [What Every Computer Scientist Should Know About Floating-Point Arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) (Goldberg), the classic
- *Numerical Recipes* (Press et al.), pure practice
- *Accuracy and Stability of Numerical Algorithms* (Higham) for depth
- [Floating Point Visually Explained](https://fabiensanglard.net/floating_point_visually_explained/)

## ✅ Completion Checklist

- [ ] `pytest basics/math/06_numerical_methods` → all green
- [ ] Visualizations 1, 2, 4 and 5
- [ ] Derivations 1 and 2 on paper
- [ ] Interview questions answered out loud
