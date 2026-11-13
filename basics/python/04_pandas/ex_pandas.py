"""Module 04 – pandas: time series and tables like a quant.

Run: ``pytest basics/python/04_pandas``

The two [given] functions at the top generate synthetic data for
experimenting (e.g. in a notebook cell):

    >>> from ex_pandas import generate_prices
    >>> prices = generate_prices()
    >>> prices.head()

Note for pandas >= 3.0: Copy-on-Write is the default. "Chained assignment" such as
``df["a"][0] = 1`` NO longer works – use ``df.loc[idx, "a"] = 1``.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

TRADING_DAYS = 252


# ===========================================================================
# Given: synthetic data
# ===========================================================================
def generate_prices(
    symbols: tuple[str, ...] = ("AAA", "BBB", "CCC", "DDD"),
    start: str = "2020-01-01",
    periods: int = 756,
    seed: int = 0,
) -> pd.DataFrame:
    """Geometric Brownian motion per symbol on business days. [given]

    Returns: a "wide" DataFrame (index: date, columns: symbols), starting price 100.
    """
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range(start, periods=periods, name="date")
    n = len(symbols)
    sigma = np.linspace(0.15, 0.45, n)
    mu = np.linspace(0.02, 0.12, n)
    dt = 1 / TRADING_DAYS
    shocks = rng.normal((mu - 0.5 * sigma**2) * dt, sigma * np.sqrt(dt), size=(periods, n))
    prices = 100 * np.exp(np.cumsum(shocks, axis=0))
    return pd.DataFrame(prices, index=dates, columns=list(symbols))


def generate_ticks(n: int = 5_000, day: str = "2024-03-15", seed: int = 1) -> pd.DataFrame:
    """Random trades from one trading day (09:30–16:00). [given]

    Returns: DataFrame with a DatetimeIndex and columns ``price``, ``size``.
    """
    rng = np.random.default_rng(seed)
    open_ = pd.Timestamp(f"{day} 09:30")
    offsets = np.sort(rng.uniform(0, 6.5 * 3600, size=n))
    index = open_ + pd.to_timedelta(offsets, unit="s")
    price = 100 + np.cumsum(rng.normal(0, 0.02, size=n))
    size = rng.integers(1, 20, size=n) * 100
    return pd.DataFrame({"price": price.round(2), "size": size}, index=index.rename("timestamp"))


# ===========================================================================
# Exercise 1 ⭐ – Long -> wide
# ===========================================================================
def to_wide(df_long: pd.DataFrame) -> pd.DataFrame:
    """Long format (columns ``date, symbol, close``) -> wide format.

    Result: index = DatetimeIndex named ``date`` (sorted ascending),
    columns = symbols (alphabetical), values = close.
    ``date`` may be given as strings -> ``pd.to_datetime``.
    """
    raise NotImplementedError("TODO: to_wide")


# ===========================================================================
# Exercise 2 ⭐ – Load a CSV
# ===========================================================================
def load_prices_csv(path: str | Path) -> pd.DataFrame:
    """Read a long-format CSV (``date,symbol,close``) and return wide format."""
    raise NotImplementedError("TODO: load_prices_csv")


# ===========================================================================
# Exercise 3 ⭐⭐ – Data cleaning
# ===========================================================================
def clean_prices(wide: pd.DataFrame, max_gap: int = 2) -> pd.DataFrame:
    """Typical cleaning of price data, in this order:

    1. sort the index ascending (use a stable sort, ``kind="stable"``, so that
       "last" in step 2 still refers to the original order)
    2. remove duplicate dates (keep the LAST entry)
    3. fill gaps (NaN) with a forward fill, but at most ``max_gap``
       consecutive values
    4. drop rows in which ALL values are still NaN afterwards
    The input DataFrame must not be modified.
    """
    raise NotImplementedError("TODO: clean_prices")


# ===========================================================================
# Exercise 4 ⭐ – Returns
# ===========================================================================
def daily_returns(wide: pd.DataFrame) -> pd.DataFrame:
    """Simple returns p_t / p_{t-1} - 1; drop the first row.

    NaN prices must produce NaN returns (do NOT fill them silently!).
    Hint: ``shift`` – ``pct_change`` has changed between pandas versions.
    """
    raise NotImplementedError("TODO: daily_returns")


# ===========================================================================
# Exercise 5 ⭐⭐ – Statistics per asset
# ===========================================================================
def annualized_stats(returns: pd.DataFrame, periods_per_year: int = TRADING_DAYS) -> pd.DataFrame:
    """Annualized statistics per column.

    Result: DataFrame, index = symbols, columns ``["mean", "vol", "sharpe"]``:
      * mean   = mean * periods_per_year
      * vol    = standard deviation (ddof=1) * sqrt(periods_per_year)
      * sharpe = mean / vol   (risk-free rate = 0)
    """
    raise NotImplementedError("TODO: annualized_stats")


# ===========================================================================
# Exercise 6 ⭐ – Rolling windows
# ===========================================================================
def rolling_volatility(
    returns: pd.DataFrame, window: int, periods_per_year: int = TRADING_DAYS
) -> pd.DataFrame:
    """Annualized rolling volatility (std with ddof=1 over ``window`` rows)."""
    raise NotImplementedError("TODO: rolling_volatility")


# ===========================================================================
# Exercise 7 ⭐⭐ – Ticks to bars (resample)
# ===========================================================================
def resample_bars(ticks: pd.DataFrame, rule: str = "1min") -> pd.DataFrame:
    """Aggregate trades (DatetimeIndex, columns ``price``, ``size``) into bars.

    Columns of the result (exactly this order):
    ``open, high, low, close, volume, vwap``.
    Intervals without trades are dropped.
    Careful: ``df.size`` is an attribute – use ``df["size"]``.
    """
    raise NotImplementedError("TODO: resample_bars")


# ===========================================================================
# Exercise 8 ⭐⭐ – Rolling beta
# ===========================================================================
def rolling_beta(asset: pd.Series, market: pd.Series, window: int) -> pd.Series:
    """beta_t = Cov(asset, market) / Var(market) over a rolling window."""
    raise NotImplementedError("TODO: rolling_beta")


# ===========================================================================
# Exercise 9 ⭐⭐ – Monthly returns & best performer
# ===========================================================================
def monthly_returns(daily: pd.DataFrame) -> pd.DataFrame:
    """Daily returns -> monthly returns by compounding: prod(1 + r) - 1.

    Index: month end (``resample("ME")``).
    """
    raise NotImplementedError("TODO: monthly_returns")


def best_performer_per_month(daily: pd.DataFrame) -> pd.Series:
    """For each month, the symbol with the highest monthly return."""
    raise NotImplementedError("TODO: best_performer_per_month")


# ===========================================================================
# Exercise 10 ⭐⭐⭐ – As-of join: match trades with quotes
# ===========================================================================
def attach_quotes(trades: pd.DataFrame, quotes: pd.DataFrame) -> pd.DataFrame:
    """Attach the most recent valid quote of the same symbol to every trade.

    trades: columns ``timestamp, symbol, price, size``
    quotes: columns ``timestamp, symbol, bid, ask``
    Result: all trade columns + ``bid, ask, mid, effective_spread_bps``,
    sorted by timestamp. A quote with an identical timestamp counts
    as known.

      mid                  = (bid + ask) / 2
      effective_spread_bps = 2 * |price - mid| / mid * 10_000

    If there is no quote before a trade, the quote columns are NaN.
    Hint: ``pd.merge_asof(..., on="timestamp", by="symbol")`` – both sides
    must be sorted by ``timestamp``.
    """
    raise NotImplementedError("TODO: attach_quotes")


# ===========================================================================
# Exercise 11 ⭐⭐ – groupby with named aggregation
# ===========================================================================
def trade_summary(trades: pd.DataFrame) -> pd.DataFrame:
    """Statistics per symbol (index = symbol, alphabetical).

    Columns (exactly this order): ``n_trades, volume, vwap, high, low``
    """
    raise NotImplementedError("TODO: trade_summary")


# ===========================================================================
# Exercise 12 ⭐⭐⭐ – Drawdown statistics
# ===========================================================================
def drawdown_stats(prices: pd.Series) -> dict[str, float]:
    """``{"max_drawdown": ..., "max_duration": ...}``

    * max_drawdown: as in module 01, but vectorized (``cummax``)
    * max_duration: longest number of consecutive rows BELOW the
      running peak (int)
    Example: [100, 90, 95, 101, 100, 99, 102] -> max_drawdown 0.1, max_duration 2
    Hint for the duration: ``(~underwater).cumsum()`` produces group IDs.
    """
    raise NotImplementedError("TODO: drawdown_stats")


# ===========================================================================
# Exercise 13 ⭐⭐ – Cross-sectional rank (the basis of every factor model)
# ===========================================================================
def cross_sectional_rank(df: pd.DataFrame) -> pd.DataFrame:
    """Rank per ROW, scaled to [0, 1]: (rank - 1) / (n_valid - 1).

    * Ties: average rank (``method="average"``)
    * NaN stays NaN and is not counted
    * Rows with fewer than 2 valid values -> entirely NaN
    """
    raise NotImplementedError("TODO: cross_sectional_rank")


# ===========================================================================
# Exercise 14 ⭐ – Calendars: fill in missing business days
# ===========================================================================
def reindex_business_days(df: pd.DataFrame) -> pd.DataFrame:
    """Reindex to ALL business days between the first and the last date and
    forward-fill the new gaps. The index name is preserved.
    Hint: ``pd.bdate_range``, ``reindex``.
    """
    raise NotImplementedError("TODO: reindex_business_days")
