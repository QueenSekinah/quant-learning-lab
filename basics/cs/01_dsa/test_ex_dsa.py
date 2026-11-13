"""Tests for CS 01 – Data structures & algorithms.  Run: pytest basics/cs/01_dsa"""

import itertools
import math
import random

import pytest

from ex_dsa import (
    DynamicArray,
    FenwickTree,
    HashMap,
    LRUCache,
    MinHeap,
    Trie,
    UnionFind,
    count_inversions,
    dijkstra,
    edit_distance,
    find_arbitrage,
    first_true,
    max_profit_k,
    merge_sort,
    quickselect,
    topological_sort,
)


# Exercise 1
def test_dynamic_array_growth_and_shrink():
    arr = DynamicArray()
    caps = []
    for i in range(9):
        arr.append(i)
        caps.append(arr.capacity)
    assert caps == [1, 2, 4, 4, 8, 8, 8, 8, 16]
    assert len(arr) == 9 and arr[0] == 0 and arr[-1] == 8
    arr[3] = 99
    assert arr[3] == 99
    with pytest.raises(IndexError):
        arr[9]
    with pytest.raises(IndexError):
        arr[-10]
    for _ in range(6):
        arr.pop()
    assert len(arr) == 3 and arr.capacity <= 8  # shrunk
    assert arr.pop() == 2
    while len(arr):
        arr.pop()
    with pytest.raises(IndexError):
        arr.pop()


# Exercise 2
def test_hashmap_against_dict():
    rnd = random.Random(1)
    hm, ref = HashMap(), {}
    for _ in range(5000):
        key = rnd.randrange(300)
        op = rnd.random()
        if op < 0.6:
            hm.put(key, key * 10 + 1)
            ref[key] = key * 10 + 1
        elif op < 0.8 and key in ref:
            hm.delete(key)
            del ref[key]
        else:
            assert (key in hm) == (key in ref)
            if key in ref:
                assert hm.get(key) == ref[key]
    assert len(hm) == len(ref)
    assert dict(hm.items()) == ref


def test_hashmap_growth_and_errors():
    hm = HashMap()
    assert hm.capacity == 8
    for i in range(100):
        hm.put(f"k{i}", i)
    assert hm.capacity >= 128 and len(hm) == 100
    hm.put("k5", -5)
    assert hm.get("k5") == -5 and len(hm) == 100
    with pytest.raises(KeyError):
        hm.get("missing")
    with pytest.raises(KeyError):
        hm.delete("missing")


# Exercise 3
def test_min_heap():
    rnd = random.Random(2)
    data = [rnd.randint(-1000, 1000) for _ in range(500)]
    heap = MinHeap()
    for x in data:
        heap.push(x)
        assert heap.is_valid()
    assert heap.peek() == min(data)
    assert [heap.pop() for _ in range(len(data))] == sorted(data)
    with pytest.raises(IndexError):
        heap.pop()
    h2 = MinHeap.heapify(data)
    assert h2.is_valid() and len(h2) == 500


# Exercise 4
def test_lru_cache():
    cache = LRUCache(2)
    cache.put(1, "a")
    cache.put(2, "b")
    assert cache.get(1) == "a"  # 1 is now "fresh"
    cache.put(3, "c")  # evicts 2
    assert cache.get(2) is None
    cache.put(4, "d")  # evicts 1
    assert cache.get(1) is None
    assert cache.get(3) == "c" and cache.get(4) == "d"
    cache.put(3, "C")  # an update counts as use
    cache.put(5, "e")  # evicts 4
    assert cache.get(4) is None and cache.get(3) == "C"
    assert len(cache) == 2
    with pytest.raises(ValueError):
        LRUCache(0)


# Exercise 5
def test_trie():
    trie = Trie()
    for w in ["AAPL", "AAL", "AMZN", "AMD", "A"]:
        trie.insert(w)
    assert trie.search("AAPL") and trie.search("A")
    assert not trie.search("AA")
    assert trie.starts_with("AM") and not trie.starts_with("B")
    assert trie.words_with_prefix("AA") == ["AAL", "AAPL"]
    assert trie.words_with_prefix("A") == ["A", "AAL", "AAPL", "AMD", "AMZN"]
    assert trie.words_with_prefix("X") == []


# Exercise 6
def test_union_find():
    uf = UnionFind(6)
    assert uf.count == 6
    assert uf.union(0, 1) and uf.union(2, 3) and uf.union(1, 3)
    assert not uf.union(0, 2)  # already connected
    assert uf.connected(0, 3) and not uf.connected(0, 4)
    assert uf.count == 3


