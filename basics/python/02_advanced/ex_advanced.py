"""Module 02 – Advanced Python: OOP, protocols, generators, decorators.

Run: ``pytest basics/python/02_advanced``

Everything marked "[given]" is already implemented and may be used.
Standard library only.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from functools import total_ordering, wraps  # noqa: F401
from typing import Any, Protocol, runtime_checkable


# ===========================================================================
# Given: exception hierarchy and strategy interface
# ===========================================================================
class TradingError(Exception):
    """Base class of all errors in this module. [given]"""


class InsufficientFundsError(TradingError):
    """Not enough cash for a purchase. [given]"""


class InsufficientPositionError(TradingError):
    """Not enough shares for a sale (short selling is not allowed). [given]"""


@runtime_checkable
class Strategy(Protocol):
    """Interface for trading strategies. [given]

    ``on_price`` receives every new price and returns a signal:
    +1 = long, -1 = short, 0 = neutral.
    """

    def on_price(self, price: float) -> int: ...


# ===========================================================================
# Exercise 1 ⭐ – Dataclasses & validation
# ===========================================================================
@dataclass(frozen=True)
class Order:
    """An immutable order.

    Implement:
      * ``__post_init__``: ``side`` must be "BUY" or "SELL", ``price > 0``,
        ``quantity > 0`` – otherwise ``ValueError``.
      * Property ``notional`` = price * quantity.
    ``frozen=True`` makes assignments fail after construction.
    """

    order_id: int
    side: str
    price: float
    quantity: int

    def __post_init__(self) -> None:
        raise NotImplementedError("TODO: Order.__post_init__")

    @property
    def notional(self) -> float:
        raise NotImplementedError("TODO: Order.notional")


# ===========================================================================
# Exercise 2 ⭐⭐ – Operator overloading: exact fractions
# ===========================================================================
@total_ordering
class Rational:
    """Exact fraction num/den – like ``fractions.Fraction`` (which you may not use).

    * Always reduced, denominator always positive: ``Rational(2, -4)`` -> num=-1, den=2
    * ``den == 0`` -> ``ZeroDivisionError``
    * Supports ``+ - * /`` and unary ``-`` with Rational AND int (including ``1 + r``)
    * Comparisons ``== < <= > >=`` (also with int); ``==`` with other types -> False
    * ``hash`` consistent with ``==``; ``float(r)``; ``repr`` -> ``Rational(1, 2)``;
      ``str`` -> ``"1/2"``, or ``"3"`` when the denominator is 1
    Hint: ``math.gcd``, ``functools.total_ordering`` (already applied), and
    ``return NotImplemented`` for unknown types.
    """

    def __init__(self, num: int, den: int = 1) -> None:
        raise NotImplementedError("TODO: Rational.__init__")

    @staticmethod
    def _coerce(other: Any) -> Rational | None:
        """Helper: int -> Rational, Rational stays as is, otherwise None. [given]"""
        if isinstance(other, Rational):
            return other
        if isinstance(other, int):
            return Rational(other)
        return None

    def __add__(self, other: Any) -> Rational:
        raise NotImplementedError("TODO: Rational.__add__")

    def __radd__(self, other: Any) -> Rational:
        raise NotImplementedError("TODO: Rational.__radd__")

    def __sub__(self, other: Any) -> Rational:
        raise NotImplementedError("TODO: Rational.__sub__")

    def __rsub__(self, other: Any) -> Rational:
        raise NotImplementedError("TODO: Rational.__rsub__")

    def __mul__(self, other: Any) -> Rational:
        raise NotImplementedError("TODO: Rational.__mul__")

    def __rmul__(self, other: Any) -> Rational:
        raise NotImplementedError("TODO: Rational.__rmul__")

    def __truediv__(self, other: Any) -> Rational:
        raise NotImplementedError("TODO: Rational.__truediv__")

    def __rtruediv__(self, other: Any) -> Rational:
        raise NotImplementedError("TODO: Rational.__rtruediv__")

    def __neg__(self) -> Rational:
        raise NotImplementedError("TODO: Rational.__neg__")

    def __eq__(self, other: object) -> bool:
        raise NotImplementedError("TODO: Rational.__eq__")

    def __lt__(self, other: Any) -> bool:
        raise NotImplementedError("TODO: Rational.__lt__")

    def __hash__(self) -> int:
        raise NotImplementedError("TODO: Rational.__hash__")

    def __float__(self) -> float:
        raise NotImplementedError("TODO: Rational.__float__")

    def __repr__(self) -> str:
        raise NotImplementedError("TODO: Rational.__repr__")

    def __str__(self) -> str:
        raise NotImplementedError("TODO: Rational.__str__")


# ===========================================================================
# Exercise 3 ⭐⭐ – Stateful classes & custom exceptions
# ===========================================================================
class Portfolio:
    """A simple long-only portfolio.

    * ``Portfolio(cash)`` – starting capital (``cash < 0`` -> ``ValueError``)
    * ``buy(symbol, qty, price)`` – buys; not enough cash -> ``InsufficientFundsError``
    * ``sell(symbol, qty, price)`` – sells; not enough shares -> ``InsufficientPositionError``
    * ``qty <= 0`` or ``price <= 0`` -> ``ValueError``
    * Property ``cash``; ``position(symbol)`` (0 if unknown)
    * Property ``positions`` -> dict symbol->quantity (only != 0, as a COPY!)
    * Property ``trades`` -> list of ``(side, symbol, qty, price)`` tuples (a copy)
    * ``market_value(prices)`` = cash + sum(quantity * price)
    Important: a failed trade must NOT change the state.
    """

    def __init__(self, cash: float) -> None:
        raise NotImplementedError("TODO: Portfolio.__init__")

    @staticmethod
    def _validate(qty: int, price: float) -> None:
        raise NotImplementedError("TODO: Portfolio._validate")

    def buy(self, symbol: str, qty: int, price: float) -> None:
        raise NotImplementedError("TODO: Portfolio.buy")

    def sell(self, symbol: str, qty: int, price: float) -> None:
        raise NotImplementedError("TODO: Portfolio.sell")

    @property
    def cash(self) -> float:
        raise NotImplementedError("TODO: Portfolio.cash")

    def position(self, symbol: str) -> int:
        raise NotImplementedError("TODO: Portfolio.position")

    @property
    def positions(self) -> dict[str, int]:
        raise NotImplementedError("TODO: Portfolio.positions")

    @property
    def trades(self) -> list[tuple[str, str, int, float]]:
        raise NotImplementedError("TODO: Portfolio.trades")

    def market_value(self, prices: dict[str, float]) -> float:
        raise NotImplementedError("TODO: Portfolio.market_value")


# ===========================================================================
# Exercise 4 ⭐⭐ – Generators
# ===========================================================================
def rolling_window(iterable: Iterable[Any], n: int) -> Iterator[tuple]:
    """Yield overlapping windows of length ``n`` as tuples.

    >>> list(rolling_window([1, 2, 3, 4], 3))
    [(1, 2, 3), (2, 3, 4)]

    Must work with infinite iterators (``itertools.count()``), so it must NOT
    load everything into a list first. ``n < 1`` -> ``ValueError``.
    Hint: ``collections.deque(maxlen=n)``.
    """
    raise NotImplementedError("TODO: rolling_window")


def batched(iterable: Iterable[Any], n: int) -> Iterator[list]:
    """Split into lists of length ``n`` (the last one may be shorter).

    >>> list(batched("abcde", 2))
    [['a', 'b'], ['c', 'd'], ['e']]

    ``itertools.batched`` is off-limits – build it yourself. ``n < 1`` -> ``ValueError``.
    """
    raise NotImplementedError("TODO: batched")


# ===========================================================================
# Exercise 5 ⭐⭐ – Decorators
# ===========================================================================
def memoize(func: Callable) -> Callable:
    """Decorator: cache results for identical (positional, hashable) arguments.

    * Do NOT use ``functools.lru_cache``/``cache``.
    * The wrapper must keep ``__name__`` and ``__doc__`` (``functools.wraps``).
    * The cache must be accessible as the attribute ``wrapper.cache`` (a dict).
    """
    raise NotImplementedError("TODO: memoize")


def retry(times: int, exceptions: tuple[type[BaseException], ...] = (Exception,)) -> Callable:
    """Decorator factory: call the function up to ``times`` times as long as it
    raises one of ``exceptions``. After the last failed attempt, re-raise the
    last exception. Pass any other exception through immediately.

    >>> @retry(times=3, exceptions=(ConnectionError,))
    ... def fetch(): ...

    ``times < 1`` -> ``ValueError`` (when the decorator is created).
    """
    raise NotImplementedError("TODO: retry")


# ===========================================================================
# Exercise 6 ⭐⭐ – Context managers
# ===========================================================================
class Timer:
    """Context manager that measures elapsed time.

    >>> with Timer() as t:
    ...     do_work()
    >>> t.elapsed   # seconds as a float

    Exceptions in the ``with`` block must NOT be swallowed, but ``elapsed``
    must still be set. Hint: ``time.perf_counter``.
    """

    def __init__(self) -> None:
        raise NotImplementedError("TODO: Timer.__init__")

    def __enter__(self) -> Timer:
        raise NotImplementedError("TODO: Timer.__enter__")

    def __exit__(self, exc_type, exc, tb) -> bool:
        raise NotImplementedError("TODO: Timer.__exit__")


@contextmanager
def temporary_attribute(obj: Any, name: str, value: Any) -> Iterator[None]:
    """Set ``obj.name = value`` for the duration of the ``with`` block.

    Afterwards the old value is restored – even if an exception occurs. If the
    attribute did not exist before, it is deleted again afterwards.
    """
    raise NotImplementedError("TODO: temporary_attribute")


# ===========================================================================
# Exercise 7 ⭐⭐⭐ – Sequence protocol: re-implement range
# ===========================================================================
class Range:
    """Re-implementation of ``range(start, stop, step)`` – without using ``range`` internally!

    * ``Range(stop)`` or ``Range(start, stop[, step])``; ``step == 0`` -> ``ValueError``
    * ``len(r)``, ``r[i]`` (negative i too; out of bounds -> ``IndexError``),
      ``iter(r)``, ``x in r`` in **O(1)** for ints
    Hint for len: ``max(0, ceil((stop - start) / step))`` – but use integer arithmetic!
    """

    def __init__(self, start: int, stop: int | None = None, step: int = 1) -> None:
        raise NotImplementedError("TODO: Range.__init__")

    def __len__(self) -> int:
        raise NotImplementedError("TODO: Range.__len__")

    def __getitem__(self, index: int) -> int:
        raise NotImplementedError("TODO: Range.__getitem__")

    def __iter__(self) -> Iterator[int]:
        raise NotImplementedError("TODO: Range.__iter__")

    def __contains__(self, value: object) -> bool:
        raise NotImplementedError("TODO: Range.__contains__")


# ===========================================================================
# Exercise 8 ⭐⭐ – Closures & first-class functions: event bus
# ===========================================================================
class EventBus:
    """Publish/subscribe – the basic pattern of every event-driven trading system.

    * ``subscribe(topic, handler)`` registers a callback and returns a function
      ``unsubscribe()`` (a closure!) that removes exactly this registration
      again.
    * ``publish(topic, payload)`` calls all handlers of the topic in
      registration order with ``payload`` and returns how many were called.
      Handlers that unsubscribe during ``publish`` must not break anything.
    """

    def __init__(self) -> None:
        raise NotImplementedError("TODO: EventBus.__init__")

    def subscribe(self, topic: str, handler: Callable[[Any], None]) -> Callable[[], None]:
        raise NotImplementedError("TODO: EventBus.subscribe")

    def publish(self, topic: str, payload: Any) -> int:
        raise NotImplementedError("TODO: EventBus.publish")


# ===========================================================================
# Exercise 9 ⭐⭐ – Protocols: your first strategy
# ===========================================================================
class MovingAverageCrossStrategy:
    """Moving-average crossover; satisfies the ``Strategy`` protocol.

    * ``MovingAverageCrossStrategy(short, long)`` with ``1 <= short < long``,
      otherwise ``ValueError``
    * ``on_price(price)``: signal +1 if SMA(short) > SMA(long), -1 if <,
      0 if equal or while fewer than ``long`` prices have been seen.
    * Memory O(long), time O(1) per price (running sums + deque).
    """

    def __init__(self, short: int, long: int) -> None:
        raise NotImplementedError("TODO: MovingAverageCrossStrategy.__init__")

    def on_price(self, price: float) -> int:
        raise NotImplementedError("TODO: MovingAverageCrossStrategy.on_price")
