# ⚙️ C++ Track

C++ is the **language of execution**: matching engines, feed handlers, order gateways, pricing libraries and
simulations – everywhere every microsecond and every byte counts. At Citadel Securities, HRT, Jump, Optiver, IMC
or Tower, excellent C++ is the most important technical skill for software engineering and quant developer roles.

## Modules

| # | Module | Content | Tests | Phase | Duration |
|---|---|---|---|---|---|
| 01 | [Basics](01_basics/README.md) | Compilation model, types, **UB**, references, bits | ✅ 14 | 1 | 2 wks |
| 02 | [STL](02_stl/README.md) | Containers, algorithms, complexity, lambdas | ✅ 17 | 1 | 2 wks |
| 03 | [Memory](03_memory/README.md) | RAII, rule of five, move, smart pointers, arena | ✅ 15 | 1–2 | 2–3 wks |
| 04 | [OOP & Templates](04_oop_templates/README.md) | virtual, CRTP, concepts, variadics, fixed point | ✅ 13 | 2 | 2–3 wks |
| 05 | [Modern C++](05_modern/README.md) | optional, variant, constexpr, ranges, chrono, format | ✅ 11 | 2 | 2 wks |
| 06 | [Concurrency](06_concurrency/README.md) | Threads, CV, atomics, **lock-free SPSC**, thread pool | ✅ 10 | 3 | 3 wks |
| 07 | [Performance](07_performance/README.md) | Cache, branches, allocation, benchmarking, perf | 📝 experiments | 3 | 3 wks |
| 08 | [Tooling](08_tooling/README.md) | CMake, GoogleTest, sanitizers, gdb, pybind11 | 📝 open | 2 | 2 wks |

(Number = number of test cases)

## Layout

```
basics/cpp/
├── CMakeLists.txt        # builds every module as a test executable
├── CMakePresets.json     # debug / release / asan
├── common/
│   ├── check.hpp         # a mini test framework (read it!)
│   └── todo.hpp          # todo() = "not implemented yet"
├── playground/main.cpp   # a sandbox
└── NN_module/
    ├── README.md         # theory + exercises
    ├── ex_*.hpp          # ← YOUR SOLUTIONS (stubs with todo())
    └── test_*.cpp        # tests (do not modify)
```

## How to Work

```powershell
cd basics/cpp
cmake --preset debug                 # configure once
cmake --build --preset debug         # build (after every change)
ctest --preset debug                 # overview of all modules
build/debug/test_stl.exe             # details for one module (Linux/macOS: build/debug/test_stl)
build/debug/test_stl.exe median      # only tests with "median" in their name
```

Output: `[ PASS ]` solved · `[ FAIL ]` implemented incorrectly · `[ TODO ]` not started yet.
While stubs are left, `ctest` reports the module as "Failed" – that is expected.

> **Windows vs. Linux:** the presets use `g++` (on Windows e.g. from MSYS2 UCRT64, see [docs/SETUP.md](../../docs/SETUP.md)).
> Everything also works on Linux, WSL and macOS (`brew install gcc cmake ninja`, then pass `-DCMAKE_CXX_COMPILER=g++-14` or similar).
> From module 06/08 on, Linux or WSL is strongly recommended (sanitizers, `perf`, `gdb`). In interviews and on the job you almost always work on Linux.

## What's Next?

After 01–03 you are ready for the C++ half of [P02 (Monte Carlo pricer)](../../projects/P02_monte_carlo_pricer/README.md).
After 04–05 comes [P03 (order book & matching engine)](../../projects/P03_order_book_engine/README.md). After 06–07 follow
[P09 (low-latency toolkit)](../../projects/P09_low_latency_toolkit/README.md) and [P10 (ITCH feed handler)](../../projects/P10_itch_feed_handler/README.md).
