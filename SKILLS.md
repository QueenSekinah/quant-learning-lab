# 🧭 Skill Map: What Quant Firms Really Look For

> Goal: an internship as a **quant researcher, quant trader or quant developer/SWE** at firms like Citadel Securities,
> Citadel, Millennium, Renaissance Technologies, Jane Street, HRT, Optiver & co., starting from a **computer science bachelor's**.
>
> This document describes (1) the landscape of firms, (2) the three roles, (3) the hard skills in detail and (4) the
> **invisible skills that no job posting mentions** but that often make the difference. At the end there is a
> self-assessment that you update every quarter.

---

## 1. Understanding the Landscape

| Type of firm | Examples | What they do | Typical intern roles | Chances with a bachelor's |
|---|---|---|---|---|
| **Market makers / prop trading** | Citadel Securities, Jane Street, Optiver, IMC, HRT, Jump, SIG, Flow Traders, XTX, Tower, DRW | Continuously quote buy and sell prices, earn the spread, trade their own capital, often at very low latency | SWE/QD, quant trader, quant researcher | **Good**: many hire straight out of university and train internally |
| **Multi-manager hedge funds** | Millennium, Citadel (hedge fund), Balyasny, Point72, ExodusPoint | Many independent teams ("pods") with their own strategies and strict risk limits | QR, QD, data engineering | **Medium**: QR roles often require a master's/PhD, dev roles are more open |
| **Systematic quant funds** | Renaissance, Two Sigma, D. E. Shaw, G-Research, Squarepoint, QRT, Man AHL, AQR | Statistical and ML-based strategies across many assets | QR, SWE, data science | SWE **good**, QR **harder**. RenTech hires almost only PhDs |
| **Banks (quant/strats)** | Goldman Sachs Strats, JPMorgan QR, Deutsche Bank, BNP | Pricing, risk, trading support | Quant analyst, strats, SWE | **Good**: often less crowded, a sensible second option |

> ⚠️ **Citadel ≠ Citadel Securities.** Citadel is a multi-strategy hedge fund, Citadel Securities a market maker. They are
> separate firms with separate applications. You should know the difference in an interview.

## 2. The Three Roles

| | **Quant Developer / SWE** | **Quant Trader** | **Quant Researcher** |
|---|---|---|---|
| **Daily work** | Building trading systems, infrastructure, research tools, data pipelines | Making markets, managing risk, improving strategies with devs/researchers | Finding predictive signals, building and validating models |
| **Interview focus** | DSA, C++/Python depth, systems, design | Mental math, probability, games, betting, decisions under pressure | Deep stats/ML, probability, coding, research discussion |
| **Must-have** | Strong coding (C++ for HFT), CS fundamentals | Fluent probability and EV thinking, speed, composure | Statistics, linear algebra, Python data work, research hygiene |
| **Nice-to-have** | Low latency, Linux, networking | Options knowledge, Python | Publications, Kaggle, master's/PhD |
| **Fits a CS bachelor's?** | ⭐⭐⭐ the natural entry point | ⭐⭐ quite possible, very competitive | ⭐–⭐⭐ more open at market makers than at hedge funds |

**Recommendation:** with a CS background, aim primarily for **QD/SWE** and in parallel for **QT** (at market makers). Still build up the QR skills.
They make you better in every role, and many firms allow moving between roles. The roadmap is designed so that all three paths stay open.

## 3. Hard Skills in Detail

Target level: **1** = basic concepts, **3** = apply confidently, **5** = interview-proof under time pressure and explainable.

### A. Mathematics & Statistics

| Skill | What exactly | QD | QT | QR | In this repo |
|---|---|---|---|---|---|
| Probability | Conditional probability, Bayes, linearity of expectation, Markov chains, first-step analysis, distributions | 4 | **5** | **5** | [math/03](basics/math/03_probability/README.md), [interview/02](interview/02_probability/README.md) |
| Statistics | Estimators, tests, regression (assumptions!), bootstrap, **multiple testing** | 3 | 3 | **5** | [math/04](basics/math/04_statistics/README.md) |
| Linear algebra | Eigen/SVD/PCA, PSD matrices, projections, conditioning | 3 | 3 | **5** | [math/01](basics/math/01_linear_algebra/README.md) |
| Calculus & optimization | Taylor, gradients, Lagrange, convex optimization | 2 | 3 | 4 | [math/02](basics/math/02_calculus_optimization/README.md) |
| Stochastic processes | BM, GBM, OU, Poisson, Itô (basics) | 2 | 4 | 4 | [math/05](basics/math/05_stochastic_processes/README.md) |
| Numerics | Floating point, stability, root finding, Monte Carlo | 4 | 2 | 4 | [math/06](basics/math/06_numerical_methods/README.md) |
| Time series | Stationarity, AR/GARCH, cointegration | 1 | 3 | **5** | [math/07](basics/math/07_time_series/README.md) |

### B. Programming

