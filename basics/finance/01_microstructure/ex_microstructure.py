"""Finance 01 – Market microstructure: order books, spreads, impact.

Run: ``pytest basics/finance/01_microstructure``

Conventions: side = +1 for a buy (BUY), -1 for a sell (SELL).
Order book levels as a list of (price, quantity), best level first.
"""

from __future__ import annotations

import math
from collections import deque
from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np

Level = tuple[float, float]


# ---------------------------------------------------------------------------
# Exercise 1 ⭐ – Mid & spread
# ---------------------------------------------------------------------------
def mid_price(bid: float, ask: float) -> float:
    """(bid + ask) / 2. bid <= 0 or ask < bid ("crossed market") -> ValueError."""
    raise NotImplementedError("TODO: mid_price")


def spread_bps(bid: float, ask: float) -> float:
    """Relative spread in basis points: (ask - bid) / mid * 10_000."""
    raise NotImplementedError("TODO: spread_bps")


# ---------------------------------------------------------------------------
# Exercise 2 ⭐⭐ – Microprice & imbalance
# ---------------------------------------------------------------------------
def microprice(bid: float, ask: float, bid_size: float, ask_size: float) -> float:
    """Size-weighted mid: (bid * ask_size + ask * bid_size) / (bid_size + ask_size).

    Intuition: lots of volume on the bid side -> the next trade is more likely
    to be higher -> the fair price lies closer to the ask.
    """
    raise NotImplementedError("TODO: microprice")


def order_book_imbalance(bid_sizes: Sequence[float], ask_sizes: Sequence[float],
                         levels: int = 1) -> float:
    """(B - A) / (B + A) with B, A = sum of the quantities over the first ``levels`` levels.
    Value in [-1, 1]. A well-known short-term predictor of mid-price moves."""
    raise NotImplementedError("TODO: order_book_imbalance")


# ---------------------------------------------------------------------------
# Exercise 3 ⭐⭐ – "Walking the book": the cost of a market order
# ---------------------------------------------------------------------------
def walk_the_book(levels: Sequence[Level], quantity: float) -> float:
    """Average execution price of a market order for ``quantity`` that "eats"
    through the levels one after another. Not enough liquidity -> ValueError.
    """
    raise NotImplementedError("TODO: walk_the_book")


def slippage_bps(levels: Sequence[Level], quantity: float) -> float:
    """|average price - best price| / best price * 10_000."""
    raise NotImplementedError("TODO: slippage_bps")


# ---------------------------------------------------------------------------
# Exercise 4 ⭐ – Transaction cost metrics
# ---------------------------------------------------------------------------
def effective_spread_bps(trade_price: float, mid: float, side: int) -> float:
    """2 * side * (trade_price - mid) / mid * 10_000  (positive = a cost for the taker)."""
    raise NotImplementedError("TODO: effective_spread_bps")


def tick_rule(prices: Sequence[float]) -> list[int]:
    """Trade classification by the tick rule (Lee-Ready without quotes):
    price went up -> +1 (buy), went down -> -1, unchanged -> the sign of the
    previous trade. The first trade gets 0.
    """
    raise NotImplementedError("TODO: tick_rule")


def round_to_tick(price: float, tick: float, mode: str = "nearest") -> float:
    """Round to the tick grid: "nearest", "down" (e.g. a buy limit) or "up".
    Careful with floating point: 100.15 / 0.05 is not exactly 2003! Round the
    result to 10 decimal places. Unknown mode -> ValueError.
    """
    raise NotImplementedError("TODO: round_to_tick")


# ---------------------------------------------------------------------------
# Exercise 5 ⭐⭐⭐ – Mini order book with price-time priority
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Fill:
    """A partial fill: taker (aggressive order) against maker (resting order). [given]"""

    taker_id: int
    maker_id: int
    price: float
    qty: int


class SimpleOrderBook:
    """Limit order book with price-time priority (the full C++ version follows in P03).

    * add_limit(order_id, side, price, qty) -> list[Fill]
        If the order crosses the book (a buy at >= the best ask, or a sell at <=
        the best bid), it is matched against the resting orders – best price
        first, and at the same price the OLDEST first. Execution price = the
        price of the resting order. Any remainder then rests in the book.
        Duplicate order_id or qty <= 0 -> ValueError.
    * cancel(order_id) -> True if the order was resting and has been removed
    * best_bid(), best_ask() -> price or None
    * depth(side, n) -> up to n levels [(price, total_qty), ...], best first
    """

    def __init__(self) -> None:
        raise NotImplementedError("TODO: SimpleOrderBook.__init__")

    def _best(self, side: int) -> float | None:
        raise NotImplementedError("TODO: SimpleOrderBook._best")

    def best_bid(self) -> float | None:
        raise NotImplementedError("TODO: SimpleOrderBook.best_bid")

    def best_ask(self) -> float | None:
        raise NotImplementedError("TODO: SimpleOrderBook.best_ask")

    def add_limit(self, order_id: int, side: int, price: float, qty: int) -> list[Fill]:
        raise NotImplementedError("TODO: SimpleOrderBook.add_limit")

    def cancel(self, order_id: int) -> bool:
        raise NotImplementedError("TODO: SimpleOrderBook.cancel")

    def depth(self, side: int, n: int) -> list[tuple[float, int]]:
        raise NotImplementedError("TODO: SimpleOrderBook.depth")


# ---------------------------------------------------------------------------
# Exercise 6 ⭐⭐ – Market impact & execution scheduling
# ---------------------------------------------------------------------------
def square_root_impact(quantity: float, adv: float, daily_vol: float, y: float = 1.0) -> float:
    """Empirical "square-root law": relative impact ≈ Y · σ_daily · sqrt(Q / ADV)."""
    raise NotImplementedError("TODO: square_root_impact")


def vwap_schedule(volume_profile: Sequence[float], total_qty: int) -> list[int]:
    """Distribute total_qty across time buckets in proportion to the historical volume profile.

    Integer quantities summing to exactly total_qty (largest remainder method:
    round down first, then give the leftover shares to the buckets with the
    largest fractional remainder; on ties, the earlier bucket wins).
    """
    raise NotImplementedError("TODO: vwap_schedule")


def kyle_lambda(price_changes: np.ndarray, signed_volume: np.ndarray) -> float:
    """Price impact coefficient λ from Δp = c + λ · (signed volume) + ε (OLS)."""
    raise NotImplementedError("TODO: kyle_lambda")
