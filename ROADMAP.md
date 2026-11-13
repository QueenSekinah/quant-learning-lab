# 🗺️ Roadmap

> **Assumptions** (adjust them to your situation!): an example start in early **November 2026**, **10–15 hours per week** alongside university (less during exam periods),
> main goal: **applications in fall 2027** for summer internships in 2028.
> In parallel, check right away whether internships, insight programs or off-cycle positions for summer 2027 are still open, see
> [interview/07_application](interview/07_application/README.md).
>
> The dates below are an **example timeline** – shift them to your own start date. If you have more time or an earlier goal, compress the phases. The order stays the same.

---

## Overview

| Phase | Period | Focus | Outcome |
|---|---|---|---|
| **0 – Setup** | Nov 2026 (2 weeks) | Tools, Linux, Git, routines | Tests run, your fork is on GitHub, the daily routine is in place |
| **1 – Foundation** | Nov 2026 – Jan 2027 | Python, C++ core, probability, linear algebra, DSA | P01 done, P02 (Python part) running |
| **2 – Build-up** | Feb – Apr 2027 | Scientific stack, modern C++, statistics, derivatives, portfolio | P02, P03 and P04 done |
| **3 – Deepening** | May – Jul 2027 | Concurrency, performance, stochastics, time series, research | 2–3 specialization projects, CV ready |
| **4 – Masterpiece & interviews** | Aug – Oct 2027 + | Capstone, applications, intensive interview training | Applications sent, interviews, an offer 🎉 |

```mermaid
gantt
    title Learning roadmap Nov 2026 to Oct 2027
    dateFormat YYYY-MM-DD
    axisFormat %b %y
    section Phase 0
    Setup Linux Git routines          :2026-11-02, 14d
    section Phase 1 Foundation
    Python 01-05                      :2026-11-16, 70d
    C++ 01-03                         :2026-11-16, 84d
    Math 03 and 01                    :2026-11-16, 84d
    DSA part 1 and Finance 01         :2026-12-01, 60d
    P01 Market Data Explorer          :2027-01-04, 21d
    section Phase 2 Build-up
    Python 06 08 09                   :2027-02-01, 63d
    C++ 04 05 08                      :2027-02-01, 84d
    Math 02 04 06                     :2027-02-01, 84d
    Finance 02 and 03                 :2027-02-15, 70d
    P02 P03 P04                       :2027-02-15, 75d
    section Phase 3 Deepening
    C++ 06 07 and CS 03               :2027-05-01, 84d
    Math 05 07 and Finance 04         :2027-05-01, 84d
    Specialization projects           :2027-05-15, 77d
    CV and list of firms              :2027-06-01, 30d
    section Phase 4 Interviews
    Application window                :crit, 2027-07-15, 90d
    Capstone P12                      :2027-08-01, 60d
    Weekly mock interviews            :2027-07-01, 120d
```

---

## Phase 0 – Setup (2 weeks)

**Content:** [docs/SETUP.md](docs/SETUP.md) · [docs/CONVENTIONS.md](docs/CONVENTIONS.md) · [cs/02_linux_git](basics/cs/02_linux_git/README.md) (exercises 1, 5–9)

**Start your routines:** 10 min of mental math daily ([interview/01](interview/01_mental_math/README.md)) and one journal entry per week ([journal](journal/README.md)).

**✔ Milestone check:**
- [ ] `pytest basics -q` shows only `todo`, `ctest --preset debug` runs through
- [ ] Your fork of the repo is on GitHub, first commit following the convention
- [ ] WSL2 (or native Linux) is installed, and the repo builds there
- [ ] First Zetamac score and first journal entry recorded

## Phase 1 – Foundation (Nov 2026 – Jan 2027)

