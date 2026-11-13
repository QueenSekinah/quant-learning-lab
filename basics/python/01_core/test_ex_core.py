"""Tests for module 01 – Python Core.  Run: pytest basics/python/01_core"""

import time
from datetime import datetime

import pytest

from ex_core import (
    binary_search,
    count_change,
    cumulative_return,
    flatten,
    is_balanced,
    max_drawdown,
    moving_average,
    net_positions,
    parse_trade,
    primes_up_to,
    rle_decode,
    rle_encode,
    simple_returns,
    top_k_words,
    vwap,
)


# Exercise 1
def test_simple_returns_basic():
    assert simple_returns([100, 110, 99]) == pytest.approx([0.1, -0.1])


def test_simple_returns_short_input():
    assert simple_returns([]) == []
    assert simple_returns([42.0]) == []


# Exercise 2
def test_cumulative_return():
    assert cumulative_return([0.1, -0.1]) == pytest.approx(-0.01)
    assert cumulative_return([0.5, 0.5]) == pytest.approx(1.25)
    assert cumulative_return([]) == 0.0


def test_cumulative_return_accepts_generator():
    assert cumulative_return(r for r in [0.1, 0.1]) == pytest.approx(0.21)


# Exercise 3
def test_moving_average_basic():
    assert moving_average([1, 2, 3, 4, 5], 2) == pytest.approx([1.5, 2.5, 3.5, 4.5])
    assert moving_average([1, 2, 3], 3) == pytest.approx([2.0])
    assert moving_average([1, 2, 3], 1) == pytest.approx([1, 2, 3])


def test_moving_average_edge_cases():
    assert moving_average([1, 2], 5) == []
    with pytest.raises(ValueError):
        moving_average([1, 2, 3], 0)


def test_moving_average_is_fast():
    # O(n * window) would be ~10^9 additions here -> several seconds instead of milliseconds
    values = list(range(100_000))
    start = time.perf_counter()
    result = moving_average(values, 10_000)
    elapsed = time.perf_counter() - start
    assert len(result) == 90_001
    assert result[0] == pytest.approx(4_999.5)
    assert result[-1] == pytest.approx(94_999.5)
    assert elapsed < 1.0, f"too slow ({elapsed:.2f}s) – use a running sum"


# Exercise 4
def test_max_drawdown():
    assert max_drawdown([100, 120, 90, 130, 65]) == pytest.approx(0.5)
    assert max_drawdown([1, 2, 3, 4]) == 0.0
    assert max_drawdown([]) == 0.0
    assert max_drawdown([100, 80, 60, 90]) == pytest.approx(0.4)


# Exercise 5
def test_vwap():
    assert vwap([10, 20], [1, 3]) == pytest.approx(17.5)
    with pytest.raises(ValueError):
        vwap([1, 2], [1])
    with pytest.raises(ValueError):
        vwap([1, 2], [0, 0])


# Exercise 6
def test_parse_trade_valid():
    t = parse_trade(" 2024-01-15T09:30:00 , aapl, buy ,100, 185.25\n")
    assert t == {
        "timestamp": datetime(2024, 1, 15, 9, 30),
        "symbol": "AAPL",
        "side": "BUY",
        "quantity": 100,
        "price": 185.25,
    }
    assert isinstance(t["quantity"], int)


@pytest.mark.parametrize(
    "line",
    [
        "2024-01-15T09:30:00,AAPL,BUY,100",  # too few fields
        "2024-01-15T09:30:00,AAPL,HOLD,100,1.0",  # invalid side
        "2024-01-15T09:30:00,AAPL,BUY,-5,1.0",  # negative quantity
        "2024-01-15T09:30:00,AAPL,BUY,1.5,1.0",  # quantity is not an integer
        "2024-01-15T09:30:00,AAPL,SELL,10,0",  # price 0
        "not-a-date,AAPL,SELL,10,1.0",  # broken timestamp
    ],
)
def test_parse_trade_invalid(line):
    with pytest.raises(ValueError):
        parse_trade(line)


# Exercise 7
def test_net_positions():
    trades = [
        ("AAPL", "BUY", 10),
        ("AAPL", "SELL", 4),
        ("MSFT", "SELL", 5),
        ("TSLA", "BUY", 3),
        ("TSLA", "SELL", 3),
    ]
    assert net_positions(trades) == {"AAPL": 6, "MSFT": -5}
    assert net_positions([]) == {}
    with pytest.raises(ValueError):
        net_positions([("AAPL", "SHORT", 1)])


# Exercise 8
def test_top_k_words():
    text = "The market rises. The market falls! Cafés, cafés, CAFÉS and the rest_test"
    assert top_k_words(text, 3) == [("cafés", 3), ("the", 3), ("market", 2)]
    assert top_k_words("", 5) == []
    assert top_k_words("b a c", 2) == [("a", 1), ("b", 1)]


# Exercise 9
@pytest.mark.parametrize(
    ("expr", "expected"),
    [
        ("f(a[1]) {x}", True),
        ("", True),
        ("(]", False),
        ("((", False),
        ("())", False),
        ("{[()()]}", True),
        ("[(])", False),
    ],
)
def test_is_balanced(expr, expected):
    assert is_balanced(expr) is expected


# Exercise 10
def test_binary_search():
    data = [1, 2, 2, 2, 5, 8, 13]
    assert binary_search(data, 2) == 1
    assert binary_search(data, 13) == 6
    assert binary_search(data, 1) == 0
    assert binary_search(data, 4) == -1
    assert binary_search(data, 100) == -1
    assert binary_search([], 1) == -1


def test_binary_search_large():
    data = list(range(0, 2_000_000, 2))
    assert binary_search(data, 1_234_566) == 617_283
    assert binary_search(data, 1_234_567) == -1


# Exercise 11
def test_flatten():
    assert flatten([1, [2, (3, [4])], [], 5]) == [1, 2, 3, 4, 5]
    assert flatten(["ab", ["c"]]) == ["ab", "c"]
    assert flatten([]) == []
    assert flatten([[[[[]]]]]) == []


# Exercise 12
def test_count_change():
    assert count_change(5, [1, 2, 5]) == 4
    assert count_change(0, [1, 2]) == 1
    assert count_change(3, [2]) == 0
    assert count_change(100, [1, 5, 10, 25, 50]) == 292
    with pytest.raises(ValueError):
        count_change(-1, [1])


def test_count_change_fast():
    # Naive recursion without memoization would never finish here
    assert count_change(10_000, [1, 2, 5, 10, 20, 50, 100, 200]) > 10**15


# Exercise 13
def test_rle_roundtrip():
    assert rle_encode("AAABCC") == "3A1B2C"
    assert rle_encode("") == ""
    assert rle_encode("x") == "1x"
    assert rle_decode("3A1B2C") == "AAABCC"
    assert rle_decode("12A") == "A" * 12
    s = "WWWWWWWWWWWWBWWWWWWWWWWWWBBBWWWWWWWWWWWWWWWWWWWWWWWWBWWWWWWWWWWWWWW"
    assert rle_decode(rle_encode(s)) == s


# Exercise 14
def test_primes_up_to():
    assert primes_up_to(1) == []
    assert primes_up_to(2) == [2]
    assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert len(primes_up_to(1_000_000)) == 78_498
