"""Tests for module 02 – Advanced Python.  Run: pytest basics/python/02_advanced"""

import dataclasses
import itertools
import time
from types import SimpleNamespace

import pytest

from ex_advanced import (
    EventBus,
    InsufficientFundsError,
    InsufficientPositionError,
    MovingAverageCrossStrategy,
    Order,
    Portfolio,
    Range,
    Rational,
    Strategy,
    Timer,
    TradingError,
    batched,
    memoize,
    retry,
    rolling_window,
    temporary_attribute,
)


# --- Exercise 1: Order -------------------------------------------------------
def test_order_valid_and_notional():
    o = Order(1, "BUY", 100.5, 10)
    assert o.notional == pytest.approx(1005.0)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"side": "HOLD", "price": 1.0, "quantity": 1},
        {"side": "BUY", "price": 0.0, "quantity": 1},
        {"side": "SELL", "price": 1.0, "quantity": 0},
        {"side": "SELL", "price": -1.0, "quantity": 5},
    ],
)
def test_order_invalid(kwargs):
    with pytest.raises(ValueError):
        Order(order_id=1, **kwargs)


def test_order_is_frozen():
    o = Order(1, "SELL", 10.0, 1)
    with pytest.raises(dataclasses.FrozenInstanceError):
        o.price = 11.0  # type: ignore[misc]


# --- Exercise 2: Rational ----------------------------------------------------
def test_rational_normalization():
    r = Rational(2, -4)
    assert (r.num, r.den) == (-1, 2)
    z = Rational(0, -7)
    assert (z.num, z.den) == (0, 1)
    with pytest.raises(ZeroDivisionError):
        Rational(1, 0)


def test_rational_arithmetic():
    a, b = Rational(1, 2), Rational(1, 3)
    assert a + b == Rational(5, 6)
    assert a - b == Rational(1, 6)
    assert a * b == Rational(1, 6)
    assert a / b == Rational(3, 2)
    assert -a == Rational(-1, 2)
    assert a + 1 == Rational(3, 2)
    assert 1 + a == Rational(3, 2)
    assert 1 - a == Rational(1, 2)
    assert 2 * a == 1
    assert 1 / a == 2
    with pytest.raises(ZeroDivisionError):
        a / Rational(0)


def test_rational_exactness():
    # 0.1 + 0.2 != 0.3 with floats – but exact with fractions:
    assert Rational(1, 10) + Rational(2, 10) == Rational(3, 10)
    total = Rational(0)
    for _ in range(10):
        total = total + Rational(1, 10)
    assert total == 1


def test_rational_comparisons_hash_str():
    assert Rational(1, 3) < Rational(1, 2)
    assert Rational(1, 2) <= Rational(2, 4)
    assert Rational(3, 2) > 1
    assert Rational(1, 2) != Rational(1, 3)
    assert (Rational(1, 2) == "1/2") is False
    assert hash(Rational(1, 2)) == hash(Rational(2, 4))
    assert len({Rational(1, 2), Rational(2, 4), Rational(3, 6)}) == 1
    assert float(Rational(1, 4)) == 0.25
    assert repr(Rational(1, 2)) == "Rational(1, 2)"
    assert str(Rational(6, 3)) == "2"
    assert str(Rational(-3, 6)) == "-1/2"
    assert sorted([Rational(2, 3), Rational(-1, 2), Rational(1, 5)]) == [
        Rational(-1, 2),
        Rational(1, 5),
        Rational(2, 3),
    ]


# --- Exercise 3: Portfolio ---------------------------------------------------
def test_portfolio_buy_sell_flow():
    p = Portfolio(10_000)
    p.buy("AAPL", 10, 150.0)
    p.buy("MSFT", 5, 300.0)
    assert p.cash == pytest.approx(10_000 - 1500 - 1500)
    assert p.position("AAPL") == 10
    assert p.position("GOOG") == 0
    p.sell("AAPL", 4, 160.0)
    assert p.position("AAPL") == 6
    assert p.cash == pytest.approx(7000 + 640)
    p.sell("MSFT", 5, 310.0)
    assert p.positions == {"AAPL": 6}
    assert p.market_value({"AAPL": 170.0}) == pytest.approx(p.cash + 6 * 170.0)
    assert p.trades[0] == ("BUY", "AAPL", 10, 150.0)
    assert len(p.trades) == 4


