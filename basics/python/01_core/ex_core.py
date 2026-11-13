"""Module 01 – Python Core: exercises.

How to work with this file:
  1. Read the task in the docstring (and in this folder's README.md).
  2. Replace ``raise NotImplementedError(...)`` with your solution.
  3. Test:  ``pytest basics/python/01_core``  (or just one exercise:
     ``pytest basics/python/01_core -k moving_average``)

Rules for this module: standard library only (no numpy/pandas!).
The goal is to master the language itself.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from datetime import datetime


# ---------------------------------------------------------------------------
# Exercise 1 ⭐ – Returns
# ---------------------------------------------------------------------------
def simple_returns(prices: Sequence[float]) -> list[float]:
    """Compute the simple returns r_t = p_t / p_{t-1} - 1.

    >>> simple_returns([100, 110, 99])
    [0.1, -0.1]

    Fewer than two prices -> empty list.
    """
    raise NotImplementedError("TODO: simple_returns")


# ---------------------------------------------------------------------------
# Exercise 2 ⭐ – Cumulative return
# ---------------------------------------------------------------------------
def cumulative_return(returns: Iterable[float]) -> float:
    """Total return of a sequence of period returns: prod(1 + r) - 1.

    >>> round(cumulative_return([0.1, -0.1]), 4)
    -0.01

    Empty input -> 0.0. Must also work with generators.
    """
    raise NotImplementedError("TODO: cumulative_return")


# ---------------------------------------------------------------------------
# Exercise 3 ⭐⭐ – Moving average in O(n)
# ---------------------------------------------------------------------------
def moving_average(values: Sequence[float], window: int) -> list[float]:
    """Simple moving average (SMA) with window size ``window``.

    Result length: len(values) - window + 1 (empty list if window > len).
    ``window < 1`` -> ``ValueError``.

    Requirement: O(n) – do NOT re-sum every window; use a running sum
    instead (the test checks this via the runtime).

    >>> moving_average([1, 2, 3, 4, 5], 2)
    [1.5, 2.5, 3.5, 4.5]
    """
    raise NotImplementedError("TODO: moving_average")


# ---------------------------------------------------------------------------
# Exercise 4 ⭐⭐ – Maximum drawdown
# ---------------------------------------------------------------------------
def max_drawdown(prices: Sequence[float]) -> float:
    """Largest percentage loss from the running peak (as a positive number).

    drawdown_t = 1 - p_t / max(p_0..p_t);  result = max_t drawdown_t

    >>> max_drawdown([100, 120, 90, 130, 65])
    0.5

    Empty input -> 0.0. One loop, O(n).
    """
    raise NotImplementedError("TODO: max_drawdown")


# ---------------------------------------------------------------------------
# Exercise 5 ⭐ – VWAP
# ---------------------------------------------------------------------------
def vwap(prices: Sequence[float], volumes: Sequence[float]) -> float:
    """Volume-weighted average price: sum(p_i * v_i) / sum(v_i).

    ``ValueError`` if the lengths differ or the total volume is 0.
    """
    raise NotImplementedError("TODO: vwap")


# ---------------------------------------------------------------------------
# Exercise 6 ⭐⭐ – Parsing & validation
# ---------------------------------------------------------------------------
def parse_trade(line: str) -> dict:
    """Parse a CSV line ``timestamp,symbol,side,quantity,price``.

    Example: ``"2024-01-15T09:30:00,AAPL,BUY,100,185.25"`` yields
    ``{"timestamp": datetime(2024, 1, 15, 9, 30), "symbol": "AAPL",
    "side": "BUY", "quantity": 100, "price": 185.25}``

    Rules:
      * Ignore whitespace around fields; symbol and side in upper case.
      * side must be BUY or SELL (case-insensitive).
      * quantity: integer > 0;  price: float > 0.
      * Wrong number of fields or invalid values -> ``ValueError``.
    Hint: ``datetime.fromisoformat``.
    """
    raise NotImplementedError("TODO: parse_trade")


# ---------------------------------------------------------------------------
# Exercise 7 ⭐ – Net positions (dict / defaultdict)
# ---------------------------------------------------------------------------
def net_positions(trades: Iterable[tuple[str, str, int]]) -> dict[str, int]:
    """Aggregate ``(symbol, side, quantity)`` trades into net positions.

    BUY increases, SELL decreases the position. Symbols with a net position
    of 0 do NOT appear in the result. Unknown side -> ``ValueError``.

    >>> net_positions([("AAPL", "BUY", 10), ("AAPL", "SELL", 4), ("MSFT", "SELL", 5)])
    {'AAPL': 6, 'MSFT': -5}
    """
    raise NotImplementedError("TODO: net_positions")


# ---------------------------------------------------------------------------
# Exercise 8 ⭐⭐ – Most frequent words (Counter, sorted with key)
# ---------------------------------------------------------------------------
def top_k_words(text: str, k: int) -> list[tuple[str, int]]:
    """The ``k`` most frequent words as ``(word, count)``.

    * Ignore case (everything lower case).
    * A word = a contiguous run of letters/digits (accented letters such as
      ``é`` count as letters; punctuation, whitespace and ``_`` separate).
      Hint: ``re.findall`` with the class ``[^\\W_]+``.
    * Order: count descending, ties broken alphabetically.
    """
    raise NotImplementedError("TODO: top_k_words")


# ---------------------------------------------------------------------------
# Exercise 9 ⭐⭐ – Balanced brackets (stack)
# ---------------------------------------------------------------------------
def is_balanced(expr: str) -> bool:
    """True if all brackets ``()[]{}`` are correctly nested.

    Other characters are ignored.  ``"f(a[1]) {x}"`` -> True,
    ``"(]"`` -> False, ``"(("`` -> False.
    """
    raise NotImplementedError("TODO: is_balanced")


# ---------------------------------------------------------------------------
# Exercise 10 ⭐⭐ – Binary search (without bisect!)
# ---------------------------------------------------------------------------
def binary_search(sorted_values: Sequence[float], target: float) -> int:
    """Index of the FIRST occurrence of ``target``, or -1. O(log n).

    >>> binary_search([1, 2, 2, 2, 5], 2)
    1
    """
    raise NotImplementedError("TODO: binary_search")


# ---------------------------------------------------------------------------
# Exercise 11 ⭐⭐ – Recursion
# ---------------------------------------------------------------------------
def flatten(nested: Iterable) -> list:
    """Flatten nested lists/tuples of arbitrary depth.

    >>> flatten([1, [2, (3, [4])], [], 5])
    [1, 2, 3, 4, 5]

    Strings are NOT split up: ``flatten(["ab", ["c"]]) == ["ab", "c"]``.
    """
    raise NotImplementedError("TODO: flatten")


# ---------------------------------------------------------------------------
# Exercise 12 ⭐⭐⭐ – Dynamic programming
# ---------------------------------------------------------------------------
def count_change(amount: int, coins: Sequence[int]) -> int:
    """Number of ways to make ``amount`` from the coins ``coins``.

    Order does not matter (1+2 == 2+1). Each coin may be used any number of times.
    ``count_change(5, [1, 2, 5]) == 4``;  ``count_change(0, ...) == 1``.
    Negative amount -> ``ValueError``. Target: O(amount * len(coins)).
    """
    raise NotImplementedError("TODO: count_change")


# ---------------------------------------------------------------------------
# Exercise 13 ⭐⭐ – Run-length encoding
# ---------------------------------------------------------------------------
def rle_encode(s: str) -> str:
    """``"AAABCC"`` -> ``"3A1B2C"``. The input contains no digits."""
    raise NotImplementedError("TODO: rle_encode")


def rle_decode(s: str) -> str:
    """Inverse of :func:`rle_encode` – including multi-digit counts: ``"12A"``."""
    raise NotImplementedError("TODO: rle_decode")


# ---------------------------------------------------------------------------
# Exercise 14 ⭐⭐ – Sieve of Eratosthenes
# ---------------------------------------------------------------------------
def primes_up_to(n: int) -> list[int]:
    """All primes <= n (sieve of Eratosthenes, O(n log log n))."""
    raise NotImplementedError("TODO: primes_up_to")
