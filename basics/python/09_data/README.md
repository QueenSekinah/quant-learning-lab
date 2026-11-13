# 🗄️ Python 09 – Data: SQL, Formats, Quality

> **Goal:** Store, query and **validate** large amounts of data efficiently. Data is the raw material of every
> strategy, and bad data produces bad strategies.
> **Duration:** ~2 weeks · **Prerequisites:** [04_pandas](../04_pandas/README.md) · **Phase:** 2
> **Extra packages:** `pip install duckdb polars requests` (SQLite is built into Python)

---

## 🎯 Learning Objectives

- [ ] Write SQL confidently: `JOIN`s, `GROUP BY`/`HAVING`, CTEs and **window functions** (`LAG`, `ROW_NUMBER`, rolling sums)
- [ ] SQLite (built in) and **DuckDB** (analytical, reads Parquet directly)
- [ ] File formats: CSV vs. **Parquet** vs. Arrow/Feather vs. HDF5, plus partitioning
- [ ] **Polars** with its lazy API as a modern, fast alternative to pandas
- [ ] Loading data from APIs: rate limits, retries, caching
- [ ] **Data quality:** outliers, bad ticks, missing days, time zones, corporate actions, point-in-time data

## 📖 Theory Overview

| Topic | Key idea |
|---|---|
| Row vs. columnar format | Analyses usually read few columns over many rows. Columnar formats (Parquet) read only the columns needed and compress better |
| Partitioning | `data/trades/date=2024-03-15/symbol=AAPL/part.parquet` lets queries skip entire directories |
| Window functions | `SUM(x) OVER (PARTITION BY symbol ORDER BY ts ROWS 4 PRECEDING)` computes a rolling value in SQL. Comes up often in interviews! |
| Point-in-time | What did you *know* on day t? Fundamental data gets revised after the fact. Using the revised value is look-ahead |
| Survivorship | Datasets without delisted companies are too optimistic |
| Corporate actions | Splits and dividends change prices without any economic reason. That is why adjusted prices exist |
| Time-series databases | Widespread in industry: **kdb+/q** (banks, HFT), ClickHouse, TimescaleDB. Knowing q is a plus for some roles |

## 🧪 Exercises

| # | Exercise | ⭐ |
|---|---|---|
| 1 | **Set up a database:** generate 1M trades and 3M quotes with Python (5 symbols, 20 days) and load them into SQLite (`trades.db`). Create sensible indexes and explain your choice | ⭐ |
| 2 | **SQL drill (15 queries)** in `queries.sql`: (a) volume per symbol & day; (b) VWAP per symbol & day; (c) the 3 most traded symbols per day (`ROW_NUMBER`); (d) daily return via `LAG`; (e) 5-day moving average; (f) days on which a symbol did not trade; (g) largest trade per symbol incl. timestamp; (h) cumulative volume over the day; (i) trades above the 99 % size quantile; (j) as-of join trade→last quote (in SQLite via a correlated subquery); (k) spread statistics per hour; (l) symbol pairs that traded in the same second; (m) median trade size; (n) first and last price of the day; (o) duplicate detection | ⭐⭐ |
| 3 | **DuckDB + Parquet:** write the data as Parquet, partitioned by date. Run exercise 2 in DuckDB directly on the Parquet files (with `ASOF JOIN` there). Measure the time against SQLite and against `pandas.read_csv` | ⭐⭐ |
| 4 | **Format comparison:** the same 10⁷ rows as CSV, CSV.gz, Parquet (snappy/zstd) and Feather. A table with file size, write and read time, and read time for only 2 columns | ⭐ |
| 5 | **Polars:** implement `resample_bars`, `trade_summary` and `attach_quotes` from [04_pandas](../04_pandas/README.md) with the Polars lazy API (`scan_parquet`, `group_by_dynamic`, `join_asof`). Check equality with pandas and compare the runtime | ⭐⭐⭐ |
| 6 | **Data quality report:** the function `quality_report(df)` flags duplicates, non-monotonic timestamps, prices ≤ 0, jumps > 10σ, "stale" prices (unchanged for N periods), missing trading days and spread < 0 (*crossed market*). Apply it to real data | ⭐⭐ |
| 7 | **API downloader:** load public data (e.g. crypto klines from [data.binance.vision](https://data.binance.vision/) or macro data from [FRED](https://fred.stlouisfed.org/)) with `requests`. This includes retries with exponential backoff, rate limiting and a local Parquet cache. A second run must not download anything again | ⭐⭐ |
| 8 | **Bad tick filter:** deliberately inject errors into synthetic ticks (price × 10, price = 0, swapped bid/ask). Build a filter that detects them without removing real large moves. Measure precision and recall | ⭐⭐⭐ |

## ✍️ Comprehension Questions

1. What is the difference between `WHERE` and `HAVING`? Between `INNER`, `LEFT` and `FULL OUTER JOIN`?
2. What does an index do, and when does it hurt? (Write performance, storage)
3. Why is Parquet faster than CSV for analyses? Name three reasons.
4. What is point-in-time data, and why is it crucial for fundamental strategies?
5. How do you detect a stock split in raw data automatically?
6. How would you store 5 years of tick data for 3000 stocks so that you can quickly query (a) one day for all stocks and (b) one stock over all days?

## 📚 Resources

- [SQLBolt](https://sqlbolt.com/) (interactive introduction) and [window functions explained](https://www.sqlite.org/windowfunctions.html)
- [DuckDB docs](https://duckdb.org/docs/), especially Parquet and ASOF JOIN
- [Polars User Guide](https://docs.pola.rs/)
- *Designing Data-Intensive Applications* (Kleppmann), chapter 3 (storage & retrieval)
- [Q for Mortals](https://code.kx.com/q4m3/) (kdb+/q, free), optional for the curious

## ✅ Completion Checklist

- [ ] All 15 SQL queries run and are commented
- [ ] Format comparison as a table in your notes
- [ ] `quality_report` exists and later moves into `quantlib` ([08_engineering](../08_engineering/README.md))
- [ ] Comprehension questions answered
