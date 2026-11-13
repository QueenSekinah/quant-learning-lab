"""CS 01 – Data structures & algorithms from scratch.

Run: ``pytest basics/cs/01_dsa``

Rule: build the structures yourself. The "ready-made" variants are off-limits:
heapq (in MinHeap), OrderedDict/functools.lru_cache (in LRUCache), dict as
storage in HashMap, bisect, sorted() in merge_sort/quickselect.
A Python list as a "raw fixed-size array" is allowed.
You may use heapq for Dijkstra.
"""

from __future__ import annotations

import heapq
import math
from collections import defaultdict, deque  # noqa: F401
from collections.abc import Callable, Hashable, Iterable
from typing import Any


# ===========================================================================
# Exercise 1 ⭐⭐ – Dynamic array (like list / std::vector)
# ===========================================================================
class DynamicArray:
    """Initial capacity 1. Full -> double the capacity. After pop(): if
    size <= capacity / 4 (and capacity > 1) -> halve the capacity.
    Storage: a fixed-length Python list (``[None] * capacity``).
    Indices as with list (negative too); invalid -> IndexError.
    """

    def __init__(self) -> None:
        raise NotImplementedError("TODO: DynamicArray.__init__")

    def _resize(self, new_capacity: int) -> None:
        raise NotImplementedError("TODO: DynamicArray._resize")

    def _index(self, i: int) -> int:
        raise NotImplementedError("TODO: DynamicArray._index")

    def append(self, value: Any) -> None:
        raise NotImplementedError("TODO: DynamicArray.append")

    def pop(self) -> Any:
        raise NotImplementedError("TODO: DynamicArray.pop")

    def __getitem__(self, i: int) -> Any:
        raise NotImplementedError("TODO: DynamicArray.__getitem__")

    def __setitem__(self, i: int, value: Any) -> None:
        raise NotImplementedError("TODO: DynamicArray.__setitem__")

    def __len__(self) -> int:
        raise NotImplementedError("TODO: DynamicArray.__len__")

    @property
    def capacity(self) -> int:
        raise NotImplementedError("TODO: DynamicArray.capacity")


# ===========================================================================
# Exercise 2 ⭐⭐⭐ – Hash map with open addressing (linear probing)
# ===========================================================================
class HashMap:
    """put/get/delete in O(1) on average. Initial capacity 8.

    * Slot index: ``hash(key) % capacity``; on a collision, the next slot (+1)
    * Delete with a tombstone so that probe chains don't break
    * If (entries + tombstones) / capacity > 2/3 -> double the capacity
      and re-insert everything (tombstones disappear in the process)
    * get/delete on a missing key -> KeyError
    """

    _EMPTY = object()
    _TOMBSTONE = object()

    def __init__(self) -> None:
        raise NotImplementedError("TODO: HashMap.__init__")

    def _find_slot(self, key: Hashable) -> tuple[int, bool]:
        """(slot, found?). Not found -> the first free slot (tombstone or empty)."""
        raise NotImplementedError("TODO: HashMap._find_slot")

    def _grow(self) -> None:
        raise NotImplementedError("TODO: HashMap._grow")

    def put(self, key: Hashable, value: Any) -> None:
        raise NotImplementedError("TODO: HashMap.put")

    def get(self, key: Hashable) -> Any:
        raise NotImplementedError("TODO: HashMap.get")

    def delete(self, key: Hashable) -> None:
        raise NotImplementedError("TODO: HashMap.delete")

    def __contains__(self, key: Hashable) -> bool:
        raise NotImplementedError("TODO: HashMap.__contains__")

    def __len__(self) -> int:
        raise NotImplementedError("TODO: HashMap.__len__")

    def items(self) -> Iterable[tuple[Any, Any]]:
        raise NotImplementedError("TODO: HashMap.items")

    @property
    def capacity(self) -> int:
        raise NotImplementedError("TODO: HashMap.capacity")