def test_portfolio_errors_do_not_change_state():
    p = Portfolio(1000)
    p.buy("X", 5, 100.0)
    with pytest.raises(InsufficientFundsError):
        p.buy("Y", 10, 100.0)
    with pytest.raises(InsufficientPositionError):
        p.sell("X", 6, 100.0)
    with pytest.raises(InsufficientPositionError):
        p.sell("Z", 1, 1.0)
    with pytest.raises(ValueError):
        p.buy("X", 0, 10.0)
    with pytest.raises(ValueError):
        Portfolio(-1)
    assert p.cash == pytest.approx(500.0)
    assert p.positions == {"X": 5}
    assert len(p.trades) == 1
    # Both errors can be caught together via the base class:
    with pytest.raises(TradingError):
        p.sell("X", 100, 1.0)


def test_portfolio_returns_copies():
    p = Portfolio(1000)
    p.buy("X", 1, 10.0)
    p.positions["X"] = 999
    p.trades.clear()
    assert p.position("X") == 1
    assert len(p.trades) == 1


# --- Exercise 4: Generators ---------------------------------------------------
def test_rolling_window():
    assert list(rolling_window([1, 2, 3, 4], 3)) == [(1, 2, 3), (2, 3, 4)]
    assert list(rolling_window([1, 2], 3)) == []
    assert list(rolling_window("abc", 1)) == [("a",), ("b",), ("c",)]
    with pytest.raises(ValueError):
        list(rolling_window([1, 2], 0))


def test_rolling_window_is_lazy():
    windows = rolling_window(itertools.count(), 2)  # infinite!
    assert list(itertools.islice(windows, 3)) == [(0, 1), (1, 2), (2, 3)]


def test_batched():
    assert list(batched("abcde", 2)) == [["a", "b"], ["c", "d"], ["e"]]
    assert list(batched([], 3)) == []
    assert list(itertools.islice(batched(itertools.count(), 2), 2)) == [[0, 1], [2, 3]]
    with pytest.raises(ValueError):
        list(batched([1], 0))


# --- Exercise 5: Decorators --------------------------------------------------
def test_memoize_caches_and_keeps_metadata():
    calls = []

    @memoize
    def slow_square(x):
        """Squares x."""
        calls.append(x)
        return x * x

    assert slow_square(4) == 16
    assert slow_square(4) == 16
    assert slow_square(5) == 25
    assert calls == [4, 5]
    assert slow_square.__name__ == "slow_square"
    assert slow_square.__doc__ == "Squares x."
    assert slow_square.cache == {(4,): 16, (5,): 25}


def test_memoize_makes_recursion_fast():
    @memoize
    def fib(n):
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    assert fib(200) == 280571172992510140037611932413038677189525


def test_retry_succeeds_after_failures():
    attempts = []

    @retry(times=3, exceptions=(ConnectionError,))
    def flaky():
        attempts.append(1)
        if len(attempts) < 3:
            raise ConnectionError("network down")
        return "ok"

    assert flaky() == "ok"
    assert len(attempts) == 3


def test_retry_gives_up_and_passes_through():
    attempts = []

    @retry(times=2, exceptions=(ConnectionError,))
    def always_fails():
        attempts.append(1)
        raise ConnectionError("always")

    with pytest.raises(ConnectionError):
        always_fails()
    assert len(attempts) == 2

    @retry(times=5, exceptions=(ConnectionError,))
    def wrong_error():
        attempts.append(1)
        raise KeyError("not retryable")

    attempts.clear()
    with pytest.raises(KeyError):
        wrong_error()
    assert len(attempts) == 1
    with pytest.raises(ValueError):
        retry(times=0)


# --- Exercise 6: Context Manager ----------------------------------------------
def test_timer_measures():
    with Timer() as t:
        time.sleep(0.02)
    assert t.elapsed is not None
    assert 0.015 <= t.elapsed < 1.0


def test_timer_does_not_swallow_exceptions():
    timer = Timer()
    with pytest.raises(KeyError):
        with timer:
            raise KeyError("boom")
    assert timer.elapsed is not None


