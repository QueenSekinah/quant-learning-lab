# 🏎️ C++ 07 – Performance Engineering

> **Goal:** Understand *why* code is fast or slow (cache, branches, allocation, compiler) and be able to **measure** it.
> At HFT firms it is often about microseconds down to nanoseconds. What is expected is not guru knowledge, but a
> clean mental model of the hardware and measurement discipline.
> **Duration:** ~3 weeks · **Prerequisites:** [04](../04_oop_templates/README.md)–[06](../06_concurrency/README.md), [cs/03_systems](../../cs/03_systems/README.md) · **Phase:** 3
> **Files:** your own benchmarks in `07_performance/bench_*.cpp` (add them to CMake yourself) · ideally under **WSL/Linux** (for `perf`)

---

## 🎯 Learning Objectives

- [ ] The memory hierarchy: registers, L1, L2, L3, RAM, with rough **latency numbers in your head**
- [ ] Cache lines, spatial/temporal locality, prefetching, AoS vs. SoA
- [ ] Branch prediction and branchless code
- [ ] The cost of heap allocation, virtual calls, exceptions, `std::function`, system calls
- [ ] What the optimizer does (`-O0/-O2/-O3`, `-march=native`, inlining, vectorization) and how to see it on Godbolt
- [ ] **Benchmarking correctly**: warm-up, `DoNotOptimize`, statistics, release build, controlling noise
- [ ] Profiling: `perf stat`, `perf record`, flame graphs, cache-miss counters
- [ ] Latency vs. throughput, percentiles (p50/p99/p99.9) instead of means

## 📖 Theory: Numbers Every Programmer Should Know (orders of magnitude)

| Operation | ~Time |
|---|---|
| L1 cache access | ~1 ns |
| Mispredicted branch | ~3–5 ns |
| L2 cache access | ~4 ns |
| L3 cache access | ~10–20 ns |
| Mutex lock/unlock (uncontended) | ~20 ns |
| RAM access | ~60–100 ns |
| `malloc`/`new` (small) | ~20–100 ns |
| System call | ~100 ns – 1 µs |
| Context switch | ~1–5 µs |
| Network round trip within the same data center | ~10–500 µs |

> The exact values depend on the hardware. **Measure them yourself** (exercise 1)!

## 🧪 Exercises

First set up **Google Benchmark** (CMake `FetchContent`, see [08_tooling](../08_tooling/README.md)) or write
your own mini harness with `std::chrono::steady_clock`, warm-up, many repetitions and the median.

| # | Experiment | Insight | ⭐ |
|---|---|---|---|
| 1 | **Cache staircase:** pointer chasing through randomly linked arrays of size 4 KB … 1 GB. Plot ns/access vs. size (log x, Python plot) | The steps are L1, L2, L3 and RAM | ⭐⭐ |
| 2 | **Row-wise vs. column-wise traversal** of an 8192×8192 matrix | Spatial locality | ⭐ |
| 3 | **AoS vs. SoA:** `struct Order {id, price, qty, side, ts}` × 10⁷. Sum only the prices | Data layout beats algorithms | ⭐⭐ |
| 4 | **Branch prediction:** sum of all values > 128 in an array, sorted vs. unsorted. Then branchless | The famous StackOverflow effect | ⭐⭐ |
| 5 | **`std::map` vs. a sorted `std::vector` vs. `unordered_map`** as order book price levels (10–1000 levels, inserts/deletes near the best price) | For small N the vector almost always wins | ⭐⭐⭐ |
| 6 | **Allocation on the hot path:** 10⁷ small objects with `new/delete` vs. an object pool vs. an arena ([03_memory](../03_memory/README.md)) | `malloc` is not free | ⭐⭐ |
| 7 | **Virtual vs. CRTP vs. `std::variant` vs. `std::function`** for 10⁷ calls | Indirection and inlining | ⭐⭐ |
| 8 | **Optimization levels:** one loop with `-O0`, `-O2`, `-O3`, `-O3 -march=native`. Check on Godbolt where SIMD instructions (`vaddpd`, `ymm`) appear | Auto-vectorization | ⭐⭐ |
| 9 | **Latency histogram:** measure one operation 10⁶ times individually with `rdtsc` or `steady_clock` and report p50/p90/p99/p99.9/max. Where do the outliers come from? (Interrupts, page faults, frequency changes) | Tail latency | ⭐⭐⭐ |
| 10 | **`perf` (WSL/Linux):** `perf stat -e cache-misses,branch-misses` for experiments 2–4, plus a flame graph of a program of your choice | Reading a profiler | ⭐⭐ |

Document every experiment in `07_performance/RESULTS.md`: hypothesis, measurement (table/plot), explanation.

## ✍️ Comprehension Questions

1. What is a cache line, and why is it 64 bytes? What does that have to do with `alignas(64)`?
2. Why is a `std::vector<Order*>` often much slower than a `std::vector<Order>`?
3. Why is the mean almost worthless for latency measurements?
4. How do you prevent the compiler from "optimizing away" your benchmark?
5. What do inlining and loop unrolling mean? Why can too much inlining hurt (instruction cache)?
6. Roughly how does branch prediction work? What are `[[likely]]`/`[[unlikely]]`?
7. Name 5 things you avoid on the "hot path" of a trading system. (Allocation, locks, system calls, exceptions, virtual calls in tight loops, logging with formatting …)

## 📚 Resources

- CppCon 2017: Carl Cook, *"When a Microsecond Is an Eternity: High Performance Trading Systems in C++"*. **A must!**
- CppCon 2024: David Gross, *"When Nanoseconds Matter: Ultrafast Trading Systems in C++"*
- CppCon 2014: Mike Acton, *"Data-Oriented Design and C++"*
- [What Every Programmer Should Know About Memory](https://people.freebsd.org/~lstewart/articles/cpumemory.pdf) (Drepper)
- *Optimized C++* (Kurt Guntheroth) and *Performance Analysis and Tuning on Modern CPUs* (Denis Bakhvalov, free)
- [quick-bench.com](https://quick-bench.com/) and [godbolt.org](https://godbolt.org/)
- [Agner Fog: Optimization manuals](https://www.agner.org/optimize/)

## ✅ Completion Checklist

- [ ] At least 7 of the 10 experiments documented in `RESULTS.md`
- [ ] You can roughly reproduce the latency table above from memory
- [ ] Carl Cook's talk watched and 5 key messages noted
- [ ] Comprehension questions answered
