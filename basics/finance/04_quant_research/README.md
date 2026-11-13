# 🔍 Finance 04 – Quant Research: From Signal to Strategy

> **Goal:** Master the research process of a systematic fund: hypothesis, signal, normalization, evaluation (IC),
> portfolio construction, costs, **honest** validation. This is the daily work of quant researchers at Millennium, Citadel GQS,
> Two Sigma, D. E. Shaw or RenTech. The difference between good and bad research almost never lies in the model, but in
> **data hygiene and self-criticism**.
> **Duration:** ~3–4 weeks · **Prerequisites:** [python/04_pandas](../../python/04_pandas/README.md), [math/04_statistics](../../math/04_statistics/README.md), [03_portfolio_risk](../03_portfolio_risk/README.md) · **Phase:** 3
> **Files:** [`ex_research.py`](ex_research.py) · [`test_ex_research.py`](test_ex_research.py) · template: [research memo](../../../docs/templates/RESEARCH_MEMO_TEMPLATE.md)

```powershell
pytest basics/finance/04_quant_research
```

---

## 🎯 Learning Objectives

- [ ] The research cycle: **hypothesis → data → signal → evaluation → portfolio → costs → out-of-sample → memo**
- [ ] Alpha vs. beta, factors (momentum, value, carry, quality, low vol, reversal) and their economic rationale
- [ ] Signal evaluation: IC, IR, quantile portfolios, decay across horizons, turnover, capacity
- [ ] **Fundamental law of active management:** IR ≈ IC · √breadth
- [ ] Neutralization (market, sector, size), cross-sectional vs. time-series signals
- [ ] The **seven deadly sins** of backtesting (see below)
- [ ] Validation: walk-forward, purged k-fold with embargo, the deflated Sharpe ratio, haircuts for multiple testing
- [ ] Communicate results in a short, honest **research memo**

## 📖 The Seven Deadly Sins of Backtesting

| # | Sin | Example | Remedy |
|---|---|---|---|
| 1 | **Look-ahead bias** | Using today's close as the signal *and* for today's execution | Lag signals by 1 period, point-in-time data |
| 2 | **Survivorship bias** | Testing only stocks that exist today | Datasets including delisted companies |
| 3 | **Data snooping / overfitting** | Testing 500 parameter combinations and reporting the best | Fix hypotheses in advance, deflated Sharpe, a true holdout period |
| 4 | **Ignoring transaction costs** | 100 % daily turnover with a 2 bp edge | Model spread, fees and impact, cap turnover |
| 5 | **Leakage in CV** | Random k-fold with overlapping 20-day labels | Purging & embargo |
| 6 | **Storytelling** | First the result, then the rationale | Write down the economic intuition *before* the test |
| 7 | **Regime blindness** | Tested only during a bull market | Look at sub-periods and crises (2008, 2020, 2022) separately |

## 🧪 Coding Exercises (with tests) → `ex_research.py`

| # | Function(s) | ⭐ |
|---|---|---|
| 1 | `forward_returns` (aligning labels correctly) | ⭐ |
| 2 | `cross_sectional_zscore`, `winsorize_cross_section` | ⭐⭐ |
| 3 | `information_coefficient`, `ic_summary` | ⭐⭐ |
| 4 | `quantile_returns` | ⭐⭐ |
| 5 | `long_short_weights`, `turnover`, `backtest_returns` (without look-ahead, with costs) | ⭐⭐ |
| 6 | `neutralize` | ⭐⭐⭐ |
| 7 | `purged_kfold_splits` | ⭐⭐⭐ |
| 8 | `expected_max_sharpe` | ⭐⭐ |

## 📊 Research Exercises → `research/` (notebook or scripts + memo)

1. **Replicate the momentum factor** ⭐⭐⭐ – Load the monthly returns of the Fama-French momentum portfolios from the
   [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), or build 12-1 momentum
   on your own stock data. Cumulative long-short return, Sharpe by decade, drawdowns (the 2009 momentum crash!). Write a 1-page memo.
2. **IC decay** ⭐⭐ – For a signal of your choice: the mean IC for horizons of 1, 2, 5, 10, 21 days. How fast does the information "decay"?
   What does that mean for the holding period and the costs?
3. **Cost sensitivity** ⭐⭐ – Net Sharpe vs. costs (0–20 bp) for different rebalancing frequencies. Where is the break-even?
4. **Overfitting experiment** ⭐⭐⭐ – Create a moving-average crossover strategy with 400 parameter combinations on random data. Compare the
   best in-sample Sharpe with `expected_max_sharpe(400)` and with the out-of-sample result. Write the result down in 5 sentences.
5. **Fundamental law** ⭐⭐ – Simulate signals with IC = 0.02 at a breadth of 10, 100 and 1000 assets. Confirm IR ≈ IC·√N empirically. Why do
   stat-arb funds love broad universes?

## ✍️ Comprehension Questions

1. A signal has a mean IC of 0.03. Is that good? What does the answer depend on?
2. Why is a long-short portfolio "market-neutral"? Is a dollar-neutral portfolio automatically beta-neutral?
3. What is the difference between a cross-sectional and a time-series momentum signal?
4. Why does purged k-fold not break the temporal order, even though it also trains on "future" data? When is it still problematic?
5. You have a strategy with a backtest Sharpe of 3. Name 8 checks before you show it to anyone.
6. What is a strategy's capacity, and how do you estimate it roughly?
7. Why is the economic rationale more important than statistical significance for many signals?

## 📚 Resources

- *Advances in Financial Machine Learning* (Marcos López de Prado), chapters 3, 4, 7, 11–14. **Read it critically**, but it is a must
- *Active Portfolio Management* (Grinold & Kahn), the fundamental law, IC and alpha forecasting
- *Finding Alphas* (Igor Tulchinsky et al., WorldQuant), what alpha research looks like in practice
- *Quantitative Equity Portfolio Management* (Qian, Hua, Sorensen)
- *Efficiently Inefficient* (Lasse Heje Pedersen), hedge fund strategies with interviews
- Harvey, Liu & Zhu (2016) and Bailey et al.: *"Pseudo-Mathematics and Financial Charlatanism"*
- [Quantpedia](https://quantpedia.com/) (a strategy encyclopedia), [SSRN](https://www.ssrn.com/) and [arXiv q-fin](https://arxiv.org/archive/q-fin) for papers

## ✅ Completion Checklist

- [ ] `pytest basics/finance/04_quant_research` → all green
- [ ] Research exercises 1 and 4, each with a memo (use the template!)
- [ ] List the seven deadly sins from memory, with an example for each
- [ ] Comprehension questions answered
