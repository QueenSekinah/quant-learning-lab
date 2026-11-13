# 🔢 Python 03 – NumPy

> **Goal:** Think in arrays instead of loops. NumPy is the foundation of pandas, scipy,
> scikit-learn and practically every research stack at quant firms.
> **Duration:** ~2 weeks · **Prerequisites:** [01_core](../01_core/README.md) · **Phase:** 1
> **Files:** [`ex_numpy.py`](ex_numpy.py) · [`test_ex_numpy.py`](test_ex_numpy.py)

```powershell
pytest basics/python/03_numpy
```

**Golden rule:** No Python loops over data elements (exceptions are stated in the docstring).
Several tests measure the runtime.

---

## 🎯 Learning Objectives

- [ ] Understand `ndarray`: `dtype`, `shape`, `strides`, C vs. Fortran order
- [ ] Reliably distinguish **views vs. copies** (slicing ↔ fancy indexing)
- [ ] Apply the **broadcasting** rules in your sleep (`keepdims`, `None` axes)
- [ ] ufuncs, reductions (`sum`, `mean` with `axis`), `accumulate`, `outer`
- [ ] Boolean masking & fancy indexing
- [ ] Linear algebra: `@`, `solve`, `lstsq`, `eigh`, `svd` – and why you avoid `inv`
- [ ] Reproducible randomness with `np.random.default_rng(seed)`
- [ ] Performance intuition: why vectorized code is 10–100× faster

## 📖 Theory Overview

| Topic | Key idea |
|---|---|
| Memory layout | An array is a contiguous block of memory + metadata (`dtype`, `shape`, `strides`). Transposing copies nothing; it only changes the strides |
| Views | `a[1:5]`, `a.T`, `a.reshape(...)` are usually **views**. Writing into them changes the original. `a[[0, 2]]` and `a[a > 0]` are **copies** |
| Broadcasting | Shapes are compared from the right. Each dimension must be equal or 1: `(3,1) + (4,)` gives `(3,4)` |
| Vectorization | The loop runs in C: no per-element type checks, SIMD, cache-friendly |
| dtype pitfalls | `int64` overflows **silently** (Python `int` does not!). `float32` has only ~7 digits of precision |
| Numerics | `inv(XᵀX)` squares the condition number. `lstsq` or QR are better – more in [math/01](../../math/01_linear_algebra/README.md) |
| Randomness | Pass `rng = np.random.default_rng(42)` around as a parameter. No global seeds |

## 🧪 Coding Exercises (with tests) → `ex_numpy.py`

| # | Function | Topic | ⭐ |
|---|---|---|---|
| 1 | `log_returns` | `diff`, `log`, axes | ⭐ |
| 2 | `rolling_mean` | cumsum trick, runtime test | ⭐⭐ |
| 3 | `zscore` | Broadcasting with `keepdims` | ⭐ |
| 4 | `covariance_matrix` | Centering + `X.T @ X` (without `np.cov`) | ⭐⭐ |
| 5 | `correlation_from_covariance` | `outer`, diagonal | ⭐⭐ |
| 6 | `pairwise_distances` | 3D broadcasting, `einsum` | ⭐⭐ |
| 7 | `simulate_random_walks` | Randomness, `cumsum`, reproducibility | ⭐⭐ |
| 8 | `monte_carlo_pi` | Monte Carlo, boolean masks | ⭐ |
| 9 | `top_k_indices` | `argpartition` – O(n) instead of O(n log n) | ⭐⭐ |
| 10 | `ewma` | Recursive filters (a loop is allowed) | ⭐⭐ |
| 11 | `one_hot` | Fancy indexing | ⭐ |
| 12 | `portfolio_volatility` | Quadratic form `wᵀΣw` | ⭐ |
| 13 | `least_squares` | `lstsq` | ⭐⭐ |
| 14 | `winsorize_std`, `drawdown` | `clip`, `maximum.accumulate` | ⭐⭐ |
| 15 | `mandelbrot_counts` | Vectorized iteration with masks | ⭐⭐⭐ |

## 📊 Visualization Exercises (a foretaste of [05_matplotlib](../05_matplotlib/README.md))

Create `plots.py` and save the images under `figures/`:

1. **Mandelbrot** – `mandelbrot_counts` on a 1200×800 grid, `plt.imshow` with `extent` and a
   logarithmic color scale. Then zoom in on `-0.75 + 0.1i` with width 0.01. What happens with `max_iter`?
2. **Random walks** – 20 paths plus the envelope ±2√n. Next to it, a histogram of the end points of
   10,000 paths with the normal distribution N(0, n) overlaid.
3. **Monte Carlo convergence** – error |π̂ − π| vs. n on log-log axes. Draw a reference line
   with slope −½. Why exactly −½?
4. **Speedup experiment** – runtime "Python loop vs. NumPy" for n = 10², 10³, …, 10⁷
   (log-log). From which n on does NumPy pay off?

## 🎯 Bonus Exercises

1. **`rolling_std` via cumsum of squares** ⭐⭐ – then test it with values around 10⁹. Why does the
   result become nonsense? *(Catastrophic cancellation, see [math/06](../../math/06_numerical_methods/README.md))*
2. **`sliding_window_view`** ⭐ – Solve exercise 2 a second time with it. What does it cost in memory?
3. **Strides detective** ⭐⭐ – Create `a = np.arange(12).reshape(3, 4)` and print `a.strides`, `a.T.strides`
   and `a[:, ::2].strides`. Explain every number.
4. **Column-wise vs. row-wise** ⭐⭐ – Sum a 10000×10000 matrix once over rows and
   once over columns, looping over the outer dimension. Measure the difference and explain it
   in terms of cache lines.

## ✍️ Comprehension Questions

1. `b = a[::2]; b[0] = 99`: does `a` change? And with `c = a[[0, 2]]; c[0] = 99`?
2. What is the shape of `np.ones((5, 1, 3)) + np.ones((4, 1))`? Justify using the broadcasting rules.
3. Why is `np.linalg.inv(X.T @ X) @ X.T @ y` numerically worse than `lstsq`?
4. What are strides, and why is `a.T` "free"?
5. What happens with `np.array([2**62]) * 4`, and what with `2**62 * 4` in pure Python?
6. Why should you never use `np.random.seed()` in library code?
7. What is the difference between `np.argsort` and `np.argpartition`? What are their complexities?

## 📚 Resources

- [NumPy: the absolute basics](https://numpy.org/doc/stable/user/absolute_beginners.html) and [Broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html)
- *Python for Data Analysis* (McKinney, 3rd ed., [free online](https://wesmckinney.com/book/)), chapter 4
- [From Python to NumPy](https://www.labri.fr/perso/nrougier/from-python-to-numpy/) (Rougier) – vectorized thinking
- [100 NumPy Exercises](https://github.com/rougier/numpy-100) – ideal for in between

## ✅ Completion Checklist

- [ ] `pytest basics/python/03_numpy` → all green
- [ ] All 4 visualizations saved under `figures/`
- [ ] At least 2 bonus exercises
- [ ] Comprehension questions answered
