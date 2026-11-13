# 📦 C++ 02 – Standard Template Library

> **Goal:** Choose the right container and the right algorithm for every problem and have the
> complexities in your head. C++ interviews (HRT, Jump, Citadel Securities, Optiver …) expect exactly this.
> **Duration:** ~2 weeks · **Prerequisites:** [01_basics](../01_basics/README.md) · **Phase:** 1
> **Files:** [`ex_stl.hpp`](ex_stl.hpp) · [`test_stl.cpp`](test_stl.cpp)

```powershell
cmake --build --preset debug; build/debug/test_stl.exe
```

---

## 🎯 Learning Objectives

- [ ] Sequence containers: `vector`, `deque`, `array`, `list`. When is `vector` right (almost always)?
- [ ] Associative containers: `map`/`set` (red-black tree, O(log n)) vs. `unordered_map`/`unordered_set` (hash, O(1) on average)
- [ ] Adapters: `stack`, `queue`, `priority_queue`
- [ ] Iterators and iterator invalidation (e.g. `push_back` can invalidate all iterators of a `vector`!)
- [ ] `<algorithm>`: `sort`, `partial_sort`, `nth_element`, `lower_bound`, `find_if`, `copy_if`, `transform`, `merge`, `unique`
- [ ] `<numeric>`: `accumulate`, `transform_reduce`, `iota`, `partial_sum`
- [ ] Lambdas and captures (`[=]`, `[&]`, `[x]`, `mutable`)
- [ ] `std::optional`, `std::pair`, structured bindings

## 📖 Theory Overview

| Container | Access | Insert | Memory | Typical use |
|---|---|---|---|---|
| `vector` | O(1) | O(1)* at the back | contiguous → cache-friendly | The default choice |
| `deque` | O(1) | O(1) front/back | blocks | Sliding windows |
| `map` | O(log n) | O(log n) | nodes (pointers!) | Sorted keys, order book price levels (naive) |
| `unordered_map` | O(1) avg | O(1) avg | buckets + nodes | Lookup by ID (order ID → order) |
| `priority_queue` | top O(1) | O(log n) | a `vector` as a heap | Top-k, event scheduling |

> **Rule of thumb from practice:** a `std::vector` with linear search often beats `std::map` up to a few
> hundred elements, thanks to cache locality. You will measure this in [07_performance](../07_performance/README.md).

| Algorithm | Complexity | Remark |
|---|---|---|
| `sort` | O(n log n) | introsort, **not stable**. For stable sorting there is `stable_sort` |
| `nth_element` | O(n) avg | Median and k-th element |
| `partial_sort` | O(n log k) | Sorted top-k |
| `lower_bound` | O(log n) | Only on sorted ranges |

## 🧪 Coding Exercises (with tests) → `ex_stl.hpp`

| # | Function | STL tool | ⭐ |
|---|---|---|---|
| 1 | `unique_sorted` | `sort` + `unique` + `erase` | ⭐ |
| 2 | `word_count` | `map`, `<cctype>` (the unsigned char trap!) | ⭐⭐ |
| 3 | `top_k_words` | `partial_sort` with a lambda comparator | ⭐⭐ |
| 4 | `moving_average` | `accumulate`, running sum | ⭐ |
| 5 | `kth_largest` | `nth_element`, `std::greater<>` | ⭐⭐ |
| 6 | `merge_sorted` | `merge`, `back_inserter` | ⭐ |
| 7 | `vwap` | `accumulate` / `transform_reduce` | ⭐ |
| 8 | `filter_by_symbol` | `copy_if`, lambda capture | ⭐ |
| 9 | `first_above` | `find_if`, `optional`, `distance` | ⭐ |
| 10 | `two_sum` | `unordered_map` – O(n) instead of O(n²), with a runtime test | ⭐⭐ |
| 11 | `net_positions` | `map`, `std::erase_if` (C++20) | ⭐ |
| 12 | `RunningMedian` | two `priority_queue`s | ⭐⭐⭐ |
| 13 | `sliding_window_max` | `deque` as a monotonic queue | ⭐⭐⭐ |
| 14 | `join` | Strings | ⭐ |
| 15 | `group_anagrams` | `map` from key → group | ⭐⭐ |

## 🎯 Bonus Exercises

1. **Provoke iterator invalidation** ⭐⭐ – Store `auto it = v.begin()` and then call `v.push_back` until the
   capacity grows. Then read `*it`. Under WSL/Linux with `-fsanitize=address` you see the error immediately (preset `asan`).
2. **A custom comparator for `std::map`** ⭐⭐ – `std::map<double, int, std::greater<>>` as the bid side of an order book
   (highest price first). Iterate over the best 5 levels.
3. **Benchmark** ⭐⭐ – Search in a `vector` (linear), a `vector` (sorted + `lower_bound`), a `map` and an `unordered_map` with
   n = 8, 64, 512, 4096 elements. Where are the crossover points?
4. **LeetCode in C++** ⭐⭐ – Solve 10 problems from [cs/01_dsa](../../cs/01_dsa/README.md) in C++ as well.

## ✍️ Comprehension Questions

1. How does a `std::vector` grow, and why is `push_back` *amortized* O(1)? What is `reserve` for?
2. When do iterators of a `vector`, a `deque` and a `map` become invalid?
3. `map` vs. `unordered_map`: name two reasons to choose `map` even though it is slower.
4. What is the difference between `[=]` and `[&]` in a lambda? When does `[&]` lead to a dangling-reference bug?
5. Why does `std::isalnum` need an `unsigned char`?
6. How is an `unordered_map` implemented in libstdc++ (chaining)? What happens with many collisions?
7. Explain why `sliding_window_max` is O(n), even though it has an inner `while` loop.

## 📚 Resources

- *Effective STL* (Scott Meyers), older, but the concepts still apply
- [cppreference: Algorithms library](https://en.cppreference.com/w/cpp/algorithm)
- CppCon 2018: Jonathan Boccara, *"105 STL Algorithms in Less Than an Hour"*
- CppCon 2014: Chandler Carruth, *"Efficiency with Algorithms, Performance with Data Structures"*

## ✅ Completion Checklist

- [ ] `test_stl` → 17 passed
- [ ] Bonus 3 (benchmark) with a results table in your notes
- [ ] Comprehension questions answered
