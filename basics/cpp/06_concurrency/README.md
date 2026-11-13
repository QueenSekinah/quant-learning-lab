# 🧵 C++ 06 – Concurrency

> **Goal:** Write correct and fast concurrent programs. That includes threads, mutexes, condition variables,
> atomics with memory ordering and **lock-free queues**. In HFT systems, the feed handler, the strategy and the order gateway run
> on their own cores and talk to each other through exactly such queues.
> **Duration:** ~3 weeks · **Prerequisites:** [05_modern](../05_modern/README.md), [cs/03_systems](../../cs/03_systems/README.md) · **Phase:** 3
> **Files:** [`ex_concurrency.hpp`](ex_concurrency.hpp) · [`test_concurrency.cpp`](test_concurrency.cpp)

```powershell
cmake --build --preset debug; build/debug/test_concurrency.exe
```

> 💡 Data races are often invisible, and tests are only weak evidence. Run your result under **WSL/Linux with
> ThreadSanitizer** (`-fsanitize=thread`, see [08_tooling](../08_tooling/README.md)). You are only done when TSan reports nothing.

---

## 🎯 Learning Objectives

- [ ] `std::thread`, `join`/`detach`, `std::jthread` (C++20) and stop tokens
- [ ] Data race vs. race condition, and why a data race is **undefined behavior**
- [ ] `std::mutex`, `lock_guard`, `unique_lock`, `scoped_lock` (several mutexes without deadlock)
- [ ] Using `std::condition_variable` correctly (predicate, spurious wakeups, lost wakeups)
- [ ] `std::atomic`, `fetch_add`, `compare_exchange`, **memory ordering** (`relaxed`, `acquire`, `release`, `seq_cst`)
- [ ] A lock-free SPSC queue, false sharing and `alignas(64)`
- [ ] `std::future`, `std::promise`, `std::packaged_task`, `std::async`
- [ ] Thread pools and work queues

## 📖 Theory Overview

| Topic | Key idea |
|---|---|
| Data race | Two threads access the same memory location without synchronization, and at least one of them writes. That is **UB**, not just a wrong result |
| Mutex | Mutual exclusion. Uncontended it costs ~20 ns, contended it costs microseconds (context switches!) |
| Condition variable | Sleep until a condition holds. **Always** wait with a predicate: `cv.wait(lock, [&]{ return ready; })` |
| Atomics | Indivisible operations without a lock. Careful: atomics are expensive under contention too, because cache lines bounce between cores |
| acquire/release | A writer writes data and publishes it with `store(release)`. A reader that sees the value via `load(acquire)` also sees the data |
| False sharing | Two variables on the same 64-byte cache line, two cores write to them, and the line ping-pongs back and forth. That costs a lot of time |
| Deadlock | Two threads wait for each other in a cycle. Remedies: a fixed lock order or `std::scoped_lock` |
| SPSC | Exactly one producer and one consumer. Then two atomics without CAS are enough – extremely fast |

## 🧪 Coding Exercises (with tests) → `ex_concurrency.hpp`

| # | Class / function | Topic | ⭐ |
|---|---|---|---|
| 1 | `ThreadSafeQueue<T>` | Mutex + condition variable, shutdown via `close()` | ⭐⭐ |
| 2 | `parallel_sum` | Splitting work, combining results without a data race | ⭐ |
| 3 | `count_with_mutex`, `count_with_atomic` | Comparing kinds of synchronization | ⭐ |
| 4 | `Spinlock` | `atomic_flag`, acquire/release, the Lockable concept | ⭐⭐ |
| 5 | `SpscQueue<T, N>` | **Lock-free**, memory ordering, cache-line alignment | ⭐⭐⭐ |
| 6 | `ThreadPool` | Futures, `packaged_task`, clean shutdown | ⭐⭐⭐ |
| 7 | `parallel_pi` | `std::async`, reproducible parallel randomness | ⭐⭐ |

## 🎯 Bonus Exercises

1. **Making a race visible** ⭐ – Increment a *plain* `long long` from 4 threads, 10⁶ times each. How large is the result,
   and why does it fluctuate? What happens with `-O2`? Then try it with TSan under WSL/Linux.
2. **Mutex vs. atomic vs. local** ⭐⭐ – Measure exercise 3 in a release build with 1, 2, 4 and 8 threads. A third variant
   counts locally per thread and adds up only at the end. Explain the numbers.
3. **False sharing** ⭐⭐ – `struct { std::atomic<long> a; std::atomic<long> b; }` vs. a version with `alignas(64)`.
   Two threads each increment one counter. Measure the difference.
4. **SPSC latency** ⭐⭐⭐ – Measure round-trip latencies (ping-pong over two SPSC queues) in nanoseconds and report the
   median, p99 and p99.9. Compare with `ThreadSafeQueue`. Thread pinning (`SetThreadAffinityMask` / `pthread_setaffinity_np`)
   is part of it.
5. **Dining philosophers** ⭐⭐ – Create a deadlock and fix it with `std::scoped_lock`.
6. **`std::jthread` + `stop_token`** ⭐ – Rebuild the thread pool so that it uses `std::jthread`.

## ✍️ Comprehension Questions

1. What is the difference between a data race and a race condition? Give an example of each.
2. Why do you have to pass a predicate to `condition_variable::wait`?
3. Explain acquire/release using the SPSC queue: what does `store(release)` + `load(acquire)` guarantee?
4. When is `memory_order_relaxed` correct? (Counters that are only read at the end)
5. Why is a user-space spinlock sometimes faster than a mutex, and when is it a bad idea?
6. What is false sharing, and how do you detect it?
7. Why is `volatile` **not** enough for thread synchronization in C++?
8. Lock-free vs. wait-free: what is the difference?

## 📚 Resources

- *C++ Concurrency in Action* (Anthony Williams, 2nd ed.), **the** book on the subject
- CppCon 2017: Fedor Pikus, *"C++ atomics, from basic to advanced. What do they really do?"*
- CppCon 2014: Herb Sutter, *"Lock-Free Programming (or, Juggling Razor Blades)"*
- [Preshing on Programming](https://preshing.com/archives/): excellent articles on memory ordering
- [cppreference: std::memory_order](https://en.cppreference.com/w/cpp/atomic/memory_order)

## ✅ Completion Checklist

- [ ] `test_concurrency` → 10 passed
- [ ] Clean under WSL/Linux with `-fsanitize=thread`
- [ ] Bonus 2 and 3 with measurements
- [ ] Comprehension questions answered
