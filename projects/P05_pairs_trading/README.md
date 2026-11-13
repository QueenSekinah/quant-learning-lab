# P05 – Statistical Arbitrage: Pairs Trading (Research Project)

| | |
|---|---|
| **Difficulty** | ⭐⭐ |
| **Duration** | ~3 weeks |
| **Languages / tools** | Python, statsmodels, pandas, your backtester from P04 |
| **Phase** | 3 (after [math/07](../../basics/math/07_time_series/README.md), [finance/04](../../basics/finance/04_quant_research/README.md), [P04](../P04_backtester/README.md)) |
| **Roles** | QR ⭐⭐⭐ · QT ⭐⭐ · QD ⭐ |

## 🎯 Goal

A complete, **honest** research study on pairs trading: pair selection via cointegration, spread modeling (static vs.
Kalman filter), trading rules, a backtest with costs, robustness tests and a research memo. What is judged is **not** a high Sharpe,
but the quality of the methodology.

## 💼 Why It Matters

Stat arb is the classic business of systematic funds (D. E. Shaw, Two Sigma, Millennium pods). In an interview you can use it to show
that you test hypotheses cleanly, account for multiple testing and assess results critically.

## 🧰 Prerequisites

- [math/07_time_series](../../basics/math/07_time_series/README.md): cointegration, OU, half-life, z-score
- [math/04_statistics](../../basics/math/04_statistics/README.md): multiple testing
- [P04](../P04_backtester/README.md): the backtester (or a careful vectorized variant)

## 📋 Milestones

### M1 – Universe & hypothesis
- [ ] Choose a universe: e.g. 50–150 stocks from one sector, sector ETFs or crypto pairs. Write down your rationale
- [ ] State the **hypothesis up front** (e.g. "stocks with the same business model are cointegrated, and deviations revert within weeks")
- [ ] Fix the periods: formation, trading, and a final **holdout period** that you don't touch until the very end

### M2 – Pair selection
- [ ] Pre-filter (correlation, same industry), then the Engle-Granger test (`statsmodels.tsa.stattools.coint`) and the half-life
- [ ] **Multiple testing:** with n stocks there are n(n−1)/2 pairs! Apply Benjamini-Hochberg and show the result with and without correction
- [ ] Stability: do the pairs stay cointegrated in the next period?

### M3 – Spread & signal
- [ ] Hedge ratio static (OLS over the formation period) vs. rolling vs. **Kalman filter**
- [ ] Z-score rules: enter at |z| > 2, exit at z ≈ 0, stop at |z| > 4 or after a time limit
- [ ] Optional: optimal thresholds from the OU model

### M4 – Backtest
- [ ] Rolling formation/trading (e.g. 12 months of formation, 6 months of trading)
- [ ] Costs (spread + fees + borrow fees for the short leg), capital per pair, an overall portfolio across many pairs
- [ ] Statistics per pair and overall, turnover, holding period

### M5 – Robustness & memo
- [ ] Cost sensitivity (0–20 bp), sub-periods (incl. 2008, 2020, 2022), a parameter heatmap (thresholds × windows)
- [ ] Only now: run it once on the holdout period
- [ ] A research memo (max. 4 pages, [template](../../docs/templates/RESEARCH_MEMO_TEMPLATE.md)) with an honest conclusion: what works, what doesn't, and why?

## ✅ Definition of Done

- A reproducible run with one command, fixed seeds and data snapshots
- A memo with hypothesis, method, results *including negative ones*, robustness and outlook
- The holdout result is reported, even if it is bad

## 🚀 Extensions

- PCA-based stat arb (Avellaneda & Lee, 2010): trade the residuals against the first k factors
- The Johansen test for baskets of > 2 assets
- Intraday data: how do the half-life and costs change?
- A regime filter (e.g. don't trade during extreme market volatility)

## ⚠️ Typical Pitfalls

- Estimating the hedge ratio with data from the trading period (look-ahead!)
- Testing thousands of pairs and reporting the best ones (data snooping)
- Ignoring short-selling costs and borrow availability
- Confusing "cointegration" with correlation

## 🗣️ Afterwards, in an Interview You Can …

- explain cointegration vs. correlation precisely
- report on a complete research cycle, including what did **not** work
- explain how you control for multiple testing and overfitting

## 📚 Resources

- Gatev, Goetzmann & Rouwenhorst (2006): *"Pairs Trading: Performance of a Relative-Value Arbitrage Rule"*
- Avellaneda & Lee (2010): *"Statistical Arbitrage in the U.S. Equities Market"*
- *Algorithmic Trading* (Ernest Chan), ch. 2–4 (mean reversion, Kalman filter)
- *Pairs Trading* (Ganapathy Vidyamurthy)

## 📝 Lessons Learned *(fill in when finished)*

- What was harder than expected?
- Which assumption turned out to be wrong?
- Which 3 sentences do I say about this project in an interview?
