"""Tests for module 04 – pandas.  Run: pytest basics/python/04_pandas"""

import numpy as np
import pandas as pd
import pytest
from pandas.testing import assert_frame_equal, assert_series_equal

from ex_pandas import (
    annualized_stats,
    attach_quotes,
    best_performer_per_month,
    clean_prices,
    cross_sectional_rank,
    daily_returns,
    drawdown_stats,
    generate_prices,
    load_prices_csv,
    monthly_returns,
    reindex_business_days,
    resample_bars,
    rolling_beta,
    rolling_volatility,
    to_wide,
    trade_summary,
)


@pytest.fixture
def long_df():
    return pd.DataFrame(
        {
            "date": ["2024-01-03", "2024-01-02", "2024-01-02", "2024-01-03"],
            "symbol": ["BBB", "BBB", "AAA", "AAA"],
            "close": [21.0, 20.0, 10.0, 11.0],
        }
    )


# Exercise 1
def test_to_wide(long_df):
    wide = to_wide(long_df)
    assert list(wide.columns) == ["AAA", "BBB"]
    assert isinstance(wide.index, pd.DatetimeIndex)
    assert wide.index.name == "date"
    assert wide.index.is_monotonic_increasing
    assert wide.loc["2024-01-03", "BBB"] == 21.0
    assert wide.loc["2024-01-02", "AAA"] == 10.0


# Exercise 2
def test_load_prices_csv(long_df, tmp_path):
    path = tmp_path / "prices.csv"
    long_df.to_csv(path, index=False)
    wide = load_prices_csv(path)
    assert wide.shape == (2, 2)
    assert wide.iloc[0].tolist() == [10.0, 20.0]


# Exercise 3
def test_clean_prices():
    idx = pd.to_datetime(["2024-01-02", "2024-01-01", "2024-01-03", "2024-01-03", "2024-01-04",
                          "2024-01-05", "2024-01-08", "2024-01-09"])
    raw = pd.DataFrame(
        {
            "A": [1.0, np.nan, 2.0, 2.5, np.nan, np.nan, np.nan, 4.0],
            "B": [5.0, np.nan, 6.0, 6.0, 7.0, np.nan, 8.0, 9.0],
        },
        index=idx,
    )
    original = raw.copy()
    out = clean_prices(raw, max_gap=2)
    assert_frame_equal(raw, original)  # input unchanged
    expected = pd.DataFrame(
        {
            "A": [1.0, 2.5, 2.5, 2.5, np.nan, 4.0],
            "B": [5.0, 6.0, 7.0, 7.0, 8.0, 9.0],
        },
        index=pd.to_datetime(["2024-01-02", "2024-01-03", "2024-01-04", "2024-01-05",
                              "2024-01-08", "2024-01-09"]),
    )
    assert_frame_equal(out, expected, check_freq=False, check_names=False)


# Exercise 4
def test_daily_returns_keeps_nan():
    idx = pd.bdate_range("2024-01-01", periods=4)
    wide = pd.DataFrame({"A": [100.0, 110.0, np.nan, 121.0], "B": [50.0, 25.0, 50.0, 50.0]},
                        index=idx)
    r = daily_returns(wide)
    assert len(r) == 3
    assert r["A"].iloc[0] == pytest.approx(0.1)
    assert np.isnan(r["A"].iloc[1]) and np.isnan(r["A"].iloc[2])
    assert r["B"].tolist() == pytest.approx([-0.5, 1.0, 0.0])


# Exercise 5
def test_annualized_stats():
    r = pd.DataFrame({"X": [0.01, -0.01, 0.02, 0.0], "Y": [0.0, 0.001, 0.0, 0.001]})
    stats = annualized_stats(r, periods_per_year=252)
    assert list(stats.columns) == ["mean", "vol", "sharpe"]
    assert list(stats.index) == ["X", "Y"]
    assert stats.loc["X", "mean"] == pytest.approx(0.005 * 252)
    assert stats.loc["X", "vol"] == pytest.approx(np.std([0.01, -0.01, 0.02, 0.0], ddof=1)
                                                  * np.sqrt(252))
    assert stats.loc["Y", "sharpe"] == pytest.approx(stats.loc["Y", "mean"] / stats.loc["Y", "vol"])


# Exercise 6
def test_rolling_volatility():
    prices = generate_prices(periods=100)
    r = daily_returns(prices)
    vol = rolling_volatility(r, 20)
    assert vol.shape == r.shape
    assert vol.iloc[:19].isna().all().all()
    assert vol.iloc[30, 1] == pytest.approx(r.iloc[11:31, 1].std() * np.sqrt(252))


# Exercise 7
def test_resample_bars():
    ts = pd.to_datetime(["2024-03-15 09:30:10", "2024-03-15 09:30:50", "2024-03-15 09:31:20",
                         "2024-03-15 09:33:05"])
    ticks = pd.DataFrame({"price": [10.0, 12.0, 11.0, 9.0], "size": [1, 3, 2, 5]}, index=ts)
    bars = resample_bars(ticks, "1min")
    assert list(bars.columns) == ["open", "high", "low", "close", "volume", "vwap"]
    assert len(bars) == 3  # 09:32 without trades is dropped
    first = bars.iloc[0]
    assert (first["open"], first["high"], first["low"], first["close"]) == (10.0, 12.0, 10.0, 12.0)
    assert first["volume"] == 4
    assert first["vwap"] == pytest.approx((10 * 1 + 12 * 3) / 4)
    assert bars.index[2] == pd.Timestamp("2024-03-15 09:33")


