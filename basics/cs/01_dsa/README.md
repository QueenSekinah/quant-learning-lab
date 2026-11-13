# 🌳 CS 01 – Data Structures & Algorithms

> **Goal:** Pass coding interviews with confidence. Every quant firm tests DSA (online assessment + live coding). On top of that comes
> understanding *how* data structures work internally. That is the foundation for fast order books and feed handlers.
> **Duration:** ~4 weeks intensively, then ongoing (LeetCode routine) · **Prerequisites:** [python/01_core](../../python/01_core/README.md) · **Phase:** 1–2
> **Files:** [`ex_dsa.py`](ex_dsa.py) · [`test_ex_dsa.py`](test_ex_dsa.py) · LeetCode solutions in `leetcode/` (Python **and** C++)

```powershell
pytest basics/cs/01_dsa
```

---

## 🎯 Learning Objectives

- [ ] Big-O notation with confidence: time **and** space, amortized, expected vs. worst case
- [ ] Know data structures *from the inside*: array, hash map, heap, tree, trie, union-find, Fenwick tree
- [ ] Recognize the ~15 standard patterns (see below)
- [ ] Graphs: BFS/DFS, Dijkstra, Bellman-Ford, topological sort
- [ ] Dynamic programming: find the state, the transition and the base case
- [ ] **Think out loud** in the interview: name the brute force, then optimize, check edge cases, state the complexity

## 🧪 Coding Exercises (with tests) → `ex_dsa.py`: everything from scratch

| # | Exercise | Where in trading systems? | ⭐ |
|---|---|---|---|
| 1 | `DynamicArray` | Understand `std::vector` and `list` | ⭐⭐ |
| 2 | `HashMap` (open addressing) | Order ID → order (low-latency hash maps are often built exactly like this) | ⭐⭐⭐ |
| 3 | `MinHeap` (+ O(n) heapify) | Event queues, top-k, schedules | ⭐⭐ |
| 4 | `LRUCache` | Caches for reference data | ⭐⭐⭐ |
| 5 | `Trie` | Symbol search / autocompletion | ⭐⭐ |
| 6 | `UnionFind` | Clusters of correlated assets | ⭐⭐ |
| 7 | `FenwickTree` | Cumulative volume across price levels in O(log n) | ⭐⭐⭐ |
| 8 | `dijkstra` | Order routing, network latencies | ⭐⭐ |
| 9 | `topological_sort` | Dependencies in data pipelines | ⭐⭐ |
| 10 | `find_arbitrage` | **Currency arbitrage** via Bellman-Ford on −log(rate), an interview classic | ⭐⭐⭐ |
| 11 | `merge_sort`, `count_inversions` | Kendall's τ rank correlation | ⭐⭐ |
| 12 | `quickselect` | Median/quantiles in O(n) | ⭐⭐ |
| 13 | `max_profit_k`, `edit_distance` | DP classics | ⭐⭐⭐ |
| 14 | `first_true` | Binary search "on the answer" | ⭐⭐ |

## 🧭 The Patterns and Matching LeetCode Problems

Solve at least 3 problems per pattern, first in Python, and the marked ones (🔁) in C++ as well. Store the solutions under
`leetcode/<number>_<name>.py` or `.cpp`. Comment on the idea, the complexity and the edge cases.

