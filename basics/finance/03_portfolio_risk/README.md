# ⚖️ Finance 03 – Portfolio Theory & Risk Management

> **Goal:** Measure return and risk correctly, combine portfolios optimally and know when the theory breaks down in practice.
> Multi-manager funds like Millennium or Citadel live on strict risk management: every portfolio manager has hard drawdown and
> exposure limits. If you don't master the metrics, you cannot judge a strategy.
> **Duration:** ~2–3 weeks · **Prerequisites:** [math/01](../../math/01_linear_algebra/README.md), [math/02](../../math/02_calculus_optimization/README.md), [math/04](../../math/04_statistics/README.md) · **Phase:** 2
> **Files:** [`ex_portfolio.py`](ex_portfolio.py) · [`test_ex_portfolio.py`](test_ex_portfolio.py)

```powershell
pytest basics/finance/03_portfolio_risk
```

---

## 🎯 Learning Objectives

- [ ] Returns: simple vs. log, aggregation over time (log) and across assets (simple), annualization and the √T rule including its limits
- [ ] Metrics: Sharpe, Sortino, Calmar, max drawdown, information ratio, hit rate, turnover
- [ ] CAPM, beta, alpha. Factor models (Fama-French, momentum, quality, low vol)
- [ ] **Mean-variance** (Markowitz): the frontier, the tangency portfolio, the capital market line
- [ ] Why Markowitz is unstable in practice: estimation error in μ (!), conditioning of Σ. Remedies: shrinkage, constraints, Black-Litterman
- [ ] Risk measures: volatility, **VaR**, **CVaR/expected shortfall**, stress tests, drawdown limits
- [ ] Risk budgeting: risk contributions, **risk parity**, volatility targeting
- [ ] The Kelly criterion for portfolios, leverage

## 📖 Theory Overview

| Concept | Formula / idea | Practical note |
|---|---|---|
| Log return | ln(P_t/P_{t−1}), additive over time | Simple returns are additive across assets (portfolio = Σwᵢrᵢ) |
| Sharpe | E[r − r_f] / σ · √252 | An annualized Sharpe of 1 is good, 2 very good, > 3 in a backtest suspicious |
| Max drawdown | the largest decline from a peak | Often more important to investors than vol. Pods get shut down after certain drawdowns |
| Frontier | σ²(m) = (Am² − 2Bm + C)/D | Small changes in μ produce huge changes in the weights |
| VaR(α) | the loss that is not exceeded with probability 1 − α | Says nothing about the size of the loss *beyond* the VaR |
| CVaR | E[loss \| loss > VaR] | A coherent risk measure, the Basel standard |
| Risk parity | every asset contributes the same amount of risk | Needs no return forecasts and is therefore robust |
| Kelly | w* = Σ⁻¹(μ − r_f) | Full Kelly is very aggressive; practitioners use ¼ to ½ |

## 🧪 Coding Exercises (with tests) → `ex_portfolio.py`

| # | Function(s) | ⭐ |
|---|---|---|
| 1 | `annualize_return`, `annualize_vol` | ⭐ |
| 2 | `sharpe_ratio`, `sortino_ratio`, `max_drawdown`, `calmar_ratio` | ⭐⭐ |
| 3 | `beta_alpha` | ⭐ |
| 4 | `portfolio_stats`, `frontier_weights`, `efficient_frontier` | ⭐⭐⭐ |
| 5 | `historical_var`, `historical_cvar`, `parametric_var` | ⭐⭐ |
| 6 | `risk_contributions`, `risk_parity_weights` | ⭐⭐⭐ |
| 7 | `shrink_covariance` | ⭐⭐ |
| 8 | `kelly_weights` | ⭐⭐ |

## 📊 Visualization Exercises → `plots.py`

1. **Efficient frontier** ⭐⭐ – 5000 random long-only portfolios as a point cloud (color = Sharpe), the analytical frontier, the GMV portfolio,
   the tangency portfolio and the capital market line.
2. **The instability of Markowitz** ⭐⭐⭐ – Estimate μ and Σ from 3 years of simulated data (true parameters known) and repeat this 50 times.
   Plot the 50 estimated frontiers against the true one, and the spread of the tangency weights (box plots). Then with shrinkage. What changes?
3. **Underwater chart** ⭐ – The drawdown curve (area below 0) of a strategy with the max drawdown and the longest recovery time marked.
4. **VaR vs. CVaR with fat tails** ⭐⭐ – Histograms of normal and t(3) returns with the same vol. Mark VaR₉₉ and CVaR₉₉ of both distributions.
5. **Risk contributions** ⭐⭐ – Stacked bars of the risk contributions for equal weight, inverse vol, risk parity and min variance.
6. **Kelly leverage** ⭐⭐ – Expected log growth rate vs. the fraction of full Kelly (0…3). Simulated paths for ½, 1 and 2 Kelly with drawdown statistics.

## ✍️ Theory & Derivations (on paper)

1. Show: the log return over n periods is the sum of the individual log returns. Why does this not hold for simple returns?
2. Derive the frontier weights w(m) using two Lagrange multipliers.
3. Show the Euler decomposition Σᵢ wᵢ ∂σ_p/∂wᵢ = σ_p.
4. Why is VaR not subadditive? Construct an example with two bonds with default risk.
5. How does a strategy's Sharpe ratio change if you lever it 2×? And the Kelly growth rate?

## 🎯 Interview Questions

1. Strategy A: Sharpe 1.5 at 5 % vol. Strategy B: Sharpe 1.0 at 20 % vol. Which one do you take?
2. Two strategies with Sharpe 1 and correlation 0: what is the Sharpe of the combination (equal risk)? With correlation 0.5? *(√2 ≈ 1.41 and √(2/1.5) ≈ 1.15)*
3. Why is √T scaling of volatility wrong for autocorrelated returns?
4. What is the difference between VaR and expected shortfall? Which one would you use for a risk limit?
5. Why does an equal-weight portfolio often perform better out-of-sample than an optimized mean-variance portfolio?
6. A portfolio manager lost 8 % in one month. As a risk manager, how do you decide whether to cut their risk?

## 📚 Resources

- *Active Portfolio Management* (Grinold & Kahn), **the** book on quantitative portfolio management
- *Quantitative Portfolio Management* (Michael Isichenko), very practical (hedge fund perspective)
- *Systematic Trading* (Robert Carver), vol targeting, position sizing, Kelly in practice
- *Expected Returns* (Antti Ilmanen), factors and premia
- Ledoit & Wolf (2004): *"Honey, I Shrunk the Sample Covariance Matrix"*
- DeMiguel, Garlappi & Uppal (2009): *"Optimal Versus Naive Diversification"* (1/N vs. Markowitz)

## ✅ Completion Checklist

- [ ] `pytest basics/finance/03_portfolio_risk` → all green
- [ ] Visualizations 1, 2 and 5
- [ ] Derivations 2 and 3 on paper
- [ ] Interview questions answered
