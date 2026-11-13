# 🐼 Python 04 – pandas

> **Goal:** Process time series and tables quickly, correctly and without look-ahead bias.
> In research you spend a large part of your time on data, not on models.
> **Duration:** ~2–3 weeks · **Prerequisites:** [03_numpy](../03_numpy/README.md) · **Phase:** 1
> **Files:** [`ex_pandas.py`](ex_pandas.py) · [`test_ex_pandas.py`](test_ex_pandas.py)

```powershell
pytest basics/python/04_pandas
```

There are two data generators for experimenting:

```python
from ex_pandas import generate_prices, generate_ticks
prices = generate_prices()      # 4 stocks, 3 years, business days
ticks = generate_ticks()        # 5000 trades from one trading day
```

---

## 🎯 Learning Objectives

- [ ] `Series`, `DataFrame`, `Index` and above all `DatetimeIndex`
- [ ] Selection with `loc` / `iloc` / boolean masks. Understand Copy-on-Write (pandas ≥ 3)
- [ ] Missing data: `isna`, `ffill(limit=...)`, `dropna`. When filling is dangerous
- [ ] Long vs. wide format: `pivot`, `melt`, `stack`/`unstack`
- [ ] `groupby` (split-apply-combine), named aggregation, `transform`
- [ ] Time series: `resample`, `rolling`, `expanding`, `ewm`, `shift`
- [ ] Joins: `merge`, `concat` and **`merge_asof`**, the as-of join for tick data
- [ ] Time zones: `tz_localize` / `tz_convert`, daylight-saving pitfalls
- [ ] Recognize and avoid **look-ahead bias**

## 📖 Theory Overview

| Topic | Key idea |
|---|---|
| Index alignment | Operations align on the **index**, not on position. `a + b` with different dates produces NaN |
| Long vs. wide | Long format (`date, symbol, value`) is suited for storage and databases. Wide format (date × symbol) is suited for vectorized computation |
| `shift(1)` | Brings **yesterday's** value into today's row. `shift(-1)` brings in the future – look-ahead danger! |
| `resample` vs. `rolling` | `resample` changes the frequency (days to months). `rolling` keeps the frequency and uses a sliding window |
| As-of join | Matches each trade with the last quote **before** the trade. With `direction="forward"` that is look-ahead |
| Copy-on-Write | The default since pandas 3. `df["a"][0] = 1` no longer has any effect; the correct form is `df.loc[0, "a"] = 1` |
| `ddof` | In pandas `std()` defaults to ddof=1, in NumPy to ddof=0. A classic source of errors |
| Performance | Vectorized methods often beat `.apply(lambda ...)` by a factor of a hundred |

## 🧪 Coding Exercises (with tests) → `ex_pandas.py`

| # | Function | Topic | ⭐ |
|---|---|---|---|
| 1 | `to_wide` | `pivot`, `to_datetime` | ⭐ |
| 2 | `load_prices_csv` | `read_csv` | ⭐ |
| 3 | `clean_prices` | Duplicates, `ffill(limit)`, `dropna` | ⭐⭐ |
| 4 | `daily_returns` | `shift`, NaN discipline | ⭐ |
| 5 | `annualized_stats` | Reductions, annualization, Sharpe | ⭐⭐ |
| 6 | `rolling_volatility` | `rolling` | ⭐ |
| 7 | `resample_bars` | Ticks to OHLCV bars with VWAP | ⭐⭐ |
| 8 | `rolling_beta` | `rolling().cov()` | ⭐⭐ |
| 9 | `monthly_returns`, `best_performer_per_month` | `resample("ME")`, compounding, `idxmax` | ⭐⭐ |
| 10 | `attach_quotes` | **`merge_asof`**, effective spread | ⭐⭐⭐ |
| 11 | `trade_summary` | `groupby` + named aggregation | ⭐⭐ |
| 12 | `drawdown_stats` | `cummax`, group IDs via `cumsum` | ⭐⭐⭐ |
| 13 | `cross_sectional_rank` | Row-wise ranks, the basis of factor models | ⭐⭐ |
| 14 | `reindex_business_days` | Calendars, `reindex` | ⭐ |

## 📊 Visualization Exercises → `plots.py`, output to `figures/`

1. **Rebasing:** All prices from `generate_prices()` normalized to 100 in one plot.
2. **Volatility regimes:** Rolling 21-day and 63-day volatility of one asset on top of each other.
3. **Monthly returns heatmap:** Years as rows, months as columns, color for the return and the values as text in the cells. This chart appears in every strategy report.
4. **Intraday:** Build 5-minute bars from `generate_ticks()`, close line on top and volume bars below (`sharex=True`).

## 🎯 Bonus Exercises

1. **Real data** ⭐⭐ – Load prices for 10 stocks (e.g. via [Stooq](https://stooq.com/db/h/) CSVs or `yfinance`).
   Apply all functions of this module to them. What is different compared to synthetic data?
2. **Stock splits** ⭐⭐ – Simulate a 2:1 split in the raw prices. Detect it automatically via
   returns close to −50 %. Then explain what "adjusted close" means and why backtests need adjusted prices.
3. **Time zones** ⭐⭐ – Localize `generate_ticks()` as `America/New_York` and convert to `Europe/Berlin`.
   How large is the time difference in mid-March, and how large in mid-April? *(Hint: the US and the EU switch their clocks on different days.)*
4. **apply vs. vectorized** ⭐ – For 10⁶ rows, compute `price * size` once with `.apply(axis=1)` and once
   vectorized. Measure the factor.
5. **Survivorship bias** ✍️ – Why is a backtest from 2010 until today using *today's* S&P 500 members
   too optimistic? How would you set it up correctly?

## ✍️ Comprehension Questions

1. `loc` vs. `iloc`: what does `df.loc["2024-01"]` return for a DatetimeIndex?
2. What is chained assignment, and why does it have no effect under Copy-on-Write?
3. Name five ways **look-ahead bias** can sneak into pandas code.
   *(e.g. `shift(-1)`, `fillna(df.mean())` over the whole series, a forward `merge_asof`, normalizing with statistics over the whole period, resampling labels)*
4. Why does `merge_asof` need sorted data? What is the complexity of the algorithm?
5. `groupby(...).transform` vs. `groupby(...).agg`: what is the difference in the shape of the result?
6. How do `mean`, `sum` and `std` handle NaN values? When is that dangerous?
7. Why are timestamps stored internally in UTC?

## 📚 Resources

- *Python for Data Analysis* (McKinney, [free online](https://wesmckinney.com/book/)), ch. 5–11. The author created pandas
- [pandas User Guide: Time series](https://pandas.pydata.org/docs/user_guide/timeseries.html)
- [Modern pandas](https://tomaugspurger.net/posts/modern-1-intro/) (Tom Augspurger): method chaining & idioms
- [Copy-on-Write in pandas](https://pandas.pydata.org/docs/user_guide/copy_on_write.html)

## ✅ Completion Checklist

- [ ] `pytest basics/python/04_pandas` → all green
- [ ] 4 visualizations saved
- [ ] Bonus 1 (real data) done – then you are ready for [P01](../../../projects/P01_market_data_explorer/README.md)
- [ ] Comprehension questions answered