| Skill | What exactly | QD | QT | QR | In this repo |
|---|---|---|---|---|---|
| C++ core | UB, RAII, move, templates, STL complexities | **5** | 2 | 3 | [cpp/01–05](basics/cpp/README.md) |
| C++ systems | Concurrency, atomics, lock-free, cache awareness, profiling | **5** | 1 | 2 | [cpp/06–07](basics/cpp/06_concurrency/README.md), [P09](projects/P09_low_latency_toolkit/README.md) |
| C++ tooling | CMake, GoogleTest, sanitizers, gdb, pybind11 | 4 | 1 | 2 | [cpp/08](basics/cpp/08_tooling/README.md) |
| Python core | Data model, generators, decorators, types | 4 | 3 | **5** | [python/01–02](basics/python/README.md) |
| NumPy/pandas | Vectorization, time series, as-of joins, avoiding look-ahead | 3 | 3 | **5** | [python/03–04](basics/python/03_numpy/README.md) |
| Scientific stack | scipy, statsmodels, sklearn, correct CV | 2 | 2 | **5** | [python/06](basics/python/06_scientific/README.md) |
| Software engineering | Tests, packaging, CI, code reviews | **5** | 2 | 4 | [python/08](basics/python/08_engineering/README.md) |
| SQL & data | Window functions, Parquet, data quality | 3 | 2 | 4 | [python/09](basics/python/09_data/README.md) |

### C. Computer Science Fundamentals

| Skill | What exactly | QD | QT | QR | In this repo |
|---|---|---|---|---|---|
| Algorithms & data structures | 15 patterns, graphs, DP, complexity | **5** | 3 | 4 | [cs/01](basics/cs/01_dsa/README.md) |
| Computer architecture & OS | Caches, virtual memory, threads, syscalls | **5** | 1 | 2 | [cs/03](basics/cs/03_systems/README.md) |
| Networking | TCP/UDP, multicast, exchange protocols | 4 | 1 | 1 | [cs/03](basics/cs/03_systems/README.md), [P10](projects/P10_itch_feed_handler/README.md) |
| Linux & Git | Shell tools, scripts, ssh, tmux, Git workflows | **5** | 3 | 4 | [cs/02](basics/cs/02_linux_git/README.md) |
| System design | Order book, feed handler, risk checks, backtester | 4 | 2 | 3 | [interview/05](interview/05_coding/README.md) |

### D. Finance & Markets

| Skill | What exactly | QD | QT | QR | In this repo |
|---|---|---|---|---|---|
| Market microstructure | Order book, spread, market making, adverse selection, impact | 4 | **5** | 3 | [finance/01](basics/finance/01_microstructure/README.md) |
| Derivatives | Black-Scholes, Greeks, IV, hedging | 2 | **5** (options) | 3 | [finance/02](basics/finance/02_derivatives/README.md) |
| Portfolio & risk | Sharpe, drawdown, Markowitz, VaR/CVaR, risk parity | 2 | 3 | **5** | [finance/03](basics/finance/03_portfolio_risk/README.md) |
| Research process | Signals, IC, backtest hygiene, purged CV | 2 | 3 | **5** | [finance/04](basics/finance/04_quant_research/README.md) |

### E. Machine Learning (in moderation)

Linear models with regularization, gradient boosting, validation for time series and feature engineering matter. **Deep learning is rarely
decisive for an internship.** More important is understanding why ML overfits so easily when the signal-to-noise ratio is low.
See [python/06](basics/python/06_scientific/README.md), [interview/06](interview/06_stats_ml/README.md) and [P11](projects/P11_ml_alpha_pipeline/README.md).

## 4. The Invisible Skills (not in the job posting)

These are the abilities interviewers *observe* without asking about them directly. They separate "technically good" from "I want them on my team".