| Track | Modules |
|---|---|
| Python | [01 Core](basics/python/01_core/README.md) → [02 Advanced](basics/python/02_advanced/README.md) → [03 NumPy](basics/python/03_numpy/README.md) → [04 pandas](basics/python/04_pandas/README.md) → [05 matplotlib](basics/python/05_matplotlib/README.md) |
| C++ | [01 Basics](basics/cpp/01_basics/README.md) → [02 STL](basics/cpp/02_stl/README.md) → [03 Memory](basics/cpp/03_memory/README.md) |
| Math | [03 Probability](basics/math/03_probability/README.md) (priority!) and [01 Linear Algebra](basics/math/01_linear_algebra/README.md) |
| CS | [01 DSA](basics/cs/01_dsa/README.md): structures from scratch + 40 LeetCode problems |
| Finance | [01 Microstructure](basics/finance/01_microstructure/README.md) |
| Projects | [P01](projects/P01_market_data_explorer/README.md) complete, [P02](projects/P02_monte_carlo_pricer/README.md) M1–M3 (Python) |
| Training | Mental math daily, 3 probability problems per week, LeetCode on 3–4 days per week |

**✔ Milestone check – you can …**
- [ ] … process pandas time series without look-ahead and produce clean charts
- [ ] … explain *and* implement RAII, the rule of five and move semantics in C++
- [ ] … solve expected-value problems with first-step analysis and linearity (20 problems from [interview/02](interview/02_probability/README.md))
- [ ] … explain SVD/PCA geometrically and simulate a covariance matrix via Cholesky
- [ ] … explain an order book, the microprice and adverse selection
- [ ] … score Zetamac ≥ 35

## Phase 2 – Build-up (Feb – Apr 2027)

| Track | Modules |
|---|---|
| Python | [06 scipy/statsmodels/sklearn](basics/python/06_scientific/README.md), [08 Engineering](basics/python/08_engineering/README.md), [09 Data/SQL](basics/python/09_data/README.md) |
| C++ | [04 OOP & Templates](basics/cpp/04_oop_templates/README.md), [05 Modern](basics/cpp/05_modern/README.md), [08 Tooling](basics/cpp/08_tooling/README.md) |
| Math | [02 Optimization](basics/math/02_calculus_optimization/README.md), [04 Statistics](basics/math/04_statistics/README.md), [06 Numerics](basics/math/06_numerical_methods/README.md) |
| CS | DSA up to 100 problems, start of [03 Systems](basics/cs/03_systems/README.md) |
| Finance | [02 Derivatives](basics/finance/02_derivatives/README.md), [03 Portfolio & Risk](basics/finance/03_portfolio_risk/README.md) |
| Projects | [P02](projects/P02_monte_carlo_pricer/README.md) finished (C++ + pybind11), [P03](projects/P03_order_book_engine/README.md) order book, [P04](projects/P04_backtester/README.md) backtester. Optional: [P06](projects/P06_portfolio_optimizer/README.md) |

**✔ Milestone check – you can …**
- [ ] … set up your own Python package with tests, types and CI
- [ ] … derive Black-Scholes, explain the Greeks intuitively and compute IV robustly
- [ ] … explain why multiple testing devalues backtests, and correct for it
- [ ] … defend an order book design with complexities on the whiteboard
- [ ] … find memory errors with sanitizers under Linux/WSL
- [ ] … show 100 solved LeetCode problems, Zetamac ≥ 45

## Phase 3 – Deepening & Application Prep (May – Jul 2027)

| Track | Modules |
|---|---|
| Python | [07 Performance](basics/python/07_performance/README.md) |
| C++ | [06 Concurrency](basics/cpp/06_concurrency/README.md), [07 Performance](basics/cpp/07_performance/README.md) |
| Math | [05 Stochastic Processes](basics/math/05_stochastic_processes/README.md), [07 Time Series](basics/math/07_time_series/README.md), [08 Playground](basics/math/08_playground/README.md) on the side |
| CS | Finish [03 Systems & Networks](basics/cs/03_systems/README.md) |
| Finance | [04 Quant Research](basics/finance/04_quant_research/README.md) |
| Projects | Depending on your target role, 2–3 of [P05](projects/P05_pairs_trading/README.md), [P07](projects/P07_vol_surface/README.md), [P08](projects/P08_market_making_sim/README.md), [P09](projects/P09_low_latency_toolkit/README.md) (see specialization below) |
| Applications | **CV finished by the end of June**, a list of firms with application windows, first mock interviews, competitions (e.g. Kaggle, IMC Prosperity if available) |

