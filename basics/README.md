# 🧱 Basics – the Foundation

Here you learn the fundamentals in small, **automatically checked** steps. Each module is a folder with
a README (theory + exercises) and usually an exercise file with tests.

| Track | Modules | What for |
|---|---|---|
| [🐍 Python](python/README.md) | 9 modules: Core → Advanced → NumPy → pandas → matplotlib → scipy/sklearn → Performance → Engineering → Data | Research, data analysis, prototyping |
| [⚙️ C++](cpp/README.md) | 8 modules: Basics → STL → Memory → Templates → Modern → Concurrency → Performance → Tooling | Low-latency systems, pricing, simulation |
| [📐 Math](math/README.md) | 8 modules: linear algebra, optimization, probability, statistics, stochastic processes, numerics, time series, playground | The tool behind everything |
| [💻 CS](cs/README.md) | 3 modules: DSA, Linux & Git, systems & networks | Interviews and the engineering foundation |
| [💹 Finance](finance/README.md) | 4 modules: microstructure, derivatives, portfolio & risk, quant research | Domain knowledge |

## How a Module Works

```
basics/<track>/NN_module/
├── README.md        ← START: learning objectives, theory, exercise list, questions, resources, checklist
├── ex_<topic>.py    ← your solutions (stubs raising NotImplementedError)  [C++: ex_<topic>.hpp with todo()]
├── test_ex_*.py     ← automated tests – do not modify                    [C++: test_<topic>.cpp]
├── plots.py         ← (you create it) visualizations
└── figures/         ← (generated) saved charts
```

**Exercise types** in the READMEs:

| Symbol | Type | How it is checked |
|---|---|---|
| 🧪 | Coding exercise | automatically (`pytest` / `ctest`) |
| 📊 | Visualization | checklist in [python/05_matplotlib](python/05_matplotlib/README.md) |
| ✍️ | Theory / derivation | on paper, in your own words |
| 🎯 | Interview question | answer out loud, with a time limit |
| ⭐ / ⭐⭐ / ⭐⭐⭐ | Difficulty | easy / medium / hard |

## Progress

```powershell
pytest basics -q                  # all Python tests: passed / failed / todo
python scripts/progress.py        # overview per module incl. C++ and TODO.md
```
