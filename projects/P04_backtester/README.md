# P04 – Event-Driven Backtester (Python)

| | |
|---|---|
| **Difficulty** | ⭐⭐ |
| **Duration** | ~3–4 weeks |
| **Languages / tools** | Python (dataclasses, protocols, pandas, NumPy), pytest, TOML configuration |
| **Phase** | 2 (after [python/02](../../basics/python/02_advanced/README.md), [python/08](../../basics/python/08_engineering/README.md), [finance/03](../../basics/finance/03_portfolio_risk/README.md)) |
| **Roles** | QR ⭐⭐⭐ · QT ⭐⭐ · QD ⭐⭐ |

## 🎯 Goal

A cleanly designed, **event-driven** backtesting framework that structurally prevents look-ahead, models realistic costs
and produces professional analyses. It becomes the platform for [P05](../P05_pairs_trading/README.md) and [P11](../P11_ml_alpha_pipeline/README.md).

## 💼 Why It Matters

Almost every quant firm has its own backtesting infrastructure, and interviewers like to ask: "How would you build a backtester?
How do you prevent look-ahead?" A framework you built yourself shows software design (interfaces, extensibility, tests) **and**
research hygiene.

## 🧰 Prerequisites

- [python/02_advanced](../../basics/python/02_advanced/README.md): `EventBus`, the `Strategy` protocol, `Portfolio` – the direct template
- [python/08_engineering](../../basics/python/08_engineering/README.md): package structure, tests, configuration
- [finance/03](../../basics/finance/03_portfolio_risk/README.md) and [finance/04](../../basics/finance/04_quant_research/README.md): metrics, costs

## 📋 Milestones

### M1 – Architecture
- [ ] Events as dataclasses: `MarketEvent`, `SignalEvent`, `OrderEvent`, `FillEvent`
- [ ] Components behind protocols: `DataHandler`, `Strategy`, `Portfolio`, `ExecutionHandler`, `RiskManager`
- [ ] An event loop with a queue. `docs/ARCHITECTURE.md` with a diagram (Mermaid)

### M2 – Data without look-ahead
- [ ] The `DataHandler` reads bars from Parquet ([P01](../P01_market_data_explorer/README.md)) and hands out **only** data up to the current time
- [ ] A test that *proves* that a strategy cannot see future bars

### M3 – Portfolio, execution, costs
- [ ] Positions, cash, mark-to-market, realized and unrealized PnL (FIFO)
- [ ] Execution models: fill at the next open, spread costs, fixed bps, a volume participation limit (max. x % of daily volume)
- [ ] Interchangeable fee and slippage models

### M4 – Strategies
- [ ] Moving-average crossover, mean reversion (z-score), cross-sectional momentum (top/bottom decile)
- [ ] Position sizing: fixed, vol targeting, equal weight
- [ ] Parameters from `config.toml`

### M5 – Analysis & validation
- [ ] Tearsheet (reused from [python/05 exercise 11](../../basics/python/05_matplotlib/README.md)): equity, drawdown, monthly heatmap, turnover, exposure
- [ ] A trade list and a statistics table
- [ ] **Cross-check:** implement the same simple strategy in vectorized form as well. Both results must match
- [ ] A walk-forward runner (optimize parameters in window A, test in window B, roll forward)

## ✅ Definition of Done

- The vectorized and the event-driven backtest produce the same equity curve (up to rounding)
- A look-ahead test exists and passes
- Tests ≥ 80 %, README (in English) with an architecture diagram and an example tearsheet

## 🏗️ Suggested Structure

```
P04_backtester/
├── pyproject.toml
├── src/bt/
│   ├── events.py  data.py  strategy.py  portfolio.py  execution.py  risk.py
│   ├── engine.py  analytics.py  tearsheet.py  walkforward.py
│   └── strategies/ (ma_cross.py, mean_reversion.py, momentum.py)
├── configs/
├── tests/
└── docs/ARCHITECTURE.md
```

## 🚀 Extensions

- Intraday bars and multiple assets with different trading hours
- Monte Carlo permutation of the trade order to estimate the drawdown distribution
- Numba acceleration of the core loop, parallel parameter sweeps
- Short-selling costs (borrow fees), dividends, corporate actions

## ⚠️ Typical Pitfalls

- Computing the signal at the close **and** executing at that same close
- Sizing positions with tomorrow's price
- Forgetting costs or assuming unrealistically low ones
- "Improving" the backtest until it looks good. That is overfitting through yourself!

## 🗣️ Afterwards, in an Interview You Can …

- design the architecture of a backtester on the whiteboard
- name 7 ways in which backtests lie, and how your framework prevents them
- justify design decisions (event-driven vs. vectorized) with their pros and cons

## 📚 Resources

- *Successful Algorithmic Trading* (Michael Halls-Moore), the chapters on the event-driven backtester
- *Advances in Financial Machine Learning* (López de Prado), ch. 11–13 (backtesting dangers)
- *Systematic Trading* (Robert Carver), position sizing and costs

## 📝 Lessons Learned *(fill in when finished)*

- What was harder than expected?
- What would I do differently next time?
- Which 3 sentences do I say about this project in an interview?
