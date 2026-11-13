# P01 – Market Data Explorer

| | |
|---|---|
| **Difficulty** | ⭐ (starter project) |
| **Duration** | ~2 weeks |
| **Languages / tools** | Python, pandas, NumPy, matplotlib, Parquet |
| **Phase** | 1 (after [python/01–05](../../basics/python/README.md)) |
| **Roles** | QR ⭐⭐ · QT ⭐ · QD ⭐ |

## 🎯 Goal

A command-line tool that loads real price data, cleans it, analyzes it and produces a **reproducible report** with
statistics and charts. At the end you have clean data and reusable code for all further projects.

## 💼 Why It Matters

Every research day starts with data: loading, checking, understanding. Interviewers want to see that you can handle **real, dirty data**
(splits, gaps, time zones, outliers) and that your code is more than a notebook mess.

## 🧰 Prerequisites

- [python/04_pandas](../../basics/python/04_pandas/README.md), [python/05_matplotlib](../../basics/python/05_matplotlib/README.md)
- Helpful: [python/09_data](../../basics/python/09_data/README.md) (Parquet, data quality)

## 📋 Milestones

### M1 – Getting the data
- [ ] A downloader for daily data (OHLCV) of ≥ 20 stocks/ETFs over ≥ 10 years (e.g. Stooq CSVs or `yfinance`). Fallback: synthetic data
- [ ] A local **Parquet cache**: a second run downloads nothing
- [ ] A configurable ticker list (`config.toml`)

### M2 – Data quality & cleaning
- [ ] A quality report per ticker: gaps, duplicates, zero prices, jumps > 10σ, "stale" prices
- [ ] Adjusted prices (adjusted close), simple and log returns
- [ ] Document every decision (why ffill with a limit? why this outlier criterion?)

### M3 – Analyses
- [ ] A statistics table: annualized return and vol, Sharpe, Sortino, max drawdown, skewness, kurtosis, beta to the index
- [ ] Rolling volatility and rolling correlation to the index
- [ ] A correlation matrix, **hierarchically clustered** (`scipy.cluster.hierarchy`) so that groups become visible
- [ ] Distribution analysis: histogram + QQ plot, normality tests

### M4 – Visualization
- [ ] A tearsheet per ticker (price, drawdown, return histogram, monthly returns heatmap)
- [ ] A universe overview: return-risk scatter, clustered correlation heatmap
- [ ] All charts follow the [checklist](../../basics/python/05_matplotlib/README.md#-checklist-good-charts)

### M5 – Report & CLI
- [ ] `python -m explorer report --config config.toml` produces a Markdown or HTML report with all charts
- [ ] Tests (pytest) for cleaning and statistics, logging, clean error messages

## ✅ Definition of Done

- One command produces the complete report from an empty environment (after `pip install`)
- ≥ 80 % test coverage of the core logic
- README (in English) with an example chart and 3 interesting observations from the data

## 🏗️ Suggested Structure

```
P01_market_data_explorer/
├── README.md
├── pyproject.toml
├── config.toml
├── src/explorer/
│   ├── __main__.py      # CLI
│   ├── download.py
│   ├── quality.py
│   ├── analytics.py
│   ├── plots.py
│   └── report.py
├── tests/
└── reports/             # output (don't commit, except one example)
```

## 🚀 Extensions

- An interactive dashboard with Plotly Dash or Streamlit
- PCA of the returns: how much does the "market" factor explain over time?
- Regime detection via rolling vol quantiles or a hidden Markov model
- Crypto data (24/7 trading!) for comparison: what changes about annualization?

## ⚠️ Typical Pitfalls

- Unadjusted prices produce "crashes" on split days
- `pct_change` across gaps mixes multi-day with single-day returns
- Annualizing with 252 for data that is not daily
- Time zones and holidays of different exchanges when merging

## 🗣️ Afterwards, in an Interview You Can …

- explain how you ensure data quality, with concrete examples of problems you found
- compute and interpret Sharpe, drawdown and beta with confidence
- justify why clustered correlations are useful

## 📚 Resources

- *Python for Data Analysis* (McKinney), ch. 11 (time series)
- [pandas Time series](https://pandas.pydata.org/docs/user_guide/timeseries.html)

## 📝 Lessons Learned *(fill in when finished)*

- What was harder than expected?
- What would I do differently next time?
- Which 3 sentences do I say about this project in an interview?
