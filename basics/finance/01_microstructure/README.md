# 🏛️ Finance 01 – Markets & Market Microstructure

> **Goal:** Understand how exchanges *really* work: order books, matching, spreads, liquidity, market makers,
> adverse selection and market impact. This is the day-to-day business of Citadel Securities, Jane Street, Optiver, IMC, HRT & co.
> In interviews you are expected to explain **how a market maker makes money and what makes it lose money.**
> **Duration:** ~2–3 weeks · **Prerequisites:** [python/02_advanced](../../python/02_advanced/README.md) · **Phase:** 1
> **Files:** [`ex_microstructure.py`](ex_microstructure.py) · [`test_ex_microstructure.py`](test_ex_microstructure.py)

```powershell
pytest basics/finance/01_microstructure
```

---

## 🎯 Learning Objectives

- [ ] Asset classes and trading venues: exchanges, MTFs, dark pools, OTC, internalizers
- [ ] Order types: market, limit, IOC, FOK, stop, iceberg, post-only
- [ ] The **limit order book**: bid/ask, spread, depth, price-time vs. pro-rata priority, queue position
- [ ] Fair prices: mid, **microprice**, VWAP
- [ ] **Market makers:** earning the spread, inventory risk, **adverse selection** (Glosten-Milgrom), maker-taker fees
- [ ] Market impact (square-root law, Kyle's λ), execution algorithms (TWAP, VWAP, POV, implementation shortfall)
- [ ] Market structure US vs. EU: NBBO/Reg NMS, payment for order flow, MiFID II, best execution
- [ ] Auctions (open/close), volatility interruptions, tick-size regimes
- [ ] ETFs: creation/redemption and the arbitrage that keeps the ETF price at its NAV

## 📖 Theory Overview

| Term | Explanation |
|---|---|
| Spread | Ask − bid. For the taker it is a cost, for the maker revenue |
| Microprice | (bid · q_ask + ask · q_bid)/(q_bid + q_ask), a better estimate of the "fair" price than the mid |
| Adverse selection | Whoever trades against you often knows more (*informed flow*). The spread has to cover these losses |
| Inventory risk | The market maker holds unwanted positions. It shifts its quotes to work them off (*skewing*) |
| Queue position | Under price-time priority, whoever arrived first is filled first. An early position is worth money – one reason for latency races |
| Maker-taker | Providing liquidity earns a rebate, taking liquidity costs a fee |
| PFOF | Brokers route retail orders to wholesalers (e.g. Citadel Securities) in exchange for payment. Retail flow is not very "toxic" |
| Square-root law | The impact of a large order grows with √(Q/ADV), not linearly |
| Implementation shortfall | The gap between the decision price and the achieved average price, including opportunity costs |

## 🧪 Coding Exercises (with tests) → `ex_microstructure.py`

| # | Function(s) | ⭐ |
|---|---|---|
| 1 | `mid_price`, `spread_bps` | ⭐ |
| 2 | `microprice`, `order_book_imbalance` | ⭐⭐ |
| 3 | `walk_the_book`, `slippage_bps` | ⭐⭐ |
| 4 | `effective_spread_bps`, `tick_rule`, `round_to_tick` | ⭐ |
| 5 | `SimpleOrderBook` (price-time priority, partial fills, cancel) | ⭐⭐⭐ |
| 6 | `square_root_impact`, `vwap_schedule`, `kyle_lambda` | ⭐⭐ |

## 📊 Visualization Exercises → `plots.py`

1. **Depth chart** ⭐ – Cumulative bid and ask quantities vs. price (steps, left and right of the mid). Mark the spread and the mid.
2. **Mid vs. microprice** ⭐⭐ – Simulate an order book with random arrivals (Poisson, see [math/05](../../math/05_stochastic_processes/README.md)) in your `SimpleOrderBook`.
   Plot the mid and the microprice over time. Which one predicts the next mid better? (Correlation with the future mid change)
3. **Impact curve** ⭐ – Slippage (bps) vs. order size for a synthetic book, plus the √ fit.
4. **Intraday patterns** ⭐⭐ – Simulate (or load) per-minute volume and spread over a trading day. Volume is U-shaped (open/close),
   the spread is largest in the morning. Draw both in two stacked panels.
5. **Market maker PnL decomposed** ⭐⭐⭐ – A naive market maker quotes symmetrically around the mid. Some counterparties are "informed" (they know the next
   mid move). Decompose the cumulative PnL into spread revenue and adverse-selection loss. From which share of informed traders on does it lose money?
   This continues in [P08](../../../projects/P08_market_making_sim/README.md).

## ✍️ Comprehension Questions

1. How does a market maker make money? Name its three biggest risks.
2. Why do spreads widen when volatility rises? And why shortly before news?
3. What is adverse selection? Explain the Glosten-Milgrom model in 4 sentences.
4. Why do wholesalers like Citadel Securities pay for retail order flow? Who benefits, who loses?
5. What is the difference between price-time and pro-rata matching? Which behavior does each encourage?
6. Why does the tick size matter? What happens with very small ticks (queue jumping)?
7. How does an opening auction work, and why is so much volume traded there?
8. A large fund wants to buy 5 % of the daily volume. How would you execute the order, and why?
9. How does an ETF's price stay close to the value of its constituents?

## 📚 Resources

- *Trading and Exchanges* (Larry Harris), **the** bible of market structure (parts I–III)
- *Algorithmic and High-Frequency Trading* (Cartea, Jaimungal, Penalva), ch. 1–4 (more mathematical)
- *Trades, Quotes and Prices* (Bouchaud, Bonart, Donier, Gould), empirical microstructure
- *Market Microstructure in Practice* (Lehalle & Laruelle), a European perspective
- *Flash Boys* (Michael Lewis), entertaining, but **read it critically** (one-sided!)
- [Matt Levine, "Money Stuff"](https://www.bloomberg.com/account/newsletters/money-stuff) (newsletter): market structure with humor, every day
- Jane Street's *Signals and Threads* podcast, episodes on market making and exchange structure

## ✅ Completion Checklist

- [ ] `pytest basics/finance/01_microstructure` → all green
- [ ] Visualizations 1, 2 and 5
- [ ] All comprehension questions answered fluently (about 2 minutes per question)
- [ ] Harris part I read
