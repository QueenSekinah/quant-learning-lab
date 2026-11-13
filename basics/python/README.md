# 🐍 Python Track

Python is the **language of quant research**: loading data, testing hypotheses, building models, visualizing
results. As a researcher at firms like Citadel, Millennium or Two Sigma you write most of your code in
Python (NumPy/pandas/Polars). At HFT firms, too, Python is the tool for analysis, tooling and prototypes.

## Modules

| # | Module | Content | Tests | Phase | Duration |
|---|---|---|---|---|---|
| 01 | [Core](01_core/README.md) | Data types, complexity, functions, collections, recursion, DP | ✅ 14 exercises | 1 | 1–2 wks |
| 02 | [Advanced](02_advanced/README.md) | OOP, data model, generators, decorators, context managers, protocols | ✅ 9 exercises | 1 | 2 wks |
| 03 | [NumPy](03_numpy/README.md) | Vectorization, broadcasting, views, linear algebra, randomness | ✅ 15 exercises | 1 | 2 wks |
| 04 | [pandas](04_pandas/README.md) | Time series, groupby, resample, merge_asof, look-ahead bias | ✅ 14 exercises | 1 | 2–3 wks |
| 05 | [matplotlib](05_matplotlib/README.md) | Chart types, color, layouts, animation, tearsheet | 👁️ checklist | 1 | 1–2 wks |
| 06 | [scipy / statsmodels / sklearn](06_scientific/README.md) | Distributions, optimization, regression, time series, CV | ✅ 13 exercises | 2 | 2 wks |
| 07 | [Performance](07_performance/README.md) | Profiling, Numba, GIL, multiprocessing, asyncio, memory | 📝 open | 3 | 2 wks |
| 08 | [Engineering](08_engineering/README.md) | Package structure, pytest, hypothesis, mypy, ruff, CLI, CI | 📝 open | 2 | 2 wks |
| 09 | [Data](09_data/README.md) | SQL & window functions, DuckDB, Parquet, Polars, data quality | 📝 open | 2 | 2 wks |

✅ = automated tests (`pytest`) · 👁️ = reviewed with a checklist · 📝 = open-ended exercises with your own scripts

## How to Work

```powershell
# once per session: activate the virtual environment (see docs/SETUP.md)
.\.venv\Scripts\Activate.ps1          # Linux/macOS: source .venv/bin/activate

pytest basics/python/01_core          # one module
pytest basics/python -q               # all Python modules
pytest basics/python/03_numpy -k ewma # just one exercise
```

Reading the results: `passed` = solved, `failed` = implemented but wrong, `todo` = not started yet.

## What's Next?

After modules 01–05 you are ready for project [P01 – Market Data Explorer](../../projects/P01_market_data_explorer/README.md).
The math modules in [basics/math](../math/README.md) assume NumPy and matplotlib and deepen both.
