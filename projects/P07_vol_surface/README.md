# P07 – Implied Volatility Surface

| | |
|---|---|
| **Difficulty** | ⭐⭐⭐ |
| **Duration** | ~3 weeks |
| **Languages / tools** | Python (NumPy, scipy.optimize, matplotlib 3D), optionally C++ for a fast IV solver |
| **Phase** | 3 (after [finance/02](../../basics/finance/02_derivatives/README.md), [math/06](../../basics/math/06_numerical_methods/README.md)) |
| **Roles** | QR ⭐⭐ · QT ⭐⭐⭐ · QD ⭐ |

## 🎯 Goal

Build an **implied volatility surface** from real option chains: clean the data, infer the forward and the discount factor implicitly from
put-call parity, compute IVs robustly, plot the smile and the term structure, fit a parametric model (SVI) and check it for
arbitrage.

## 💼 Why It Matters

Options market makers (Optiver, IMC, SIG, Citadel Securities) live off the vol surface: it is their "fair value". Once you have
built one yourself, you understand smile, skew and term structure intuitively and can talk about them knowledgeably in an interview.

## 🧰 Prerequisites

- [finance/02_derivatives](../../basics/finance/02_derivatives/README.md): Black-Scholes, Greeks, `implied_vol`
- [math/06_numerical_methods](../../basics/math/06_numerical_methods/README.md): root finding, interpolation
- Optionally [P02](../P02_monte_carlo_pricer/README.md) for comparisons

## 📋 Milestones

### M1 – Data
- [ ] An option chain snapshot (e.g. SPY or a large stock) with bid/ask, strike, expiry. Source e.g. `yfinance` (delayed and unofficial – store the snapshot locally!)
- [ ] Cleaning: remove zero bids, overly wide spreads, missing volumes, options close to expiry (< 7 days)
- [ ] Mid prices, moneyness (K/F or log(K/F)), time to expiry in years

### M2 – Forward & IV
- [ ] Per expiry: the forward F and the discount factor from put-call parity, via the regression C − P = DF·(F − K) across strikes
- [ ] IV per option with your robust solver. Use only OTM options (why?)
- [ ] A quality plot: IV from calls vs. IV from puts at the same strike

### M3 – Smile & surface
- [ ] A smile per expiry (IV vs. log-moneyness), the term structure of ATM vol
- [ ] A 3D surface and a heatmap (time to expiry × moneyness)
- [ ] Describe your observations: skew direction, flattening with maturity, event expiries (earnings)

### M4 – Parametric fit
- [ ] **Raw SVI** per expiry: w(k) = a + b(ρ(k − m) + √((k − m)² + σ²)) with total variance w = σ²_IV · T, fitted with `scipy.optimize`
- [ ] A weighted fit (e.g. by vega or bid-ask width), residuals in vol points
- [ ] Arbitrage checks: calendar (w increases with T) and butterfly (density ≥ 0 via the second derivative of the call price with respect to K)

### M5 – Application
- [ ] Price an option with a strike/expiry *between* the grid points via the surface, compared with flat vol
- [ ] Plot the risk-neutral density implied by the surface (Breeden-Litzenberger)
- [ ] Discussion: sticky strike vs. sticky delta. What happens to the surface when the spot falls?

## ✅ Definition of Done

- A reproducible pipeline from the snapshot to the fitted surface
- An SVI fit with documented error statistics and arbitrage checks
- README (in English) with smile, term structure and density charts

## 🚀 Extensions

- Fit the SABR model and compare it with SVI
- Estimate local volatility (Dupire) from the surface
- A fast vectorized IV solver in C++ (pybind11) for 10⁶ options, e.g. with Jäckel's method ("Let's Be Rational")
- Daily snapshots: how does the skew move with the market?

## ⚠️ Typical Pitfalls

- IV from ITM options with wide spreads: noisy and unreliable
- Ignoring dividends and interest rates – which is why you estimate the forward implicitly
- Interpolating in IV instead of in total variance (creates calendar arbitrage)
- Time zones and the time of day of the snapshot (compute the time to expiry in years precisely)

## 🗣️ Afterwards, in an Interview You Can …

- explain smile/skew and their causes knowledgeably
- apply put-call parity in practice (forward estimation)
- talk about the absence of arbitrage in a surface

## 📚 Resources

- *The Volatility Surface* (Jim Gatheral), **the** reference (ch. 1–3, SVI)
- Gatheral & Jacquier (2014): *"Arbitrage-free SVI volatility surfaces"*
- *Option Volatility and Pricing* (Natenberg)
- Breeden & Litzenberger (1978): the risk-neutral density from option prices

## 📝 Lessons Learned *(fill in when finished)*

- What was harder than expected?
- What "polluted" the data the most?
- Which 3 sentences do I say about this project in an interview?
