# 💻 Coding Interviews & System Design

> For quant developer and SWE roles (HRT, Jump, Citadel Securities, Optiver, IMC, Tower …) this is the most important round;
> for researchers and traders it is at least a mandatory part. Three pillars: **algorithms** (LeetCode style), **language depth**
> (above all C++) and **system design** for trading systems.

---

## 1. Algorithms

The complete roadmap with patterns and problem lists is in [basics/cs/01_dsa](../../basics/cs/01_dsa/README.md).
Goal by application time: **150+ problems**, many of them medium, some hard, and at least 40 in C++.

## 2. C++ Depth Questions

Answer every question out loud in 1–3 minutes. Keywords for self-checking are in the expandable box.

1. What happens during a virtual function call? What does it cost?
   <details><summary>Keywords</summary>vptr → vtable → indirect jump. No inlining, possible cache misses and branch mispredictions.</details>
2. Why does a base class need a virtual destructor?
   <details><summary>Keywords</summary>A delete through a base pointer without a virtual destructor is UB, and the derived class's destructor does not run.</details>
3. The rule of 0/3/5. What is copy-and-swap?
4. What does `std::move` do? What is a moved-from object?
   <details><summary>Keywords</summary>Just a cast to T&&. The object is in a valid but unspecified state.</details>
5. Why should a move constructor be `noexcept`?
   <details><summary>Keywords</summary>Otherwise std::vector copies when it grows, to keep the strong exception guarantee.</details>
6. How is `std::vector` implemented? What happens on `push_back` when the capacity is full? When are iterators invalidated?
7. How is `std::unordered_map` implemented in libstdc++? Why can it be slow?
   <details><summary>Keywords</summary>Buckets with linked nodes (chaining). Every node lives separately on the heap, so there are cache misses. Rehashing costs extra. Alternatives: open addressing (flat maps).</details>
8. `std::map` vs. `std::unordered_map` vs. a sorted `std::vector`: when to use which?
9. What is undefined behavior? Name 5 examples. How do you find it?
10. Stack vs. heap. What does `new` cost?
11. What is RAII? How does it prevent leaks when exceptions are thrown?
12. `unique_ptr` vs. `shared_ptr`: what does `shared_ptr` cost (control block, atomic counters)?
13. What is the difference between `const`, `constexpr` and `consteval`?
14. Templates vs. virtual functions: pros and cons? What is CRTP?
15. What is a data race? What do `memory_order_acquire`/`release` guarantee?
16. How do you implement a lock-free SPSC queue? What is `alignas(64)` for?
17. What is false sharing?
18. What happens when an exception escapes a destructor or a `noexcept` function?
19. What is object slicing?
20. How do lambdas work internally (closure type)? What does `std::function` cost?
21. What is copy elision / RVO? When is it guaranteed?
22. What is a cache line? How does data layout (AoS vs. SoA) affect performance?
23. How would you correctly measure the latency of a function?
24. `struct { char a; double b; char c; }`: how big is it, and why?
    <details><summary>Keywords</summary>Typically 24 bytes because of alignment and padding. Reordered (double first) it is 16 bytes.</details>
25. What is the difference between `static` inside a function, inside a class and at namespace scope?

You will find answers and exercises in [basics/cpp](../../basics/cpp/README.md). Especially rewarding are 03_memory, 04_oop_templates, 06_concurrency and 07_performance.

## 3. Python Depth Questions (for researchers & generalists)

1. How does a `dict` work internally? Why must keys be immutable?
2. What is the GIL? When do threads help, when processes?
3. Generators vs. lists: memory and laziness
4. What happens with `def f(x, acc=[])`?
5. `is` vs. `==`, shallow vs. deep copy
6. Why is NumPy faster than a Python loop?
7. What is a decorator? Write a `@timed` decorator on the whiteboard.
8. How would you speed up a pandas groupby over 10⁹ rows?

## 4. System Design for Trading

More common in final rounds for dev/SWE roles, as a conversation ("How would you build …?"). Structure: **clarify requirements → components
→ data flow → bottlenecks → failure modes → measurement.**

| Exercise | What matters |
|---|---|
| **Limit order book / matching engine** | Data structures (price levels + FIFO queues, an ID → order map), O(1) cancel, memory layout, deterministic matching. See [P03](../../projects/P03_order_book_engine/README.md) |
| **Market data feed handler** | UDP multicast, sequence numbers & gap recovery, binary parsing, normalization, handing off via SPSC queues. See [P10](../../projects/P10_itch_feed_handler/README.md) |
| **Pre-trade risk check** | Position limits, fat-finger checks, kill switch, latency in the nanosecond range, no allocation |
| **Logging on the hot path** | Asynchronous binary logging into a ring buffer, formatting in another thread |
| **Backtesting platform** | Event-driven vs. vectorized, reproducibility, data access, look-ahead protection. See [P04](../../projects/P04_backtester/README.md) |
| **Tick database** | Columnar format, partitioning, compression, query patterns. See [python/09_data](../../basics/python/09_data/README.md) |
| **Rate limiter / throttle** | Token bucket, fairness, clocks |

**Exercise:** for every row of the table, sketch a diagram (paper or Mermaid) and explain it to another person in 10 minutes.

## 5. Live Coding Tips

- **Before coding**, clarify: input sizes, edge cases, expected complexity
- Talk while you type. Silence is the most common mistake.
- First a correct solution, then the optimized one. Say out loud that this is your plan.
- Test with small examples yourself *before* the interviewer asks.
- If you are not sure about a language feature, use the simple version. Readability counts.
- In C++ interviews: `const&` parameters, `reserve`, no raw `new`/`delete`, and name the complexity.
