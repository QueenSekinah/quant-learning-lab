# 🎲 Math 03 – Probability

> **Goal:** Probability becomes your second native language. It is **the most important math topic** for trading
> and research interviews at Jane Street, Optiver, SIG, Citadel & co. Almost every interview round contains
> expected-value, Bayes and Markov-chain questions.
> **Duration:** ~3–4 weeks (and daily practice afterwards) · **Prerequisites:** [python/03_numpy](../../python/03_numpy/README.md) · **Phase:** 1
> **Files:** [`ex_probability.py`](ex_probability.py) · [`test_ex_probability.py`](test_ex_probability.py)

```powershell
pytest basics/math/03_probability
```

**Working principle:** First solve it on paper, then implement it exactly, then confirm it by simulation.

---

## 🎯 Learning Objectives

- [ ] Conditional probability, independence, **Bayes' theorem**
- [ ] Random variables, expectation, **linearity of expectation** (the most powerful trick there is)
- [ ] Variance, covariance, correlation, Var(aX + bY)
- [ ] The standard distributions and how they relate (Bernoulli → binomial → Poisson. Geometric ↔ exponential. Normal → lognormal)
- [ ] **Law of total expectation** and first-step analysis (Markov chains)
- [ ] Law of large numbers, central limit theorem
- [ ] Martingales & optional stopping (gambler's ruin)
- [ ] Order statistics, minimum/maximum of random variables
- [ ] The Kelly criterion and log utility

## 📖 Theory Overview: the Toolbox

| Tool | When to use it | Example |
|---|---|---|
| Linearity: E[ΣXᵢ] = ΣE[Xᵢ] | Counting problems. Holds **without** independence too! | Expected number of fixed points of a permutation = 1 |
| Indicator variables | "How many … on average?" | Expected number of distinct faces in 6 die rolls |
| First-step analysis | "How long does it take on average until …?" | E[tosses until HH] = 6 |
| Symmetry | When all cases are equivalent | The last passenger gets their own seat with P = 1/2 |
| Bayes | "Given that … was observed" | Positive test: how likely is the disease? |
| Complement | "At least one" | Birthday problem |
| Optional stopping | Fair games with a stopping rule | Gambler's ruin: P = i/N |
| Memorylessness | Exponential and geometric distributions | The waiting-time (bus) paradox |

## 🧪 Coding Exercises (with tests) → `ex_probability.py`

| # | Function(s) | ⭐ |
|---|---|---|
| 1 | `n_choose_k`, `binomial_pmf` | ⭐ |
| 2 | `birthday_exact`, `birthday_simulation` | ⭐⭐ |
| 3 | `monty_hall` | ⭐ |
| 4 | `expected_tosses_until`, `simulate_tosses_until` | ⭐⭐⭐ |
| 5 | `gamblers_ruin` | ⭐⭐ |
| 6 | `coupon_collector_expected`, `coupon_collector_simulation` | ⭐ |
| 7 | `bayes_posterior`, `beta_posterior` | ⭐ |
| 8 | `expected_max_of_dice` | ⭐⭐ |
| 9 | `kelly_fraction`, `simulate_kelly` | ⭐⭐⭐ |
| 10 | `inverse_transform_exponential`, `box_muller` | ⭐⭐ |

## 📊 Visualization Exercises → `plots.py`

1. **Central limit theorem** ⭐⭐ – A 3×4 grid: rows = uniform, exponential, Bernoulli(0.1); columns = n = 1, 2, 5, 30.
   Each panel shows the histogram of the standardized mean of n draws with the N(0,1) density. Where is convergence slowest, and why (skewness)?
2. **Law of large numbers** ⭐ – 20 paths of the running mean of die rolls over n = 1…10⁴ (log x) with the band 3.5 ± 2σ/√n.
3. **Monte Carlo π** ⭐ – Left: 5000 points in the unit square, colored inside/outside. Right: error vs. n (log-log) with slope −½.
4. **Birthday curve** ⭐ – P(collision) for n = 1…80, exact as a line and simulated as points, with a marker at n = 23.
   Second curve: how many people do you need for 50 % with d = 365 vs. d = 10⁶ "days"? (≈ 1.18√d. Hash collisions!)
5. **Kelly criterion** ⭐⭐⭐ – (a) Expected log growth g(f) = p ln(1+fb) + (1−p) ln(1−f) vs. f for p = 0.55, 0.6, 0.7 with f* marked.
   (b) 20 log-wealth paths each for f = ½f*, f* and 2f*. (c) Histogram of final wealth. Why do professionals often play "half Kelly"?
6. **Bayes live** ⭐⭐ – A coin with unknown p = 0.7. Plot the beta posterior density after 0, 1, 5, 20, 100 and 1000 tosses
   (small multiples or an animation). Prior Beta(1,1) vs. Beta(20,20): how strongly does the prior pull?
7. **Galton board** ⭐ – Simulate 10,000 balls through 12 rows. The histogram overlaid with the binomial PMF – the CLT you can touch.
8. **Distribution zoo** ⭐ – A 2×4 grid with the PDF/PMF and CDF of binomial, Poisson, geometric, exponential, normal, lognormal, t(3) and beta.
   Keep the design consistent (style module from [python/05](../../python/05_matplotlib/README.md)).

## ✍️ Theory & Derivations (on paper)

1. Derive E[tosses until HH] = 6 and E[until HT] = 4 by first-step analysis. Why do they differ, even though both patterns are equally likely?
2. Prove with indicator variables: a random permutation of n elements has exactly 1 fixed point on average.
3. Derive Kelly: maximize E[log W] over f.
4. Show the memorylessness of the exponential distribution: P(X > s + t | X > s) = P(X > t).
5. Derive the gambler's ruin formula via a martingale (optional stopping) **and** via a recurrence relation.
6. Why is Var(X̄) = σ²/n? What changes for correlated observations (ρ between all pairs)?

## 🎯 Interview Training

The large problem collection (53 problems with solutions) is in [interview/02_probability](../../../interview/02_probability/README.md).
Work through it **in parallel** with this module, about 3 problems per day.

## 📚 Resources

- *Introduction to Probability* (Blitzstein & Hwang, [free](https://projects.iq.harvard.edu/stat110/home)) + Harvard **Stat 110** on YouTube, **the** standard text
- *Fifty Challenging Problems in Probability* (Mosteller), short and classic
- *A First Course in Probability* (Sheldon Ross)
- *A Practical Guide to Quantitative Finance Interviews* (Xinfeng Zhou, the "Green Book"), chapter 4
- [brainstellar.com](https://brainstellar.com/) – a puzzle collection

## ✅ Completion Checklist

- [ ] `pytest basics/math/03_probability` → all green
- [ ] Visualizations 1, 2, 5 and 6
- [ ] All 6 derivations on paper
- [ ] At least 20 problems from [interview/02_probability](../../../interview/02_probability/README.md) solved
