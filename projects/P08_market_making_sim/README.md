# P08 – Market-Making Simulator

| | |
|---|---|
| **Difficulty** | ⭐⭐⭐ |
| **Duration** | ~3–4 weeks |
| **Languages / tools** | Python (NumPy, optionally Numba), optionally your C++ engine from P03 as the "exchange" |
| **Phase** | 3 (after [finance/01](../../basics/finance/01_microstructure/README.md), [math/05](../../basics/math/05_stochastic_processes/README.md), [interview/04](../../interview/04_market_making/README.md)) |
| **Roles** | QR ⭐⭐ · QT ⭐⭐⭐ · QD ⭐⭐ |

## 🎯 Goal

A simulator in which market-making strategies compete against stochastic order flow, including **informed traders**. You
implement the Avellaneda-Stoikov model, decompose the PnL into its sources and find out when market making pays off.

## 💼 Why It Matters

Market making is the core business of Citadel Securities, Optiver, IMC, Jane Street, Flow Traders and Virtu. If you understand how
spread, inventory risk and adverse selection interact, you speak the firm's language in a trader interview.

## 🧰 Prerequisites

- [finance/01_microstructure](../../basics/finance/01_microstructure/README.md) (`SimpleOrderBook`, adverse selection)
- [math/05_stochastic_processes](../../basics/math/05_stochastic_processes/README.md) (Poisson, BM, OU)
- [interview/04_market_making](../../interview/04_market_making/README.md)

## 📋 Milestones

### M1 – Market model
- [ ] The fair price S_t as an arithmetic BM (optionally with jumps)
- [ ] Market order arrivals as a Poisson process. The fill probability of a quote at distance δ from the mid is λ(δ) = A e^{−kδ}
- [ ] A time grid (e.g. 1 s over one trading day), fixed seeds, parameters in a config

### M2 – Strategies
- [ ] A symmetric fixed spread
- [ ] Inventory skew: shift the quotes linearly with the inventory
- [ ] **Avellaneda-Stoikov (2008):** reservation price r = S − qγσ²(T − t) and the optimal spread
      δ_a + δ_b = γσ²(T − t) + (2/γ) ln(1 + γ/k)
- [ ] Inventory limits and flattening at the end of the day

### M3 – Adverse selection
- [ ] A fraction π of the traders is **informed**: they know the price Δt seconds ahead and only trade when it pays off
- [ ] Measure **markouts**: the PnL of a fill after 1 s, 10 s and 60 s. Plot the curve
- [ ] Find the optimal spread as a function of π

### M4 – Analysis
- [ ] PnL decomposition: spread capture + inventory PnL + adverse selection (via markouts)
- [ ] Parameter sweeps (γ, spread width, π) as heatmaps of Sharpe and inventory variance
- [ ] Charts: quotes vs. mid over time, the inventory path, the PnL distribution over 1000 simulated days

### M5 – Report
- [ ] A 3–4-page report: model, results, the model's limitations, the link to reality (queue position, fees, latency)

## ✅ Definition of Done

- Three strategies compared fairly over ≥ 1000 simulated days, with confidence intervals
- A clean PnL decomposition that adds up to the total PnL
- README (in English) with key takeaways and charts

## 🚀 Extensions

- Your C++ matching engine ([P03](../P03_order_book_engine/README.md)) as the exchange: real queue position, limit-order competition from other agents
- A multi-agent simulation: several competing market makers. What happens to the spread?
- Maker-taker fees and rebates, tick-size effects
- Reinforcement learning as a strategy (evaluate carefully!)

## ⚠️ Typical Pitfalls

- Simulating fills without adverse selection: market making then always looks profitable
- Ignoring inventory risk just because the mean PnL looks good
- Too few simulated days: the results are noise

## 🗣️ Afterwards, in an Interview You Can …

- explain a market maker's business model quantitatively
- derive Avellaneda-Stoikov or explain it intuitively (reservation price, spread)
- talk about markouts and toxic flow

## 📚 Resources

- Avellaneda & Stoikov (2008): *"High-frequency trading in a limit order book"*
- Guéant, Lehalle & Fernandez-Tapia (2013): *"Dealing with the inventory risk"*
- *Algorithmic and High-Frequency Trading* (Cartea, Jaimungal, Penalva), ch. 10
- Glosten & Milgrom (1985)

## 📝 Lessons Learned *(fill in when finished)*

- What was harder than expected?
- Which parameter had the biggest influence?
- Which 3 sentences do I say about this project in an interview?