**✔ Milestone check – you can …**
- [ ] … implement a lock-free SPSC queue and explain memory ordering
- [ ] … back up cache effects with your own measurements
- [ ] … present a complete research cycle with an honest memo
- [ ] … explain and apply GARCH, OU and cointegration
- [ ] … show a one-page CV that 2–3 people have proofread
- [ ] … show 150 solved LeetCode problems, Zetamac ≥ 50, all 53 probability problems solved

## Phase 4 – Masterpiece & Interviews (Aug – Oct 2027 and beyond)

- **Applications** as soon as the windows open (often July–September). Apply early and broadly (25–40 firms and programs)
- Projects: [P10](projects/P10_itch_feed_handler/README.md) or [P11](projects/P11_ml_alpha_pipeline/README.md) (depending on the role), then the [P12 capstone](projects/P12_capstone_trading_system/README.md)
- **Intensive interview training:** weekly mocks, a postmortem after every real interview ([journal](journal/README.md)), targeted training of weaknesses

**✔ Milestone check:**
- [ ] Applications to ≥ 25 firms/programs
- [ ] ≥ 10 mock interviews completed
- [ ] Capstone with README, demo and a 10-minute talk
- [ ] An offer received 🎉, or a clear plan for the next round (off-cycle, next cycle)

---

## Example Weekly Plan (12 h)

| Block | Time | Content |
|---|---|---|
| Daily | 10 min | Mental math (Zetamac) |
| 3× per week | 45 min each | LeetCode (alternating Python/C++) |
| 2× per week | 1.5 h each | Python or math module |
| 2× per week | 1.5 h each | C++ or CS module |
| 1× per week | 2 h | Project |
| 1× per week | 1 h | Probability/brainteasers + finance reading |
| Sunday | 30 min | Mock interview (from phase 2 on) + journal |

> During exam periods: keep only the routines (mental math, 2–3 LeetCode problems, probability) – that is enough not to get rusty.

## Specialization Paths (from Phase 3 on)

| | Quant Developer / SWE | Quant Trader | Quant Researcher |
|---|---|---|---|
| **Go deeper in** | cpp/06–08, cs/03, python/07 | finance/02, math/05, interview/01 and /04 | math/04 and /07, finance/04, python/06 and /09 |
| **Projects** | P03 → P09 → P10 → P12 | P02 → P07 → P08 (+ P03) | P04 → P05 → P11 (+ P06) |
| **Interviews** | [05 Coding & system design](interview/05_coding/README.md) | [01 Mental math](interview/01_mental_math/README.md), [04 Market making](interview/04_market_making/README.md) | [06 Stats & ML](interview/06_stats_ml/README.md) |

All paths: [02 Probability](interview/02_probability/README.md) and [cs/01 DSA](basics/cs/01_dsa/README.md) are **mandatory**.

## Measurable Goals

| Metric | End of phase 1 | End of phase 2 | End of phase 3 | End of phase 4 |
|---|---|---|---|---|
| Python tests passing (`scripts/progress.py`) | 50 % | 85 % | 100 % | 100 % |
| C++ tests passing | 45 % | 80 % | 100 % | 100 % |
| LeetCode solved | 40 | 100 | 150 | 200 |
| Zetamac average | 35 | 45 | 50 | 55+ |
| Probability problems (of 53) | 20 | 35 | 53 | all repeated |
| Projects completed | 1 | 4 | 6–7 | 8+ |
| Mock interviews | 0 | 3 | 8 | 15+ |

## If You Fall Behind

1. **Never cut:** probability, DSA, mental math. They decide the first interview rounds.
2. **Shorten projects instead of cutting them:** better 4 projects that meet their definition of done than 8 half-finished ones.
3. **Drop the playground, bonus exercises and extensions** first.
4. **Breadth before depth only at the beginning.** From phase 3 on, better pick one role clearly.
5. Re-plan realistically and update this file. A roadmap is a living document.