| # | Skill | Why it counts | How to train it |
|---|---|---|---|
| 1 | **Fast, error-free mental math** | Traders estimate constantly. Many firms test it separately | 10 min daily, [interview/01](interview/01_mental_math/README.md) |
| 2 | **Calibrated uncertainty** | Answering "how sure are you?" honestly. Overconfidence costs money in trading | 90 % interval tests, [interview/04](interview/04_market_making/README.md) |
| 3 | **Thinking out loud & explaining in a structured way** | Interviewers grade the *path*. Silent geniuses fail | Solve every problem out loud, mock interviews, recordings |
| 4 | **Expected-value thinking** | Judging decisions by EV and risk, not by the outcome (avoid "resulting") | Probability problems, poker/games, Kelly |
| 5 | **Scientific skepticism** | Recognizing "too good to be true": overfitting, look-ahead, data snooping | The overfitting machine in [math/04](basics/math/04_statistics/README.md), [finance/04](basics/finance/04_quant_research/README.md) |
| 6 | **Fluency with the terminal & Git** | Silently assumed. Uncertainty shows on day one | [cs/02](basics/cs/02_linux_git/README.md), work in the terminal daily |
| 7 | **Reading & debugging other people's code** | On the job you read more code than you write | Read open-source code (e.g. parts of pandas), review your own old solutions |
| 8 | **Learning new tools quickly** | Internal tools, new languages (Jane Street, for example, uses OCaml and doesn't expect you to know it) | Try something new every quarter: Rust, OCaml, kdb+/q, Polars |
| 9 | **Dealing with mistakes & losses** | Traders lose every day. Reacting emotionally gets expensive | A journal with postmortems, games with real (small) stakes of pride |
| 10 | **Taking feedback** | Interviewers give hints. Incorporating them quickly shows that you learn fast | Ask for hints in mock interviews and apply them immediately |
| 11 | **Thoroughness & ownership** | A bug in a trading system can cost millions (Knight Capital 2012) | Tests first, sanity checks, actively look for edge cases |
| 12 | **Speed *and* accuracy** | Many OAs are timed. Half solutions count for little | A timer for every exercise, log your error rate |
| 13 | **Curiosity about markets** | "Why is the price where it is?" Good questions impress | Matt Levine's "Money Stuff", podcasts, watching markets |
| 14 | **Games & competitive spirit** | Poker, chess, bridge and strategy games train decisions under uncertainty and are a popular topic of conversation | Play regularly and analyze your decisions |
| 15 | **Writing briefly and precisely** | Research memos, code reviews, incident reports | The [research memo template](docs/templates/RESEARCH_MEMO_TEMPLATE.md) for every project |
| 16 | **Teamwork** | Traders, researchers and devs work closely together. Arrogance is a common reason for rejection | Pair programming, a study group, explaining things to others |

## 5. What Counts on a CV (screening signals)

Recruiters often look at your CV for just a few seconds. Strongest signals first:

1. **Achievements in math/CS**: GPA, rank, olympiads (national math/informatics olympiads, IMO/IOI), ICPC
2. **Relevant experience**: previous internships, research assistant positions, part-time work in demanding tech teams
3. **Competitions**: Kaggle medals, trading challenges (e.g. IMC Prosperity), datathons, a Codeforces rating
4. **Projects with measurable results**: exactly what this repo produces
5. **University reputation** helps with screening. Strong signals from 1–4 can compensate for a less well-known university, though

> **An honest assessment:** acceptance rates at top firms are in the low single-digit percent range or below.
> So apply **broadly** (market makers, hedge funds, banks, tech) and **early**, and treat every rejection as training.

## 6. Notes on Firms (update them with your own research!)

- **Jane Street**: known for probability and game-based interviews and a collaborative style. Lots of OCaml internally; finance knowledge not required.
- **Citadel Securities**: a large market maker (equities, options, bonds, FX). SWE roles with C++/Python, QR roles with a statistics focus.
- **Citadel (hedge fund)**: multi-strategy. Systematic strategies e.g. in Global Quantitative Strategies.
- **Millennium**: a multi-manager platform with many independent teams. Roles are often team-specific, with strict risk discipline.
- **Renaissance Technologies**: very research-oriented and secretive, mostly PhDs in math, physics and CS.
  A bachelor's internship there is the exception. A realistic path: outstanding research, possibly a master's/PhD.
- **HRT, Jump, Tower**: technology-driven trading, focus on algorithms, systems and C++/Python.
- **Optiver, IMC, Flow Traders, Da Vinci**: market makers (options, ETFs) with large offices in Amsterdam. Trader assessments with mental math and games.
- **SIG**: decision theory and poker are famously part of the training.
- **Two Sigma, D. E. Shaw, G-Research, XTX**: data- and ML-driven, strong statistics and ML skills required.

## 7. Self-Assessment (fill in every ~3 months)

Rate yourself honestly from 1–5 and write the date of each assessment into the column header (e.g. "Start (YYYY-MM-DD)"). The "evidence" column states *how* you can prove it (test result, project, score).

| Skill | Start _(date)_ | +3 months _(date)_ | +6 months _(date)_ | +9 months _(date)_ | Target | Evidence |
|---|---|---|---|---|---|---|
| Probability | | | | | 5 | |
| Statistics | | | | | 4–5 | |
| Linear algebra | | | | | 4 | |
| Mental math (Zetamac score) | | | | | 50+ | |
| Python & pandas | | | | | 5 | |
| C++ core | | | | | 4–5 | |
| C++ systems & performance | | | | | 4 | |
| DSA (number of LeetCode problems) | | | | | 150+ | |
| Linux & Git | | | | | 4 | |
| Market microstructure | | | | | 4 | |
| Derivatives | | | | | 3–4 | |
| Research methodology | | | | | 4 | |
| Thinking out loud / communication | | | | | 4 | |
| Calibration (90 % test) | | | | | 16–19/20 | |

## 8. What You **Don't** Need

- **No finance degree, no CFA.** Most firms teach you the finance side.
- **No deep-learning fireworks.** Clean statistics beats complex models with leakage.
- **For dev roles, no master's/PhD.** Excellent coding and systems understanding are enough.
- **Not ten languages.** C++ and Python in *depth* are better than many superficially.
- **No perfect portfolio.** 3–5 strong, well-documented projects are enough, see [projects/](projects/README.md).
