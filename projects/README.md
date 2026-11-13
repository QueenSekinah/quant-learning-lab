# 🚀 Projects

The projects are the **heart of your portfolio**. Here you combine the basics into something real that you can talk about
for 20 minutes in an interview. One good project beats ten certificates. Interviewers ask: *"What was the
hardest part? What would you do differently today? How did you verify that it is correct?"*

## Overview

| # | Project | Languages | ⭐ | Phase | Duration | QR | QT | QD |
|---|---|---|---|---|---|---|---|---|
| P01 | [Market Data Explorer](P01_market_data_explorer/README.md) | Python | ⭐ | 1 | 2 wks | ⭐⭐ | ⭐ | ⭐ |
| P02 | [Monte Carlo Option Pricer](P02_monte_carlo_pricer/README.md) | Python → C++ → pybind11 | ⭐⭐ | 1–2 | 3–4 wks | ⭐⭐ | ⭐⭐ | ⭐⭐⭐ |
| P03 | [Order Book & Matching Engine](P03_order_book_engine/README.md) | C++ | ⭐⭐⭐ | 2 | 4 wks | ⭐ | ⭐⭐ | ⭐⭐⭐ |
| P04 | [Event-Driven Backtester](P04_backtester/README.md) | Python | ⭐⭐ | 2 | 3–4 wks | ⭐⭐⭐ | ⭐⭐ | ⭐⭐ |
| P05 | [Pairs Trading / Stat Arb](P05_pairs_trading/README.md) | Python | ⭐⭐ | 3 | 3 wks | ⭐⭐⭐ | ⭐⭐ | ⭐ |
| P06 | [Portfolio Optimizer & Risk Engine](P06_portfolio_optimizer/README.md) | Python | ⭐⭐ | 2–3 | 3 wks | ⭐⭐⭐ | ⭐ | ⭐ |
| P07 | [Volatility Surface](P07_vol_surface/README.md) | Python (+C++) | ⭐⭐⭐ | 3 | 3 wks | ⭐⭐ | ⭐⭐⭐ | ⭐ |
| P08 | [Market-Making Simulator](P08_market_making_sim/README.md) | Python | ⭐⭐⭐ | 3 | 3–4 wks | ⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| P09 | [Low-Latency Toolkit](P09_low_latency_toolkit/README.md) | C++ | ⭐⭐⭐ | 3 | 3–4 wks | – | ⭐ | ⭐⭐⭐ |
| P10 | [ITCH Feed Handler](P10_itch_feed_handler/README.md) | C++ + Python | ⭐⭐⭐ | 4 | 4 wks | ⭐ | ⭐ | ⭐⭐⭐ |
| P11 | [ML Alpha Pipeline](P11_ml_alpha_pipeline/README.md) | Python | ⭐⭐⭐ | 4 | 4–5 wks | ⭐⭐⭐ | ⭐ | ⭐ |
| P12 | [Capstone: Mini Trading System](P12_capstone_trading_system/README.md) | C++ + Python | ⭐⭐⭐⭐ | 4 | 6–8 wks | ⭐⭐ | ⭐⭐ | ⭐⭐⭐ |

QR = quant researcher · QT = quant trader · QD = quant developer / SWE

## Dependencies

```mermaid
flowchart LR
    P01[P01 Market Data] --> P04[P04 Backtester]
    P01 --> P06[P06 Portfolio]
    P02[P02 MC Pricer] --> P07[P07 Vol Surface]
    P03[P03 Order Book] --> P08[P08 Market Making]
    P03 --> P10[P10 ITCH Feed]
    P04 --> P05[P05 Pairs Trading]
    P04 --> P11[P11 ML Alpha]
    P09[P09 Low Latency] --> P10
    P03 --> P12[P12 Capstone]
    P09 --> P12
    P10 --> P12
    P04 --> P12
```

## Which Projects for Which Goal?

You do **not** have to do all 12. Better 5 excellent ones than 12 half-finished ones.

| Target role | Core projects (must) | Additional |
|---|---|---|
| **Quant developer / SWE** (HRT, Jump, Citadel Securities, Optiver Tech) | P02, P03, P09, P10 | P12 |
| **Quant researcher** (Millennium, Citadel GQS, Two Sigma, G-Research) | P01, P04, P05, P11 | P06 |
| **Quant trader** (Optiver, IMC, SIG, Jane Street) | P02, P07, P08 | P03, P05 |

## Rules for Every Project

1. **Its own folder** with a `README.md` (in **English** – this is your portfolio!), `src/`, `tests/` and `notebooks/` or `docs/`.
   Use the [project template](../docs/templates/PROJECT_TEMPLATE.md) for the README structure.
2. **Its own Git branch** while you work on it (`project/p03-orderbook`); merge into `main` when a milestone is done.
3. **Tests from the start.** Correctness matters more than features.
4. **Measure and document**: every performance or research claim needs a number and a method.
5. **Wrap-up ritual:** fill in the lessons learned, write 3 interview answers about the project, polish the README with a chart and results.
6. Optional: turn outstanding projects into their own public GitHub repo and pin it on your profile.