def test_temporary_attribute():
    cfg = SimpleNamespace(mode="live")
    with temporary_attribute(cfg, "mode", "backtest"):
        assert cfg.mode == "backtest"
    assert cfg.mode == "live"

    with pytest.raises(RuntimeError):
        with temporary_attribute(cfg, "mode", "paper"):
            raise RuntimeError("error inside the block")
    assert cfg.mode == "live"

    with temporary_attribute(cfg, "new_attr", 42):
        assert cfg.new_attr == 42
    assert not hasattr(cfg, "new_attr")


# --- Exercise 7: Range ---------------------------------------------------------
RANGE_CASES = [(0, 10, 1), (10, 0, -1), (0, 10, 3), (5, 5, 1), (-5, 5, 2), (10, -10, -3),
               (0, 1, 5), (3, 1, 1), (1, 3, -1), (-7, -20, -4)]


@pytest.mark.parametrize(("start", "stop", "step"), RANGE_CASES)
def test_range_matches_builtin(start, stop, step):
    mine, ref = Range(start, stop, step), range(start, stop, step)
    assert len(mine) == len(ref)
    assert list(mine) == list(ref)
    for i in range(-len(ref), len(ref)):
        assert mine[i] == ref[i]
    for x in range(-25, 25):
        assert (x in mine) == (x in ref), x


def test_range_single_arg_errors_and_speed():
    assert list(Range(4)) == [0, 1, 2, 3]
    with pytest.raises(IndexError):
        Range(3)[3]
    with pytest.raises(IndexError):
        Range(3)[-4]
    with pytest.raises(ValueError):
        Range(0, 10, 0)
    huge = Range(0, 10**18, 7)
    start = time.perf_counter()
    assert (7 * 10**16) in huge
    assert (7 * 10**16 + 1) not in huge
    assert huge[-1] == 10**18 - 1 - ((10**18 - 1) % 7)
    assert time.perf_counter() - start < 0.1, "__contains__ and __getitem__ must be O(1)"


# --- Exercise 8: EventBus -------------------------------------------------------
def test_event_bus_publish_order_and_count():
    bus = EventBus()
    received = []
    bus.subscribe("trade", lambda p: received.append(("a", p)))
    bus.subscribe("trade", lambda p: received.append(("b", p)))
    bus.subscribe("quote", lambda p: received.append(("q", p)))
    assert bus.publish("trade", 1) == 2
    assert bus.publish("nobody", 1) == 0
    assert received == [("a", 1), ("b", 1)]


def test_event_bus_unsubscribe():
    bus = EventBus()
    received = []

    def handler(p):
        received.append(p)

    unsub1 = bus.subscribe("t", handler)
    bus.subscribe("t", handler)  # registered twice -> called twice
    assert bus.publish("t", "x") == 2
    unsub1()
    assert bus.publish("t", "y") == 1
    assert received == ["x", "x", "y"]


def test_event_bus_unsubscribe_during_publish():
    bus = EventBus()
    calls = []
    unsub = None

    def once(p):
        calls.append(p)
        unsub()

    unsub = bus.subscribe("t", once)
    bus.subscribe("t", lambda p: calls.append(("other", p)))
    bus.publish("t", 1)
    bus.publish("t", 2)
    assert calls == [1, ("other", 1), ("other", 2)]


# --- Exercise 9: Strategy ----------------------------------------------------------
def test_ma_cross_signals():
    s = MovingAverageCrossStrategy(short=2, long=3)
    assert isinstance(s, Strategy)
    prices = [1, 2, 3, 2, 1, 1, 1]
    assert [s.on_price(p) for p in prices] == [0, 0, 1, 1, -1, -1, 0]


def test_ma_cross_validation_and_long_run():
    with pytest.raises(ValueError):
        MovingAverageCrossStrategy(5, 5)
    with pytest.raises(ValueError):
        MovingAverageCrossStrategy(0, 5)
    s = MovingAverageCrossStrategy(3, 10)
    signals = [s.on_price(float(p)) for p in range(1, 1001)]  # strictly increasing
    assert signals[:9] == [0] * 9
    assert set(signals[9:]) == {1}