# Exercise 7
def test_fenwick_against_naive():
    rnd = random.Random(3)
    n = 200
    naive = [0] * n
    ft = FenwickTree(n)
    for _ in range(2000):
        i = rnd.randrange(n)
        d = rnd.randint(-5, 5)
        ft.add(i, d)
        naive[i] += d
        left = rnd.randrange(n)
        right = rnd.randrange(left, n)
        assert ft.range_sum(left, right) == sum(naive[left:right + 1])
    assert ft.prefix_sum(n - 1) == sum(naive)


# Exercise 8
def test_dijkstra():
    graph = {
        "A": [("B", 4), ("C", 1)],
        "C": [("B", 2), ("D", 7)],
        "B": [("D", 1)],
        "D": [],
        "E": [("A", 1)],  # E is not reachable from A
    }
    assert dijkstra(graph, "A") == {"A": 0, "B": 3, "C": 1, "D": 4}


# Exercise 9
def test_topological_sort():
    edges = [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]
    order = topological_sort(6, edges)
    pos = {v: i for i, v in enumerate(order)}
    assert sorted(order) == list(range(6))
    assert all(pos[u] < pos[v] for u, v in edges)
    with pytest.raises(ValueError):
        topological_sort(3, [(0, 1), (1, 2), (2, 0)])


# Exercise 10
def test_find_arbitrage():
    rates = {
        ("USD", "EUR"): 0.9, ("EUR", "USD"): 1 / 0.9 * 0.999,
        ("EUR", "GBP"): 0.9, ("GBP", "EUR"): 1 / 0.9 * 0.999,
        ("GBP", "USD"): 1.25, ("USD", "GBP"): 0.79,
    }
    cycle = find_arbitrage(rates)
    assert cycle is not None and cycle[0] == cycle[-1]
    product = math.prod(rates[(a, b)] for a, b in itertools.pairwise(cycle))
    assert product > 1.0
    fair = {("USD", "EUR"): 0.9, ("EUR", "USD"): 1 / 0.9 * 0.99, ("EUR", "GBP"): 0.85,
            ("GBP", "EUR"): 1 / 0.85 * 0.99, ("GBP", "USD"): 1 / (0.9 * 0.85) * 0.99,
            ("USD", "GBP"): 0.9 * 0.85 * 0.99}
    assert find_arbitrage(fair) is None


# Exercise 11
def test_merge_sort_and_inversions():
    rnd = random.Random(4)
    data = [rnd.randint(0, 50) for _ in range(300)]
    original = list(data)
    assert merge_sort(data) == sorted(data)
    assert data == original  # a new list, input unchanged
    brute = sum(1 for i in range(len(data)) for j in range(i + 1, len(data)) if data[i] > data[j])
    assert count_inversions(data) == brute
    assert count_inversions([1, 2, 3]) == 0 and count_inversions([3, 2, 1]) == 3
    pairs = [(1, "b"), (0, "x"), (1, "a")]
    assert merge_sort(pairs) == sorted(pairs)


# Exercise 12
def test_quickselect():
    rnd = random.Random(5)
    data = [rnd.randint(-100, 100) for _ in range(501)]
    s = sorted(data)
    for k in (0, 10, 250, 500):
        assert quickselect(data, k) == s[k]
    with pytest.raises(IndexError):
        quickselect(data, 501)


# Exercise 13
def test_dynamic_programming():
    assert max_profit_k([3, 2, 6, 5, 0, 3], 2) == 7
    assert max_profit_k([2, 4, 1], 2) == 2
    assert max_profit_k([1, 2, 3, 4, 5], 1) == 4
    assert max_profit_k([7, 6, 4, 3, 1], 3) == 0
    assert max_profit_k([1, 3, 2, 8, 4, 9], 100) == 2 + 6 + 5  # "unlimited"
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("", "abc") == 3
    assert edit_distance("same", "same") == 0


# Exercise 14
def test_first_true():
    assert first_true(0, 100, lambda x: x * x >= 50) == 8
    assert first_true(0, 10, lambda x: False) == 11
    assert first_true(5, 10, lambda x: True) == 5
    calls = []
    first_true(0, 10**12, lambda x: calls.append(x) or x >= 123_456_789)
    assert len(calls) <= 42  # O(log n)
