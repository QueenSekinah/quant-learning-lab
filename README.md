# 🧠📈 Quant Learning Lab

[![Checks](https://github.com/Kihyu/quant-learning-lab/actions/workflows/checks.yml/badge.svg)](https://github.com/Kihyu/quant-learning-lab/actions/workflows/checks.yml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSE-CONTENT.md)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-3776AB.svg)
![C++20](https://img.shields.io/badge/C%2B%2B-20-00599C.svg)

> A structured, self-paced path from a computer science bachelor's to a **quant internship** (research, trading or development)
> at firms like Citadel Securities, Millennium, Jane Street, HRT, Optiver & co.
>
> The repo is a **textbook, workbook, project portfolio and training plan** in one: fundamentals in **Python, C++, math,
> computer science and finance** with automatically checked exercises, 12 larger portfolio projects and daily interview training.

---

## ✨ What's Inside

| | |
|---|---|
| 🧪 **345 automated tests** | 265 Python and 80 C++ test cases across 23 modules. Every exercise is a stub you replace – the tests tell you `passed` / `failed` / `todo` |
| 📚 **32 modules** | Python (9), C++ (8), math (8), CS (3), finance (4) – each with theory, exercises, visualizations, derivations and interview questions |
| 🚀 **12 portfolio projects** | From a market data explorer to an order book engine, an ITCH feed handler and a full mini trading system |
| 🎯 **Interview training** | Mental math, 53 probability problems with solutions, brainteasers, market-making games, C++/stats/ML questions, CV advice |
| 🗺️ **Roadmap & tracking** | A phase-based plan (~12 months at 10–15 h/week) that you schedule yourself, milestone checks, a checklist and a progress script |

No prior finance knowledge is required. The exercises use only free tools and synthetic or public data.

## 🧰 Prerequisites

- **Python ≥ 3.12** (3.13 recommended)
- **A C++20 compiler:** GCC ≥ 13 (Windows: MSYS2 UCRT64, Linux: `build-essential`, macOS: Homebrew GCC)
- **CMake ≥ 3.25** and **Ninja**
- **Git**, ideally **VS Code** (recommended extensions are suggested automatically)

Detailed instructions for Windows, Linux, macOS and WSL: [docs/SETUP.md](docs/SETUP.md).

## 🚀 Quick Start

**1. Get your own copy** – click **Fork** on GitHub (your solutions then live in your own repo), then:

```bash
git clone https://github.com/<your-username>/quant-learning-lab.git
cd quant-learning-lab
```

**2. Python**

```bash
python -m venv .venv
source .venv/bin/activate          # Windows (PowerShell): .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest basics -q                   # all exercises show up as "todo"
```

**3. C++**

```bash
cd basics/cpp
cmake --preset debug
cmake --build --preset debug
ctest --preset debug               # every module "Failed" at first – the stubs are not implemented yet
cd ../..
```

**4. Check your progress**

```bash
python scripts/progress.py
```

**5. Start learning** – open [basics/python/01_core/README.md](basics/python/01_core/README.md) and solve the first exercise in `ex_core.py`.

## 🔁 How It Works

```
  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
  │ Read README  │ →  │ Replace stub │ →  │ Tests green? │ →  │ Commit +     │
  │ (theory,     │    │ ex_*.py/.hpp │    │ pytest/ctest │    │ tick TODO    │
  │  exercises)  │    │              │    │              │    │              │
  └──────────────┘    └──────────────┘    └──────────────┘    └──────────────┘
         ↑                                                            │
         └────────── 📊 visualize · ✍️ derive · 🎯 explain out loud ───┘
```

Every exercise is a function or class with a docstring and a stub:

```python
def moving_average(values: Sequence[float], window: int) -> list[float]:
    """Simple moving average (SMA) with window size ``window`` ... in O(n)."""
    raise NotImplementedError("TODO: moving_average")
```

A custom pytest plugin ([`conftest.py`](conftest.py)) and a tiny C++ test framework ([`check.hpp`](basics/cpp/common/check.hpp))
distinguish three states, so you always know where you stand:

```text
$ pytest basics/python/01_core -q
....TTTTTTTTTTTTTTTTTTTTTTTTTTTT
4 passed, 28 todo in 0.21s

$ build/debug/test_basics.exe
  [ PASS ] sum_digits
  [ FAIL ] is_prime
           test_basics.cpp:21: CHECK(is_prime(2)) is false
  [ TODO ] gcd_lcm   <- long long ex::gcd(long long, long long)
```

| Level | Where | How it is checked |
|---|---|---|
| **Basics** (265 Python and 80 C++ test cases) | [`basics/`](basics/README.md) | automatically: `passed` / `failed` / `todo` |
| **Projects** | [`projects/`](projects/README.md) | milestones + a "definition of done" |
| **Interview training** | [`interview/`](interview/README.md) | daily routines, scores, mock interviews |

Exercise types: 🧪 code with tests · 📊 visualization · ✍️ derivation · 🎯 interview question · ⭐–⭐⭐⭐ difficulty

## 🗂️ Repository Structure

```
.
├── README.md            ← you are here
├── ROADMAP.md           ← phases, suggested durations, your own timeline, milestone checks
├── TODO.md              ← every checkpoint, ready to tick off
├── SKILLS.md            ← which skills quant firms look for (including the invisible ones)
├── RESOURCES.md         ← books, courses, talks, data sources, competitions
│
├── basics/              ← FUNDAMENTALS: modules with theory + automatically tested exercises
│   ├── python/          9 modules: core → NumPy → pandas → matplotlib → scipy/sklearn → performance → engineering → SQL
│   ├── cpp/             8 modules: basics → STL → memory → templates → modern → concurrency → performance → tooling
│   ├── math/            8 modules: linear algebra, optimization, probability, statistics, stochastics, numerics, time series, playground
│   ├── cs/              3 modules: algorithms & data structures, Linux & Git, systems & networks
│   └── finance/         4 modules: microstructure, derivatives, portfolio & risk, quant research
│
├── projects/            ← 12 LARGER PROJECTS that combine skills (portfolio for your CV)
├── interview/           ← TRAINING: mental math, 53 probability problems, brainteasers, market making, coding, stats/ML, applications
├── journal/             ← weekly reflection and interview postmortems (kept private by default)
├── docs/                ← setup, conventions, templates (module, project, research memo)
└── scripts/progress.py  ← progress overview (tests + TODO)
```

## 🧭 Navigation

| I want to … | Then read … |
|---|---|
| set up my environment | [docs/SETUP.md](docs/SETUP.md) |
| understand how exercises, tests and commits work | [docs/CONVENTIONS.md](docs/CONVENTIONS.md) |
| know *what* I need to be able to do | [SKILLS.md](SKILLS.md) |
| know *when* to learn what | [ROADMAP.md](ROADMAP.md) |
| see where I stand | [TODO.md](TODO.md) · `python scripts/progress.py` |
| start with Python | [basics/python/01_core](basics/python/01_core/README.md) |
| start with C++ | [basics/cpp/01_basics](basics/cpp/01_basics/README.md) |
| train for interviews | [interview/](interview/README.md) |
| pick a project | [projects/](projects/README.md) |
| find good books and data | [RESOURCES.md](RESOURCES.md) |

## 📜 Learning Principles

1. **Struggle first, look things up second.** Try on your own for 30–45 minutes. Afterwards, write down *which idea* was missing.
2. **Think out loud.** Solve every probability problem and every LeetCode problem as if an interviewer were sitting next to you.
3. **Measure, don't believe.** Performance claims need benchmarks, research claims need out-of-sample tests.
4. **Be skeptical of good results.** A backtest with a Sharpe of 3 is a bug suspect first.
5. **Depth before breadth.** C++ and Python done properly instead of five languages done halfway.
6. **Small daily routines beat weekend marathons.** 10 minutes of mental math and 1 problem every day.
7. **Finish things.** One project with tests, a README and results is worth more than three started ones.
8. **Reflect.** A journal entry every week, a postmortem after every interview.

## 🤝 Contributing

Found a bug in a test, a wrong solution, a broken link or an unclear explanation? Contributions are very welcome –
see [CONTRIBUTING.md](CONTRIBUTING.md). Please **don't** submit solutions to the exercises; the stubs are meant to stay empty.

If this repo helps you, consider giving it a ⭐ so that others can find it too.

## 📄 License

- **Code** (exercise stubs, tests, scripts, configuration): [MIT License](LICENSE)
- **Learning content** (Markdown texts, exercise descriptions, explanations): [CC BY 4.0](LICENSE-CONTENT.md) – feel free to reuse and adapt it with attribution

## ⚠️ Disclaimer

This is an independent educational project. It is **not affiliated with, endorsed by or sponsored by** any of the firms mentioned;
firm names are used only to describe the industry. Information about interview processes and firms is based on public sources
and can change – always check the firms' official career pages. Nothing in this repository is financial or investment advice.
