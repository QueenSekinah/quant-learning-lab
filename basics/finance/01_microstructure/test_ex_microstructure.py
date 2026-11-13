"""Tests for finance 01 – Market microstructure.  Run: pytest basics/finance/01_microstructure"""

import numpy as np
import pytest

from ex_microstructure import (
    Fill,
    SimpleOrderBook,
    effective_spread_bps,
    kyle_lambda,
    microprice,
    mid_price,
    order_book_imbalance,
    round_to_tick,
    slippage_bps,
    spread_bps,
    square_root_impact,
    tick_rule,
    vwap_schedule,
    walk_the_book,
)

ASKS = [(100.02, 300), (100.03, 500), (100.05, 1000)]
BUY, SELL = 1, -1


# Exercise 1
def test_mid_and_spread():
    assert mid_price(99.98, 100.02) == pytest.approx(100.0)
    assert spread_bps(99.98, 100.02) == pytest.approx(4.0)
    with pytest.raises(ValueError):
        mid_price(100.05, 100.0)  # crossed
    with pytest.raises(ValueError):
        spread_bps(0.0, 1.0)


# Exercise 2
def test_microprice_and_imbalance():
    assert microprice(100.0, 100.02, 500, 500) == pytest.approx(100.01)
    mp = microprice(100.0, 100.02, 900, 100)  # strong bid side
    assert 100.01 < mp < 100.02
    assert mp == pytest.approx(100.018)
    assert order_book_imbalance([900, 50], [100, 2000]) == pytest.approx(0.8)
    assert order_book_imbalance([900, 50], [100, 2000], levels=2) == pytest.approx(
        (950 - 2100) / (950 + 2100))


# Exercise 3
def test_walk_the_book():
    assert walk_the_book(ASKS, 200) == pytest.approx(100.02)
    avg = walk_the_book(ASKS, 1000)
    assert avg == pytest.approx((300 * 100.02 + 500 * 100.03 + 200 * 100.05) / 1000)
    assert slippage_bps(ASKS, 1000) == pytest.approx((avg - 100.02) / 100.02 * 1e4)
    with pytest.raises(ValueError):
        walk_the_book(ASKS, 5000)


# Exercise 4
def test_cost_metrics_and_tick_rule():
    assert effective_spread_bps(100.02, 100.0, BUY) == pytest.approx(4.0)
    assert effective_spread_bps(99.99, 100.0, SELL) == pytest.approx(2.0)
    assert effective_spread_bps(99.99, 100.0, BUY) == pytest.approx(-2.0)  # price improvement
    assert tick_rule([10, 10.1, 10.1, 10.0, 10.0, 10.2]) == [0, 1, 1, -1, -1, 1]
    assert tick_rule([5.0]) == [0]


def test_round_to_tick():
    assert round_to_tick(100.123, 0.05, "down") == pytest.approx(100.10)
    assert round_to_tick(100.123, 0.05, "up") == pytest.approx(100.15)
    assert round_to_tick(100.15, 0.05, "down") == pytest.approx(100.15)  # already on the grid!
    assert round_to_tick(100.15, 0.05, "up") == pytest.approx(100.15)
    assert round_to_tick(100.124, 0.01) == pytest.approx(100.12)
    with pytest.raises(ValueError):
        round_to_tick(1.0, 0.01, "sideways")


# Exercise 5
def test_order_book_resting_and_depth():
    book = SimpleOrderBook()
    assert book.best_bid() is None and book.best_ask() is None
    assert book.add_limit(1, BUY, 99.0, 100) == []
    assert book.add_limit(2, BUY, 99.5, 50) == []
    assert book.add_limit(3, BUY, 99.5, 70) == []
    assert book.add_limit(4, SELL, 101.0, 200) == []
    assert book.best_bid() == 99.5 and book.best_ask() == 101.0
    assert book.depth(BUY, 5) == [(99.5, 120), (99.0, 100)]
    assert book.depth(SELL, 1) == [(101.0, 200)]


def test_order_book_matching_price_time_priority():
    book = SimpleOrderBook()
    book.add_limit(1, BUY, 99.5, 50)
    book.add_limit(2, BUY, 99.5, 70)
    book.add_limit(3, BUY, 99.0, 100)
    fills = book.add_limit(10, SELL, 99.0, 150)  # aggressive sell
    assert fills == [Fill(10, 1, 99.5, 50), Fill(10, 2, 99.5, 70), Fill(10, 3, 99.0, 30)]
    assert book.depth(BUY, 5) == [(99.0, 70)]
    assert book.best_ask() is None  # fully executed, nothing rests
    fills2 = book.add_limit(11, SELL, 98.0, 100)  # price better than needed: executes at 99.0
    assert fills2 == [Fill(11, 3, 99.0, 70)]
    assert book.best_ask() == 98.0 and book.depth(SELL, 1) == [(98.0, 30)]


def test_order_book_cancel_and_validation():
    book = SimpleOrderBook()
    book.add_limit(1, SELL, 101.0, 10)
    book.add_limit(2, SELL, 101.0, 20)
    assert book.cancel(1)
    assert not book.cancel(1)
    assert not book.cancel(999)
    fills = book.add_limit(3, BUY, 101.0, 5)
    assert fills == [Fill(3, 2, 101.0, 5)]  # order 1 is gone -> order 2 is now at the front
    with pytest.raises(ValueError):
        book.add_limit(2, BUY, 100.0, 1)  # duplicate ID (still resting)
    with pytest.raises(ValueError):
        book.add_limit(4, BUY, 100.0, 0)


# Exercise 6
def test_impact_and_scheduling():
    assert square_root_impact(1e6, 1e8, 0.02) == pytest.approx(0.002)
    assert square_root_impact(4e6, 1e8, 0.02) == pytest.approx(2 * 0.002)  # 4x size -> 2x impact
    profile = [0.15, 0.08, 0.06, 0.06, 0.07, 0.08, 0.20, 0.30]
    sched = vwap_schedule(profile, 1000)
    assert sum(sched) == 1000 and len(sched) == 8
    assert sched[-1] == max(sched)
    assert vwap_schedule([1, 1, 1], 10) == [4, 3, 3]
    rng = np.random.default_rng(0)
    flow = rng.normal(0, 1000, 5000)
    dp = 0.0002 * flow + rng.normal(0, 0.05, 5000)
    assert kyle_lambda(dp, flow) == pytest.approx(0.0002, rel=0.05)
