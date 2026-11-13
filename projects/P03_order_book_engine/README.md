# P03 – Limit Order Book & Matching Engine (C++)

| | |
|---|---|
| **Difficulty** | ⭐⭐⭐ |
| **Duration** | ~4 weeks |
| **Languages / tools** | C++20, CMake, GoogleTest, Google Benchmark, (pybind11) |
| **Phase** | 2 (after [cpp/01–05](../../basics/cpp/README.md) and [finance/01](../../basics/finance/01_microstructure/README.md)) |
| **Roles** | QR ⭐ · QT ⭐⭐ · QD ⭐⭐⭐ |

## 🎯 Goal

A **correct and fast** matching engine with a limit order book: price-time priority, limit, market and IOC orders,
cancel/modify in O(1). Plus a replay infrastructure that processes millions of messages per second, latency histograms
and a documented optimization history.

## 💼 Why It Matters

This is **the** classic project for quant developer applications. It is also a common system design interview question
("Design an order book"). It shows your choice of data structures, memory layout, testing discipline and performance engineering.

## 🧰 Prerequisites

- [cpp/02_stl](../../basics/cpp/02_stl/README.md), [cpp/03_memory](../../basics/cpp/03_memory/README.md), [cpp/04_oop_templates](../../basics/cpp/04_oop_templates/README.md), [cpp/08_tooling](../../basics/cpp/08_tooling/README.md)
- [finance/01_microstructure](../../basics/finance/01_microstructure/README.md): the Python `SimpleOrderBook` serves as the **reference oracle**!

## 📋 Milestones

### M1 – Domain model
- [ ] Types: `OrderId`, `Price` (int64 ticks!), `Quantity`, `Side`, `Order`, events (`Add`, `Cancel`, `Modify`, `Trade`)
- [ ] A clear interface: `OrderBook::add_limit(...)`, `add_market`, `cancel`, `modify` → produce trade events (callback or output vector)

### M2 – Data structures (version 1: correct)
- [ ] Price levels: `std::map<Price, Level>` (bids descending, asks ascending), level = FIFO queue
- [ ] O(1) cancel: a map `OrderId → position` (e.g. an iterator into a `std::list` or an index into a pool)
- [ ] Best bid/ask in O(1)

### M3 – Matching logic
- [ ] Limit orders with partial fills and the remainder resting in the book
- [ ] Market and IOC orders (the remainder is canceled)
- [ ] Modify: reducing the quantity keeps priority, changing the price loses it (as at real exchanges)
- [ ] Optional: self-trade prevention

### M4 – Correctness
- [ ] GoogleTest scenarios (≥ 30 tests): empty book, partial fills across several levels, cancel in the middle of a queue, …
- [ ] **Differential testing:** generate 10⁵ random messages, replay them in your C++ engine *and* in the Python `SimpleOrderBook`
      from [finance/01](../../basics/finance/01_microstructure/README.md) and compare all trades
- [ ] Runs cleanly under ASan/UBSan (Linux/WSL, preset `asan`)

### M5 – Performance (version 2: fast)
- [ ] A replay tool: 10⁷ synthetic messages from a binary file, throughput (msgs/s) and latency per message (p50/p99/p99.9)
- [ ] Optimize and **measure every step**: an object pool instead of `new`, price levels as an array around the mid instead of `std::map`,
      intrusive lists, a flat hash map for IDs, a cache-friendly layout
- [ ] `PERFORMANCE.md` with a table "version → throughput → p99" and an explanation

## ✅ Definition of Done

- The differential test with 10⁵ messages shows no discrepancy
- Throughput ≥ 5M messages/s on your laptop (release build), with a documented latency distribution
- README (in English) with an architecture diagram, design decisions and benchmark results

## 🏗️ Suggested Structure

```
P03_order_book_engine/
├── CMakeLists.txt  CMakePresets.json
├── include/lob/ (types.hpp, order_book.hpp, level.hpp, pool.hpp)
├── src/
├── tests/ (unit/, differential/)
├── bench/ (replay.cpp, gen_messages.py)
└── docs/ (ARCHITECTURE.md, PERFORMANCE.md)
```

## 🚀 Extensions

- Multiple symbols with one book per symbol, snapshot and recovery
- An auction mode (opening auction: the price maximizes the executed volume)
- A pybind11 binding so that [P08](../P08_market_making_sim/README.md) uses your engine as its "exchange"
- Input from real ITCH data ([P10](../P10_itch_feed_handler/README.md))

## ⚠️ Typical Pitfalls

- `double` as the price: equality comparisons become unreliable. Always use integer ticks!
- Storing iterators into a `std::vector` that become invalid when it grows
- Non-deterministic behavior with identical timestamps
- Optimizing before the tests are in place

## 🗣️ Afterwards, in an Interview You Can …

- design an order book on the whiteboard and justify the complexity of every operation
- talk about concrete optimizations with measurements (that impresses HFT firms the most)
- explain differential testing as a strategy for complex systems

## 📚 Resources

- CppCon 2017: Carl Cook, *"When a Microsecond Is an Eternity"*
- CppCon 2024: David Gross, *"When Nanoseconds Matter: Ultrafast Trading Systems in C++"*
- *Trading and Exchanges* (Harris), the chapters on order matching rules
- A classic blog post: "How to Build a Fast Limit Order Book" (WK Selph), easy to find online

## 📝 Lessons Learned *(fill in when finished)*

- What was harder than expected?
- Which optimization helped the most, and which did nothing at all?
- Which 3 sentences do I say about this project in an interview?
