# 📐 Math Track

Quant firms hire computer scientists who **use mathematics like a tool**: fast, correctly and with
intuition. This track combines every topic on three levels:

1. **🧪 Implement** – build the algorithms yourself (`ex_*.py`, automatically tested)
2. **📊 Visualize** – *see* what happens with matplotlib (`plots.py` → `figures/`)
3. **✍️ Understand** – derivations on paper and interview questions answered out loud

## Modules

| # | Module | Core topics | Tests | Phase | Duration |
|---|---|---|---|---|---|
| 01 | [Linear Algebra](01_linear_algebra/README.md) | QR, Cholesky, eigen, SVD, PCA, projection, conditioning | ✅ 11 exercises | 1 | 3 wks |
| 02 | [Calculus & Optimization](02_calculus_optimization/README.md) | Gradients, GD/momentum/Adam/Newton, Lagrange, KKT | ✅ 10 | 2 | 2–3 wks |
| 03 | [Probability](03_probability/README.md) | Bayes, expectation, Markov, Kelly, simulation | ✅ 10 | 1 | 3–4 wks |
| 04 | [Statistics](04_statistics/README.md) | Bootstrap, OLS, tests, **multiple testing**, KDE | ✅ 10 | 2 | 3–4 wks |
| 05 | [Stochastic Processes](05_stochastic_processes/README.md) | BM, GBM, OU, Poisson, Itô, reflection | ✅ 9 | 3 | 3 wks |
| 06 | [Numerical Methods](06_numerical_methods/README.md) | Floating point, root finding, quadrature, ODEs, MC | ✅ 9 | 2 | 2–3 wks |
| 07 | [Time Series](07_time_series/README.md) | ACF, AR, GARCH, EWMA, cointegration, VR | ✅ 8 | 3 | 3 wks |
| 08 | [Playground](08_playground/README.md) | Fractals, chaos, **random matrix theory**, Fourier, Benford | 🎨 creative | any time | open |

## Recommended Order

```
03 Probability ─────────┬──> 04 Statistics ─┬──> 05 Stochastics ──> 07 Time Series
01 Linear Algebra ──────┤                   │
                        └──> 02 Optimization┴──> 06 Numerics
08 Playground: in parallel, as a reward
```

**Probability (03) first, or in parallel with 01**, because it matters most in interviews and takes the longest
to "click". Supplement it daily with problems from [interview/02_probability](../../interview/02_probability/README.md).

## Plot Conventions

- Every module has a `plots.py` that produces *all* charts of the module and saves them to `figures/`
- Use your style module from [python/05_matplotlib](../python/05_matplotlib/README.md) and check every chart against the checklist there
- A good title states the message, not just the topic
- Fixed seeds (`np.random.default_rng(42)`) so that charts are reproducible
