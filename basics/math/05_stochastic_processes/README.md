# 🌊 Math 05 – Stochastic Processes

> **Goal:** Simulate random paths, understand their properties and estimate parameters from data: Brownian
> motion, GBM, Ornstein-Uhlenbeck, Poisson processes and Markov chains. The foundation for derivatives pricing,
> mean-reversion strategies and market-making models.
> **Duration:** ~3 weeks · **Prerequisites:** [03_probability](../03_probability/README.md), [04_statistics](../04_statistics/README.md) · **Phase:** 3
> **Files:** [`ex_stochastic.py`](ex_stochastic.py) · [`test_ex_stochastic.py`](test_ex_stochastic.py)

```powershell
pytest basics/math/05_stochastic_processes
```

---

## 🎯 Learning Objectives

- [ ] Random walk → Brownian motion (scaling limit), properties of W_t
- [ ] Quadratic variation: why (dW)² = dt
- [ ] Itô integral vs. Stratonovich, **Itô's lemma** (the chain rule of stochastic calculus)
- [ ] Geometric Brownian motion and its exact solution (the basis of Black-Scholes)
- [ ] Ornstein-Uhlenbeck: mean reversion, half-life, parameter estimation
- [ ] Poisson processes (order arrivals, jumps) and Markov chains
- [ ] Martingales, the reflection principle, first-passage times

## 📖 Theory Overview

| Process | SDE / definition | Properties | Use |
|---|---|---|---|
| Brownian motion | W₀ = 0, increments ~ N(0, Δt), independent | continuous, nowhere differentiable, QV = t | Basis of all diffusion models |
| GBM | dS = μS dt + σS dW | S_t lognormal, E[S_t] = S₀e^{μt} | Stock prices in Black-Scholes |
| OU | dX = θ(μ − X)dt + σ dW | stationary, Var = σ²/2θ, half-life ln2/θ | Spreads (pairs trading), rates (Vasicek), volatility |
| Poisson | Counting process with rate λ | inter-arrival times Exp(λ), N_t ~ Poi(λt) | Order flow, jumps (Merton) |
| Markov chain | P(X_{n+1} \| past) = P(X_{n+1} \| X_n) | stationary distribution πP = π | Regime models, rating transitions |

**Itô's lemma** (for f(t, X_t) with dX = a dt + b dW):
df = (∂f/∂t + a ∂f/∂x + ½ b² ∂²f/∂x²) dt + b ∂f/∂x dW

The extra term ½b²f'' is the difference from the ordinary chain rule. It comes from (dW)² = dt.

## 🧪 Coding Exercises (with tests) → `ex_stochastic.py`

| # | Function(s) | ⭐ |
|---|---|---|
| 1 | `brownian_motion` | ⭐ |
| 2 | `gbm_paths` (exact solution) | ⭐⭐ |
| 3 | `ou_paths` (exact discretization) | ⭐⭐ |
| 4 | `poisson_arrivals` | ⭐ |
| 5 | `quadratic_variation`, `ito_integral_w_dw`, `stratonovich_integral_w_dw` | ⭐⭐ |
| 6 | `simulate_markov_chain` | ⭐⭐ |
| 7 | `estimate_ou` (calibration via AR(1)) | ⭐⭐⭐ |
| 8 | `prob_max_exceeds`, `simulate_max_exceeds` (reflection principle) | ⭐⭐ |
| 9 | `brownian_bridge` | ⭐ |

## 📊 Visualization Exercises → `plots.py`

1. **From random walk to Brownian motion** ⭐ – The scaled random walk S_⌊nt⌋/√n for n = 10, 100, 1000 and 10⁵ in 4 panels.
   The picture becomes "fractal": zooming into a section looks the same again.
2. **BM fan** ⭐ – 50 paths of W_t with the envelopes ±√t and ±2√t, plus the empirical 95 % band.
3. **GBM fan chart** ⭐⭐ – 5/25/50/75/95 % quantiles of 10⁴ GBM paths (μ = 8 %, σ = 25 %, 5 years) as filled bands.
   Draw the mean and the median. Why is the median below the mean?
4. **Mean reversion** ⭐⭐ – OU paths for θ = 0.5, 2 and 10 (same σ²/2θ), starting far from the mean. Mark the half-life.
5. **Quadratic variation** ⭐⭐ – QV of a BM path and of a smooth path vs. the grid spacing Δt (log x). One curve goes to 1,
   the other to 0.
6. **Itô vs. Stratonovich** ⭐⭐ – For 1000 paths, the Itô sum vs. (W_T² − T)/2 and the Stratonovich sum vs. W_T²/2 as a scatter.
   Both lie on the diagonal. What is the systematic difference?
7. **Poisson process** ⭐ – 10 counting paths N_t (step functions) with the line λt, next to it a histogram of the inter-arrival times with
   the exponential density.
8. **Reflection principle** ⭐⭐ – A BM path that hits the barrier a, together with its twin reflected from the hitting time on. Next to it,
   P(max ≥ a) from simulation vs. the formula for different grid spacings (discretization error!).
9. **2D Brownian motion** ⭐ – (W¹_t, W²_t) as a path in the plane, color-coded by time.

## ✍️ Theory & Derivations (on paper)

1. Apply Itô's lemma to f(S) = ln S for GBM and derive the exact solution S_t = S₀ exp((μ − σ²/2)t + σW_t).
2. Compute E[W_t²], E[W_s W_t] (for s < t) and Var(W_t − W_s).
3. Show that W_t² − t is a martingale.
4. Derive the exact discretization of the OU process (hint: Itô on e^{θt}X_t).
5. Derive the half-life ln 2 / θ and convert it into trading days for θ = 12 per year.
6. Why is E[S_T] = S₀e^{μT}, but the median S₀e^{(μ−σ²/2)T}?

## 🎯 Interview Questions

1. What is the probability that a Brownian motion touches 1 by t = 1? *(≈ 31.7 %)*
2. What is E[W_t³]? E[W_t⁴]? *(0 and 3t²)*
3. What is d(W_t²)? Why not 2W_t dW_t?
4. A stock follows GBM with σ = 20 %. Roughly what is its daily volatility? *(σ/√252 ≈ 1.26 %)*
5. A spread follows OU with a half-life of 5 days. What does that mean for a pairs-trading strategy?

## 📚 Resources

- *Stochastic Calculus for Finance I & II* (Steven Shreve), **the** standard text (I = discrete, II = continuous)
- *Paul Wilmott Introduces Quantitative Finance*, an intuitive introduction
- MIT 18.S096 *Topics in Mathematics with Applications in Finance* ([OCW](https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/)), lectures on stochastics and Itô
- *Brownian Motion Calculus* (Ubbo Wiersema), a gentle introduction

## ✅ Completion Checklist

- [ ] `pytest basics/math/05_stochastic_processes` → all green
- [ ] Visualizations 1, 3, 4, 6 and 8
- [ ] Derivations 1, 3 and 4 on paper
- [ ] Interview questions answered out loud
