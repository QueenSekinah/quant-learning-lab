# P02 – Monte Carlo Option Pricer (Python → C++ → pybind11)

| | |
|---|---|
| **Difficulty** | ⭐⭐ |
| **Duration** | ~3–4 weeks |
| **Languages / tools** | Python (NumPy, scipy), C++20, CMake, GoogleTest, pybind11 |
| **Phase** | 1–2 (Python part after [math/03](../../basics/math/03_probability/README.md), C++ part after [cpp/01–03](../../basics/cpp/README.md)) |
| **Roles** | QR ⭐⭐ · QT ⭐⭐ · QD ⭐⭐⭐ |

## 🎯 Goal

A Monte Carlo pricing library for European and exotic options. First as a clean Python prototype, then as a
**fast, parallel C++ engine** that can be called from Python via pybind11. At the end both implementations stand side by side:
the same results, a measured speedup.

## 💼 Why It Matters

"Research in Python, production in C++" is the standard pattern in the industry. The project shows that you connect **both worlds**,
work numerically correctly (convergence, confidence intervals, variance reduction) and can measure performance.

## 🧰 Prerequisites

- [finance/02_derivatives](../../basics/finance/02_derivatives/README.md), [math/05](../../basics/math/05_stochastic_processes/README.md), [math/06](../../basics/math/06_numerical_methods/README.md)
- [cpp/03_memory](../../basics/cpp/03_memory/README.md), [cpp/06_concurrency](../../basics/cpp/06_concurrency/README.md) (for M4), [cpp/08_tooling](../../basics/cpp/08_tooling/README.md) (pybind11)

## 📋 Milestones

### M1 – Python prototype
- [ ] A GBM path generator (exact solution), European call/put via MC with standard error and 95 % CI
- [ ] Validation against Black-Scholes: convergence plot (error vs. paths, log-log, slope −½)
- [ ] A clean API: `price(payoff, model, n_paths, seed) -> Result(price, stderr, ci)`

### M2 – Variance reduction
- [ ] Antithetic variates
- [ ] Control variates (e.g. the stock itself, or the geometric Asian option with its closed-form price)
- [ ] Quasi-Monte Carlo (Sobol sequences, `scipy.stats.qmc`) with a Brownian bridge construction
- [ ] A comparison table: variance reduction factor and time per method

### M3 – Exotic options
- [ ] Asian option (arithmetic average), barrier option (up-and-out), lookback
- [ ] Barrier: make the discretization error visible and reduce it with a Brownian bridge correction
- [ ] Greeks via finite differences with **common random numbers**, plus the pathwise delta for the European call

### M4 – C++ engine
- [ ] The same functionality in C++20: `<random>` (mt19937_64 or a fast PCG), payoffs as templates/concepts
- [ ] Multithreading with the thread pool from [cpp/06](../../basics/cpp/06_concurrency/README.md), reproducible via one seed per thread
- [ ] A GoogleTest suite (including a comparison with Black-Scholes within 3 standard errors)
- [ ] Benchmark: paths/second for 1, 2, 4, 8 threads vs. NumPy

### M5 – Python binding
- [ ] A pybind11 module `mcpricer`, callable like the Python version
- [ ] A notebook comparing both implementations (result, CI, runtime)

## ✅ Definition of Done

- C++ and Python prices agree within the confidence intervals
- C++ (8 threads) is at least **20× faster** than the vectorized Python version, measured and documented
- Tests in both languages, a README with convergence and speedup charts

## 🏗️ Suggested Structure

```
P02_monte_carlo_pricer/
├── python/mcpy/ (models.py, payoffs.py, engine.py, variance_reduction.py)
├── python/tests/
├── cpp/
│   ├── CMakeLists.txt
│   ├── include/mc/ (model.hpp, payoff.hpp, engine.hpp, rng.hpp)
│   ├── src/ · tests/ · bench/
│   └── bindings/mcpricer.cpp
└── notebooks/comparison.ipynb
```

## 🚀 Extensions

- The Heston model (stochastic vol) with full-truncation Euler
- American options via Longstaff-Schwartz (regression Monte Carlo)
- SIMD (AVX2) for path generation, a GPU version (CUDA/CuPy) as a bonus
- Adjoint algorithmic differentiation (AAD) for Greeks

## ⚠️ Typical Pitfalls

- Using the same seed in all threads produces correlated instead of independent paths
- Confusing the discretization error (barriers!) with the Monte Carlo error
- Benchmarking a debug build
- Memory: 10⁷ paths × 252 steps don't fit into RAM – stream them and don't store the paths

## 🗣️ Afterwards, in an Interview You Can …

- explain why the MC error falls like 1/√n and how variance reduction works
- talk about Python/C++ integration and real speedup measurements
- discuss Greeks and how to compute them numerically

## 📚 Resources

- *Monte Carlo Methods in Financial Engineering* (Paul Glasserman), **the** reference
- *C++ Design Patterns and Derivatives Pricing* (Mark Joshi)
- [pybind11 + NumPy](https://pybind11.readthedocs.io/en/stable/advanced/pycpp/numpy.html)

## 📝 Lessons Learned *(fill in when finished)*

- What was harder than expected?
- What would I do differently next time?
- Which 3 sentences do I say about this project in an interview?