# ===========================================================================
# Exercise 3 ⭐⭐ – Binary min-heap
# ===========================================================================
class MinHeap:
    """push/pop in O(log n), peek in O(1), heapify in O(n).

    Storage: the list ``self._a`` (the name is used by ``is_valid``);
    children of i at 2i+1 and 2i+2. Empty: pop/peek -> IndexError.
    """

    def __init__(self) -> None:
        raise NotImplementedError("TODO: MinHeap.__init__")

    @classmethod
    def heapify(cls, items: Iterable[Any]) -> MinHeap:
        """O(n) construction: sift_down from the middle backwards (NOT n pushes)."""
        raise NotImplementedError("TODO: MinHeap.heapify")

    def _sift_up(self, i: int) -> None:
        raise NotImplementedError("TODO: MinHeap._sift_up")

    def _sift_down(self, i: int) -> None:
        raise NotImplementedError("TODO: MinHeap._sift_down")

    def push(self, item: Any) -> None:
        raise NotImplementedError("TODO: MinHeap.push")

    def pop(self) -> Any:
        raise NotImplementedError("TODO: MinHeap.pop")

    def peek(self) -> Any:
        raise NotImplementedError("TODO: MinHeap.peek")

    def __len__(self) -> int:
        raise NotImplementedError("TODO: MinHeap.__len__")

    def is_valid(self) -> bool:
        """Check the heap property (used by the tests). [given]"""
        a = self._a
        return all(a[(i - 1) // 2] <= a[i] for i in range(1, len(a)))


# ===========================================================================
# Exercise 4 ⭐⭐⭐ – LRU cache in O(1) (hash map + doubly linked list)
# ===========================================================================
class _Node:
    """Node of the doubly linked list. [given]"""

    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: Any = None, value: Any = None) -> None:
        self.key, self.value = key, value
        self.prev: _Node | None = None
        self.next: _Node | None = None


class LRUCache:
    """Cache with a fixed capacity; on overflow, the least recently used
    entry is evicted. Both get and put count as "use".

    * get(key) -> value or None
    * put(key, value)
    No OrderedDict! Use a dict key -> _Node and a list with
    sentinel nodes head/tail. capacity < 1 -> ValueError.
    """

    def __init__(self, capacity: int) -> None:
        raise NotImplementedError("TODO: LRUCache.__init__")

    def _unlink(self, node: _Node) -> None:
        raise NotImplementedError("TODO: LRUCache._unlink")

    def _push_front(self, node: _Node) -> None:
        raise NotImplementedError("TODO: LRUCache._push_front")

    def get(self, key: Any) -> Any:
        raise NotImplementedError("TODO: LRUCache.get")

    def put(self, key: Any, value: Any) -> None:
        raise NotImplementedError("TODO: LRUCache.put")

    def __len__(self) -> int:
        raise NotImplementedError("TODO: LRUCache.__len__")


# ===========================================================================
# Exercise 5 ⭐⭐ – Trie (prefix tree)
# ===========================================================================
class Trie:
    """insert, search (whole word), starts_with (prefix) in O(word length).
    words_with_prefix(p) -> all words with prefix p, sorted alphabetically.
    (Application: symbol autocompletion "AA" -> AAL, AAPL, ...)
    """

    def __init__(self) -> None:
        raise NotImplementedError("TODO: Trie.__init__")

    def insert(self, word: str) -> None:
        raise NotImplementedError("TODO: Trie.insert")

    def _walk(self, prefix: str) -> dict[str, Any] | None:
        raise NotImplementedError("TODO: Trie._walk")

    def search(self, word: str) -> bool:
        raise NotImplementedError("TODO: Trie.search")

    def starts_with(self, prefix: str) -> bool:
        raise NotImplementedError("TODO: Trie.starts_with")

    def words_with_prefix(self, prefix: str) -> list[str]:
        raise NotImplementedError("TODO: Trie.words_with_prefix")


# ===========================================================================
# Exercise 6 ⭐⭐ – Union-find (disjoint set union)
# ===========================================================================
class UnionFind:
    """With path compression + union by size: almost O(1) amortized (α(n)).

    union(a, b) -> True if two different sets were merged.
    count -> number of sets (an attribute or a property).
    """

    def __init__(self, n: int) -> None:
        raise NotImplementedError("TODO: UnionFind.__init__")

    def find(self, x: int) -> int:
        raise NotImplementedError("TODO: UnionFind.find")

    def union(self, a: int, b: int) -> bool:
        raise NotImplementedError("TODO: UnionFind.union")

    def connected(self, a: int, b: int) -> bool:
        raise NotImplementedError("TODO: UnionFind.connected")


# ===========================================================================
# Exercise 7 ⭐⭐⭐ – Fenwick tree (binary indexed tree)
# ===========================================================================
class FenwickTree:
    """Prefix sums with updates, both O(log n). Indices are 0-based externally.

    add(i, delta); prefix_sum(i) = Σ a[0..i]; range_sum(l, r) = Σ a[l..r].
    Hint: 1-based internally, jumps with i & (-i).
    """

    def __init__(self, n: int) -> None:
        raise NotImplementedError("TODO: FenwickTree.__init__")

    def add(self, i: int, delta: float) -> None:
        raise NotImplementedError("TODO: FenwickTree.add")

    def prefix_sum(self, i: int) -> float:
        raise NotImplementedError("TODO: FenwickTree.prefix_sum")

    def range_sum(self, left: int, right: int) -> float:
        raise NotImplementedError("TODO: FenwickTree.range_sum")


# ===========================================================================
# Exercise 8 ⭐⭐ – Dijkstra (heapq allowed)
# ===========================================================================
def dijkstra(graph: dict[Any, list[tuple[Any, float]]], source: Any) -> dict[Any, float]:
    """Shortest distances from source to all REACHABLE nodes (non-negative weights).

    graph: node -> list of (neighbor, weight). Result: dict node -> distance.
    """
    raise NotImplementedError("TODO: dijkstra")


# ===========================================================================
# Exercise 9 ⭐⭐ – Topological sort (Kahn)
# ===========================================================================
def topological_sort(n: int, edges: list[tuple[int, int]]) -> list[int]:
    """Nodes 0..n-1, an edge (u, v) means "u before v". Cycle -> ValueError.
    (Application: dependencies in a data pipeline / build system.)
    """
    raise NotImplementedError("TODO: topological_sort")


# ===========================================================================
# Exercise 10 ⭐⭐⭐ – Currency arbitrage with Bellman-Ford
# ===========================================================================
def find_arbitrage(rates: dict[tuple[str, str], float]) -> list[str] | None:
    """rates[(A, B)] = how many B you get for 1 A.

    Arbitrage = a cycle whose product of rates is > 1  <=>  a negative cycle with
    weights -log(rate). Bellman-Ford finds it. Returns: the cycle as a list
    [X, Y, ..., X] (first == last entry) or None.
    """
    raise NotImplementedError("TODO: find_arbitrage")


# ===========================================================================
# Exercise 11 ⭐⭐ – Merge sort & counting inversions
# ===========================================================================
def merge_sort(a: list[Any]) -> list[Any]:
    """Stable merge sort, returns a NEW list. O(n log n)."""
    raise NotImplementedError("TODO: merge_sort")


def count_inversions(a: list[Any]) -> int:
    """Number of pairs i < j with a[i] > a[j] in O(n log n) (count them while merging).
    (Application: Kendall's rank correlation.)
    """
    raise NotImplementedError("TODO: count_inversions")


def _sort_count(a: list[Any]) -> tuple[list[Any], int]:
    """Helper: (sorted list, inversions). Part of the solution."""
    raise NotImplementedError("TODO: _sort_count")


# ===========================================================================
# Exercise 12 ⭐⭐ – Quickselect (k-th smallest element in expected O(n))
# ===========================================================================
def quickselect(a: list[Any], k: int, rng_seed: int = 0) -> Any:
    """k-th smallest element (0-based) with a random pivot. Invalid k -> IndexError."""
    raise NotImplementedError("TODO: quickselect")


# ===========================================================================
# Exercise 13 ⭐⭐⭐ – Dynamic programming: trading with k transactions
# ===========================================================================
def max_profit_k(prices: list[float], k: int) -> float:
    """Maximum profit with at most k buy-sell pairs (never more than 1 share,
    sell before buying again). LeetCode 188. O(n·k).

    If k >= n/2 it is effectively unlimited -> the sum of all positive daily differences.
    """
    raise NotImplementedError("TODO: max_profit_k")


def edit_distance(a: str, b: str) -> int:
    """Levenshtein distance (insert, delete, substitute cost 1 each). O(len(a)·len(b))."""
    raise NotImplementedError("TODO: edit_distance")


# ===========================================================================
# Exercise 14 ⭐⭐ – Binary search on the answer
# ===========================================================================
def first_true(lo: int, hi: int, predicate: Callable[[int], bool]) -> int:
    """Smallest x in [lo, hi] with predicate(x) == True, where predicate is monotone
    (False...False True...True). No such x -> hi + 1.

    Example: first_true(0, 100, lambda x: x * x >= 50) == 8
    """
    raise NotImplementedError("TODO: first_true")
