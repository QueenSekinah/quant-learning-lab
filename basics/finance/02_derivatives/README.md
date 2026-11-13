# 📜 Finance 02 – Derivatives & Options

> **Goal:** Understand options from the inside: payoffs, no-arbitrage, Black-Scholes, Greeks, implied volatility, trees, Monte Carlo
> and **why delta hedging works**. Options market makers (Optiver, IMC, SIG, Citadel Securities, Jane Street)
> expect you to talk about Greeks and vol as naturally as about prices.
> **Duration:** ~3–4 weeks · **Prerequisites:** [math/03](../../math/03_probability/README.md), [math/05](../../math/05_stochastic_processes/README.md) (can be done in parallel) · **Phase:** 2
> **Files:** [`ex_derivatives.py`](ex_derivatives.py) · [`test_ex_derivatives.py`](test_ex_derivatives.py)

```powershell
pytest basics/finance/02_derivatives
```

---

## 🎯 Learning Objectives

- [ ] Forwards, futures, options (call/put, European/American), payoff diagrams, strategies (spreads, straddles, butterflies)
- [ ] **No-arbitrage**: put-call parity, price bounds, forward pricing
- [ ] Risk-neutral valuation: binomial model → Black-Scholes
- [ ] **Greeks**: delta, gamma, vega, theta, rho – their intuition and how they relate (the gamma-theta trade-off!)
- [ ] Implied volatility, **smile/skew**, the vol surface
- [ ] Delta hedging: why gamma scalping makes money when realized vol > implied vol
- [ ] Numerics for derivatives: trees, Monte Carlo (with variance reduction), the PDE idea

## 📖 Theory Overview

| Concept | Key idea |
|---|---|
| Put-call parity | C − P = S − Ke^{−rT}, model-free. A violation means arbitrage |
| Risk-neutral | Price = discounted expectation under the measure in which all assets grow at r. μ plays **no** role! |
| Delta | ∂V/∂S, the hedge ratio. Call delta ≈ the "probability" of ending in the money (strictly, that probability under Q is N(d2)) |
| Gamma | ∂²V/∂S², curvature. Long gamma wins on large moves |
| Theta | Time decay. For a delta-hedged long option holder, Θ ≈ −½Γσ²S² – you *pay* for gamma |
| Vega | ∂V/∂σ, largest at the money and for long maturities |
| Implied vol | The σ that explains the market price – the "language" in which options are quoted |
| Smile/skew | Implied vol depends on the strike: crash fear (expensive puts), fat tails, jumps |
| Hedging PnL | ≈ ½ Γ S² (σ²_realized − σ²_implied) dt. This is what vol trading is about |

## 🧪 Coding Exercises (with tests) → `ex_derivatives.py`

| # | Function(s) | ⭐ |
|---|---|---|
| 1 | `call_payoff`, `put_payoff`, `straddle_payoff`, `bull_call_spread_payoff` | ⭐ |
| 2 | `forward_price`, `put_from_parity` | ⭐ |
| 3 | `norm_cdf`, `norm_pdf`, `black_scholes` | ⭐⭐ |
| 4 | `bs_greeks` (tested against finite differences) | ⭐⭐ |
| 5 | `implied_vol` (Newton + bisection, robust) | ⭐⭐⭐ |
| 6 | `binomial_crr` (European + American) | ⭐⭐ |
| 7 | `mc_european` (with antithetic variates) | ⭐⭐ |
| 8 | `delta_hedge_pnl` (discrete hedging) | ⭐⭐⭐ |

## 📊 Visualization Exercises → `plots.py`

1. **Payoff gallery** ⭐ – A 2×3 grid: long call, long put, straddle, strangle, bull spread, butterfly. Each with the payoff at expiry (solid)
   and today's value (dashed, Black-Scholes).
2. **The Greeks landscape** ⭐⭐ – Delta, gamma, vega and theta of a call vs. S for T = 1 month, 3 months and 1 year. Where is gamma largest, and why is it so peaked shortly before expiry?
3. **Binomial convergence** ⭐⭐ – The CRR price vs. n = 1…300 with the Black-Scholes line. The oscillation (even/odd n) is not a bug. Explain it.
4. **Implied vol smile** ⭐⭐⭐ – Generate option prices from a model with jumps (Merton) or fat tails via Monte Carlo.
   Use your `implied_vol` to compute the IV for strikes 70…130 and plot the smile. More depth follows in [P07](../../../projects/P07_vol_surface/README.md).
5. **Hedging error** ⭐⭐ – Histograms of the hedge PnL for 12, 52 and 252 rebalancings. Then: realized vol of 25 % while
   hedging with 20 %. Where does the mean move?
6. **Gamma scalping path** ⭐⭐⭐ – For *one* path over time: the stock price, delta, cumulative hedge PnL and theta loss. Show how gamma gains
   and theta costs offset each other.

## ✍️ Theory & Derivations (on paper)

1. Prove put-call parity with an arbitrage argument (two portfolios with the same payoff).
2. Derive the price in the one-period binomial model, once by replication and once via the risk-neutral probability.
3. Derive the Black-Scholes PDE via a delta-hedged portfolio and Itô's lemma.
4. Show ∂C/∂S = N(d1). (Hint: S φ(d1) = K e^{−rT} φ(d2))
5. Why is it never optimal to exercise an American call on a stock *without* dividends early?
6. Derive the approximation "ATM call ≈ 0.4 · S · σ · √T" (for r ≈ 0).

## 🎯 Interview Questions (options trader classics)

1. An ATM call on a stock at 100 with 20 % vol and 1 year to expiry: roughly what does it cost? *(≈ 8, via 0.4·S·σ·√T)*
2. What happens to the price of a call when vol rises? And to a put? Why?
3. You are long a straddle and delta-neutral. The stock jumps 10 %. Do you win or lose? And if nothing happens?
4. What is the delta of a deep in-the-money call? Of an at-the-money call shortly before expiry?
5. Why do index options have a skew (OTM puts are more expensive)?
6. How do you hedge vega? How do you hedge gamma?
7. A binary option pays $1 if S_T > K. How do you price it with calls? *(A call spread with K − ε and K)*
8. Put-call parity: C = 10, P = 7, S = 100, K = 100, r = 0. Is there an arbitrage? How do you trade it?

## 📚 Resources

- *Options, Futures, and Other Derivatives* (John Hull), the standard textbook
- *Option Volatility and Pricing* (Sheldon Natenberg), **the** trader's bible (a must for Optiver/IMC/SIG interviews)
- *Volatility Trading* (Euan Sinclair), vol as an asset class
- *Paul Wilmott Introduces Quantitative Finance*
- *Dynamic Hedging* (Nassim Taleb), hedging in practice

## ✅ Completion Checklist

- [ ] `pytest basics/finance/02_derivatives` → all green
- [ ] Visualizations 1, 2, 3 and 5
- [ ] Derivations 1, 2 and 3 on paper
- [ ] All interview questions answered without notes