| Pattern | Problems (LeetCode no.) |
|---|---|
| Hashing | 1 Two Sum 🔁 · 49 Group Anagrams · 128 Longest Consecutive Sequence · 347 Top K Frequent Elements |
| Two pointers | 15 3Sum · 11 Container With Most Water · 42 Trapping Rain Water 🔁 |
| Sliding window | 3 Longest Substring Without Repeating Characters · 239 Sliding Window Maximum 🔁 · 76 Minimum Window Substring |
| Stack / monotonic stack | 20 Valid Parentheses · 155 Min Stack · 739 Daily Temperatures · 901 Online Stock Span · 84 Largest Rectangle in Histogram |
| Binary search | 33 Search in Rotated Sorted Array · 875 Koko Eating Bananas · 4 Median of Two Sorted Arrays |
| Linked list | 206 Reverse Linked List 🔁 · 23 Merge k Sorted Lists 🔁 · 146 LRU Cache 🔁 |
| Heap | 215 Kth Largest Element · 295 Find Median from Data Stream 🔁 · 1801 Number of Orders in the Backlog (**an order book!**) 🔁 |
| Trees | 102 Level Order Traversal · 98 Validate BST · 236 Lowest Common Ancestor · 297 Serialize/Deserialize Binary Tree |
| Trie | 208 Implement Trie · 212 Word Search II |
| Graphs | 200 Number of Islands · 207 Course Schedule · 743 Network Delay Time · 399 Evaluate Division (exchange rates!) · 787 Cheapest Flights Within K Stops |
| Union-find | 684 Redundant Connection · 547 Number of Provinces |
| 1D DP | 70 Climbing Stairs · 198 House Robber · 322 Coin Change · 300 Longest Increasing Subsequence |
| 2D DP | 1143 Longest Common Subsequence · 72 Edit Distance · 62 Unique Paths |
| Stock DP series | 121 · 122 · 123 · 188 · 309 · 714 (Best Time to Buy and Sell Stock I–IV, Cooldown, Fee). **Solve them all!** |
| Intervals | 56 Merge Intervals · 57 Insert Interval · 253 Meeting Rooms II (premium, alternatively 435) |
| Design | 981 Time Based Key-Value Store · 2034 Stock Price Fluctuation 🔁 · 355 Design Twitter |
| Bits | 136 Single Number · 191 Number of 1 Bits · 338 Counting Bits |

> 💡 Structured lists: [NeetCode 150](https://neetcode.io/practice) (highly recommended) and *Blind 75*.

## 🗣️ How to Solve a Problem in the Interview

1. **Understand:** restate the problem in your own words, walk through examples and ask about edge cases (empty? duplicates? negative? size?).
2. **Name the brute force**, with its complexity. Don't code yet.
3. **Optimize:** which pattern fits? Where is the bottleneck? Could a hash map or sorting help?
4. **Announce the plan**, then code. Clean names, small helper functions.
5. **Test:** walk through one example by hand, then the edge cases.
6. **State the complexity** for time and space. Ask whether a follow-up optimization is wanted.

Practice this **with a timer (35–45 min)** and **out loud**. Record yourself now and then.

## ✍️ Comprehension Questions

1. Why is `append` on a dynamic array amortized O(1)? What would happen with a growth factor of 1.1, and what with +10 elements?
2. Open addressing vs. chaining: pros and cons, especially for cache locality?
3. Why is heapify O(n) and not O(n log n)?
4. Why does Dijkstra not work with negative weights, while Bellman-Ford does?
5. Why does Bellman-Ford on −log(rate) find exactly the arbitrage cycles?
6. When is a Fenwick tree preferable to a segment tree, and when not?

## 📚 Resources

- *Introduction to Algorithms* (CLRS) as a reference
- *Elements of Programming Interviews* (Python or C++ edition), close to real interviews and demanding
- *Cracking the Coding Interview* (McDowell), getting started & the process
- [NeetCode](https://neetcode.io/) (videos for every problem) and [VisuAlgo](https://visualgo.net/) (animations)
- MIT 6.006 *Introduction to Algorithms* ([OCW](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/))

## ✅ Completion Checklist

- [ ] `pytest basics/cs/01_dsa` → all green
- [ ] ≥ 100 LeetCode problems (of which ≥ 30 medium/hard in C++)
- [ ] All 6 "Best Time to Buy and Sell Stock" variants
- [ ] 5 mock interviews with another person (e.g. classmates, [Pramp](https://www.pramp.com/))
