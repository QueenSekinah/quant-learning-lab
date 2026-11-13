# P12 – Capstone: Mini Trading System (C++ Core + Python Research)

| | |
|---|---|
| **Difficulty** | ⭐⭐⭐⭐ (masterpiece) |
| **Duration** | ~6–8 weeks |
| **Languages / tools** | C++20, Python, pybind11, CMake, GitHub Actions, Docker (optional) |
| **Phase** | 4 (after [P03](../P03_order_book_engine/README.md), [P04](../P04_backtester/README.md), [P09](../P09_low_latency_toolkit/README.md), ideally [P10](../P10_itch_feed_handler/README.md)) |
| **Roles** | QR ⭐⭐ · QT ⭐⭐ · QD ⭐⭐⭐ |

## 🎯 Goal

An **end-to-end** mini trading system that ties together everything you have learned:

```
Market data (ITCH replay or simulation)
   → feed handler (C++) → order book (C++)
   → strategy (C++, parameters from Python research)
   → pre-trade risk (C++) → simulated exchange / matching (C++, P03)
   → fills → positions & PnL → logs/metrics
   → analysis & tearsheet (Python)
```

The system can be run reproducibly with a single command, and it is tested, measured and documented.

## 💼 Why It Matters

It answers the question every firm implicitly asks: **"Can you build a system end to end, not just individual functions?"**
It is the project you talk about for 30 minutes in the final round: architecture, trade-offs, bugs, measurements.

## 🧰 Prerequisites

- Projects P03, P04, P09 (required), P10 (recommended), P08 (for a market-making strategy)
- [cpp/08_tooling](../../basics/cpp/08_tooling/README.md): pybind11, CI, sanitizers

## 📋 Milestones

### M1 – Architecture & interfaces
- [ ] `docs/ARCHITECTURE.md`: components, threads, data flow, message formats (binary structs), failure modes. A diagram in Mermaid
- [ ] Configuration (TOML/JSON) for symbols, strategy parameters, risk limits, latency simulation
- [ ] Design review: explain the architecture to another person and collect feedback

### M2 – C++ core
- [ ] Market data replay (ITCH from P10 or synthetic), one order book per symbol
- [ ] A strategy interface (e.g. `on_book_update`, `on_fill`, `on_timer`) and **two** strategies:
      a market maker (from P08) and a signal strategy (parameters from Python, e.g. from P05 or P11)
- [ ] **Pre-trade risk:** maximum position, maximum order size, price band (fat finger), order rate limit, **kill switch**
- [ ] A simulated exchange with latency (orders arrive only after x µs), based on your P03 engine
- [ ] Position and PnL tracking (realized/unrealized)

### M3 – Python integration
- [ ] pybind11: start a backtest from Python, pass parameters, return results as NumPy/pandas
- [ ] Parallel parameter sweeps (multiprocessing), results as a tearsheet ([P04](../P04_backtester/README.md))

### M4 – Observability & quality
- [ ] Asynchronous logging (from [P09](../P09_low_latency_toolkit/README.md)), latency histograms per stage (feed → strategy → risk → order)
- [ ] Tests at every level: unit, integration (a small replay with known results), sanitizer runs
- [ ] CI (GitHub Actions): build, tests, a short replay as a smoke test

### M5 – Presentation
- [ ] README (in English) with an architecture diagram, results, latency numbers and "lessons learned"
- [ ] A short demo (GIF/video, 2–3 min) or a notebook that runs the system and shows the results
- [ ] A 10-minute talk (slides) that you can use in interviews

## ✅ Definition of Done

- `make demo` (or a script) runs the complete system reproducibly
- All tests and sanitizer runs pass, CI is green
- The latency budget per stage is measured and documented
- You can justify every design decision and name an alternative

## 🚀 Extensions

- Several strategies at once with a shared risk limit (portfolio risk)
- A real-time dashboard (Python, reads metrics via shared memory or a socket)
- A paper-trading connection to a public crypto API (testnet!) – **never with real money without a thorough understanding**
- A Docker image for reproducible builds

## ⚠️ Typical Pitfalls

- Starting too big: first one symbol, one strategy, one thread, then extend
- No integration tests with known results
- Adding risk checks "later". They belong in from the start
- Writing the documentation in a rush at the end

## 🗣️ Afterwards, in an Interview You Can …

- design a complete trading system, drawing on your own experience
- talk about trade-offs (latency vs. simplicity, threads vs. a single-threaded event loop, C++ vs. Python)
- explain risk controls and why they matter (Knight Capital 2012 as a cautionary tale)

## 📚 Resources

- All resources from P03, P08, P09, P10
- *Designing Data-Intensive Applications* (Kleppmann) for systems thinking
- The SEC report on the Knight Capital incident (2012), instructive for risk controls and deployment

## 📝 Lessons Learned *(fill in when finished)*

- What was harder than expected?
- Which design decision would I revise?
- Which 3 sentences do I say about this project in an interview?