# Exercise 8
def test_rolling_beta():
    rng = np.random.default_rng(3)
    market = pd.Series(rng.normal(0, 0.01, 300))
    asset = 2.0 * market + pd.Series(rng.normal(0, 0.001, 300))
    beta = rolling_beta(asset, market, 60)
    assert beta.iloc[:59].isna().all()
    assert beta.iloc[59:].between(1.9, 2.1).all()


# Exercise 9
def test_monthly_returns_and_best_performer():
    idx = pd.bdate_range("2024-01-01", "2024-02-29")
    n_jan = len(pd.bdate_range("2024-01-01", "2024-01-31"))
    n_feb = len(idx) - n_jan
    daily = pd.DataFrame(
        {
            "A": [0.01] * n_jan + [-0.01] * n_feb,
            "B": [0.0] * n_jan + [0.005] * n_feb,
        },
        index=idx,
    )
    m = monthly_returns(daily)
    assert len(m) == 2
    assert m.index[0] == pd.Timestamp("2024-01-31")
    assert m.loc["2024-01-31", "A"] == pytest.approx(1.01**n_jan - 1)
    assert m.loc["2024-02-29", "B"] == pytest.approx(1.005**n_feb - 1)
    assert best_performer_per_month(daily).tolist() == ["A", "B"]


# Exercise 10
def test_attach_quotes():
    quotes = pd.DataFrame(
        {
            "timestamp": pd.to_datetime(["2024-03-15 09:30:00", "2024-03-15 09:30:05", "2024-03-15 09:30:02", "2024-03-15 09:30:10"]),
            "symbol": ["X", "X", "Y", "X"],
            "bid": [99.0, 99.5, 49.0, 100.0],
            "ask": [101.0, 100.5, 51.0, 100.2],
        }
    )
    trades = pd.DataFrame(
        {
            "timestamp": pd.to_datetime(["2024-03-15 09:30:06", "2024-03-15 09:30:01", "2024-03-15 09:30:10", "2024-03-15 09:30:03"]),
            "symbol": ["X", "Y", "X", "Y"],
            "price": [100.5, 50.0, 100.2, 51.0],
            "size": [10, 5, 7, 1],
        }
    )
    out = attach_quotes(trades, quotes)
    assert list(out.columns[:4]) == ["timestamp", "symbol", "price", "size"]
    assert out["timestamp"].is_monotonic_increasing
    # Trade Y at 09:30:01 – no Y quote yet
    first = out.iloc[0]
    assert first["symbol"] == "Y" and np.isnan(first["bid"])
    # Trade X at 09:30:06 -> quote from 09:30:05 (99.5 / 100.5)
    row = out[(out["symbol"] == "X") & (out["price"] == 100.5)].iloc[0]
    assert (row["bid"], row["ask"], row["mid"]) == (99.5, 100.5, 100.0)
    assert row["effective_spread_bps"] == pytest.approx(100.0)
    # Same timestamp: the quote from 09:30:10 is known
    last = out.iloc[-1]
    assert last["bid"] == 100.0 and last["mid"] == pytest.approx(100.1)


# Exercise 11
def test_trade_summary():
    trades = pd.DataFrame(
        {
            "symbol": ["B", "A", "A", "B", "A"],
            "price": [20.0, 10.0, 12.0, 22.0, 11.0],
            "size": [100, 10, 30, 300, 60],
        }
    )
    s = trade_summary(trades)
    assert list(s.columns) == ["n_trades", "volume", "vwap", "high", "low"]
    assert list(s.index) == ["A", "B"]
    assert s.loc["A", "n_trades"] == 3
    assert s.loc["A", "volume"] == 100
    assert s.loc["A", "vwap"] == pytest.approx((100 + 360 + 660) / 100)
    assert s.loc["B", "high"] == 22.0 and s.loc["B", "low"] == 20.0


# Exercise 12
def test_drawdown_stats():
    s = pd.Series([100.0, 90.0, 95.0, 101.0, 100.0, 99.0, 102.0])
    stats = drawdown_stats(s)
    assert stats["max_drawdown"] == pytest.approx(0.1)
    assert stats["max_duration"] == 2
    assert isinstance(stats["max_duration"], int)
    long_dd = pd.Series([10.0, 9, 8, 7, 8, 9, 9.5, 10.5, 10])
    assert drawdown_stats(long_dd)["max_duration"] == 6
    assert drawdown_stats(pd.Series([1.0, 2.0, 3.0])) == {"max_drawdown": 0.0, "max_duration": 0}


# Exercise 13
def test_cross_sectional_rank():
    df = pd.DataFrame(
        {"A": [3.0, 1.0, np.nan], "B": [1.0, 1.0, 5.0], "C": [2.0, np.nan, np.nan],
         "D": [4.0, 2.0, np.nan]}
    )
    out = cross_sectional_rank(df)
    assert out.iloc[0].tolist() == pytest.approx([2 / 3, 0.0, 1 / 3, 1.0])
    assert out.iloc[1, 0] == pytest.approx(0.25) and out.iloc[1, 1] == pytest.approx(0.25)
    assert out.iloc[1, 3] == pytest.approx(1.0) and np.isnan(out.iloc[1, 2])
    assert out.iloc[2].isna().all()


# Exercise 14
def test_reindex_business_days():
    idx = pd.to_datetime(["2024-01-01", "2024-01-02", "2024-01-04", "2024-01-08"]).rename("date")
    df = pd.DataFrame({"A": [1.0, 2.0, 4.0, 8.0]}, index=idx)
    out = reindex_business_days(df)
    assert len(out) == 6  # Mon Jan 1 to Mon Jan 8: 6 business days
    assert out.index.name == "date"
    assert out.loc["2024-01-03", "A"] == 2.0
    assert out.loc["2024-01-05", "A"] == 4.0
    assert_series_equal(out["A"], out["A"].ffill())
