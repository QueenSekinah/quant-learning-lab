# P09 – Low-Latency Toolkit (C++)

| | |
|---|---|
| **Difficulty** | ⭐⭐⭐ |
| **Duration** | ~3–4 weeks |
| **Languages / tools** | C++20, Google Benchmark, `perf` (Linux/WSL), Python for plots |
| **Phase** | 3 (after [cpp/06](../../basics/cpp/06_concurrency/README.md), [cpp/07](../../basics/cpp/07_performance/README.md), [cs/03](../../basics/cs/03_systems/README.md)) |
| **Roles** | QT ⭐ · QD ⭐⭐⭐ |

## 🎯 Goal

A small library with the building blocks of latency-critical systems (queues, allocators, containers, logging, timing), each
**measured** against the standard alternative, plus a collection of reproducible hardware experiments. The result is a benchmark report
that shows you *understand* performance rather than just claim it.

## 💼 Why It Matters

HFT firms (HRT, Jump, Citadel Securities, Optiver, Tower) specifically ask about cache effects, lock-free programming and
measurement methodology. A project with clean measurements and explanations is a strong signal and gives you material for every system design conversation.

## 🧰 Prerequisites

- [cpp/06_concurrency](../../basics/cpp/06_concurrency/README.md) (SPSC queue, spinlock), [cpp/07_performance](../../basics/cpp/07_performance/README.md)
- [cs/03_systems](../../basics/cs/03_systems/README.md); **Linux/WSL** for `perf` and thread pinning

## 📋 Milestones

### M1 – Measurement infrastructure
- [ ] Google Benchmark via CMake `FetchContent`
- [ ] Your own **latency recorder**: TSC or `steady_clock` timestamps, an HDR-style histogram, output of p50/p90/p99/p99.9/max as CSV
- [ ] A Python script that turns the CSVs into plots (CDF and histogram, log x)

### M2 – Queues
- [ ] An optimized SPSC ring buffer: cache-line padding, **cached indices** (the producer caches head, the consumer caches tail)
- [ ] Comparison: `ThreadSafeQueue` (mutex + CV), your SPSC v1 (from cpp/06), SPSC v2. Throughput and round-trip latency
- [ ] With and without thread pinning, busy-spin vs. yield vs. blocking

### M3 – Memory
- [ ] An object pool (free list, O(1)) and an arena for messages
- [ ] Comparison with `new/delete` and `std::make_unique` on the hot path: the latency distribution, not just the mean

### M4 – Containers
- [ ] A flat hash map with open addressing for `OrderId → Order*` vs. `std::unordered_map`
- [ ] Price levels: a sorted `std::vector` vs. `std::map` vs. an array around the mid, for typical order book access patterns

### M5 – Experiments & report
- [ ] False sharing (padded vs. not), branch prediction (sorted vs. unsorted, branchless), AoS vs. SoA
- [ ] An asynchronous logger: the hot path writes binary records into an SPSC queue, a background thread formats them
- [ ] `RESULTS.md`: per experiment the hypothesis, setup (CPU, compiler, flags), measurement, chart and explanation

## ✅ Definition of Done

- Every component has unit tests (also under TSan/ASan) **and** a benchmark against the standard alternative
- `RESULTS.md` with ≥ 8 documented experiments and charts
- README (in English) with the 3 most important insights

## 🚀 Extensions

- An MPSC queue (multiple producers, CAS), a seqlock for market data snapshots
- Measure huge pages and pre-faulting
- Research and summarize kernel bypass concepts (DPDK, OpenOnload)
- Compare gcc vs. clang, `-O2` vs. `-O3 -march=native`, PGO (profile-guided optimization)

## ⚠️ Typical Pitfalls

- Reporting means instead of percentiles
- Benchmarks that the compiler optimizes away (`benchmark::DoNotOptimize`!)
- Measuring on a laptop in power-saving mode or with turbo-boost fluctuations without saying so
- Lock-free code without a ThreadSanitizer check

## 🗣️ Afterwards, in an Interview You Can …

- explain why your SPSC queue is faster, at the level of cache lines and memory ordering
- talk about tail latency and measurement methodology
- back up typical low-latency techniques with your own measurements

## 📚 Resources

- CppCon 2017: Carl Cook; CppCon 2024: David Gross (see [cpp/07](../../basics/cpp/07_performance/README.md))
- Erik Rigtorp: blog posts and code on SPSC queues and low-latency tuning (rigtorp.se)
- *Performance Analysis and Tuning on Modern CPUs* (Denis Bakhvalov, free)
- [Mechanical Sympathy](https://mechanical-sympathy.blogspot.com/) (Martin Thompson)

## 📝 Lessons Learned *(fill in when finished)*

- What was harder than expected?
- Which measurement surprised you the most?
- Which 3 sentences do I say about this project in an interview?
