# ⚡ Python 07 – Performance

> **Goal:** Make slow Python code fast, systematically. Measure first, then optimize.
> Python is the language of research, and the data volumes are huge (tick data: billions of rows).
> **Duration:** ~2 weeks · **Prerequisites:** [03_numpy](../03_numpy/README.md), [04_pandas](../04_pandas/README.md) · **Phase:** 3
> **Files:** your own scripts in this folder · extra packages: `pip install numba line_profiler snakeviz py-spy`

---

## 🎯 Learning Objectives

- [ ] **Measure, don't guess:** `timeit`, `cProfile` + `snakeviz`, `line_profiler`, `py-spy`, `tracemalloc`
- [ ] The optimization hierarchy: **algorithm → data structure → vectorization → JIT/compiler → parallelization**
- [ ] Numba (`@njit`, `parallel=True`, `prange`) for loops that cannot be vectorized
- [ ] Understand the GIL: `threading` (I/O) vs. `multiprocessing` (CPU) vs. `asyncio` (many I/O sources)
- [ ] Amdahl's law and why 8 cores are rarely 8× faster
- [ ] Memory: dtypes, `category`, chunking, `np.memmap`, columnar formats

## 📖 Theory Overview

| Topic | Key idea |
|---|---|
| Why Python is slow | Every operation is dynamic: type checks, object boxing, reference counting. An addition costs tens of nanoseconds instead of a fraction of a nanosecond |
| Vectorization | The loop runs in C over a contiguous block of memory (see [03_numpy](../03_numpy/README.md)) |
| Numba | Compiles a subset of Python+NumPy to machine code via LLVM. Ideal for **path-dependent** logic (stop-loss, order book simulation) |
| GIL | Only one thread executes Python bytecode at a time. Threads help with I/O, not with CPU work. Exception: the free-threaded builds from Python 3.13 on (PEP 703) |
| multiprocessing | Separate processes without a GIL. Costs: process startup and serialization (pickling) of the data |
| Amdahl | Speedup ≤ 1 / ((1 − p) + p/n). With a 10 % serial fraction, the limit is 10× |
| Memory | 10⁸ float64 values take 800 MB. `float32` halves that; `category` for symbols often saves 90 % |

## 🧪 Exercises

| # | Exercise | ⭐ |
|---|---|---|
| 1 | **Benchmark tool** `bench.py`: the function `bench(func, *args, repeat=7)` measures with `time.perf_counter`, returns minimum, median and standard deviation, and prints a table. Why is the *minimum* often the best statistic? | ⭐ |
| 2 | **Profiling detective:** deliberately write a naive backtest (loop over days, `df.loc[...]` per row, `list.append` + `pd.concat` inside the loop). Find the hotspots with `cProfile` + `snakeviz`, then with `line_profiler`. Make it at least **100× faster** and document every step with a measurement | ⭐⭐ |
| 3 | **Three ways to an EWMA:** Python loop, `scipy.signal.lfilter`, Numba `@njit`. Measure for n = 10³ … 10⁷ and plot log-log. Why is the first Numba call slow? | ⭐⭐ |
| 4 | **Path-dependent with Numba:** a strategy with a trailing stop (exit when the price falls 5 % below the high since entry). This cannot be vectorized sensibly, so use Numba. Test equality with the Python version | ⭐⭐ |
| 5 | **Parallel Monte Carlo:** π estimate with 10⁹ points via `concurrent.futures.ProcessPoolExecutor` on 1, 2, 4, 8 processes. Plot the speedup against Amdahl. Important: every process needs its *own* seed (`np.random.SeedSequence.spawn`) | ⭐⭐ |
| 6 | **GIL experiment:** a CPU-bound and an I/O-bound function (`time.sleep`), each with 1 vs. 8 threads and with 1 vs. 8 processes. Explain the 4 measurements | ⭐⭐ |
| 7 | **asyncio feeds:** simulate 50 "exchange feeds" that deliver quotes with random latency (`asyncio.sleep`). An aggregator keeps the best bid/ask across all feeds up to date. Measure the throughput | ⭐⭐⭐ |
| 8 | **Memory diet:** a DataFrame with 10⁷ trades (symbol as a string, price, size, side). Measure `memory_usage(deep=True)` and reduce it as far as possible (category, float32/int32, bool). What factor do you achieve? Where do you lose precision? | ⭐⭐ |
| 9 | **Algorithms beat micro-optimization:** rolling median with a window of 1000 over 10⁶ values, once naively (`np.median` per window) and once with two heaps or `sortedcontainers.SortedList`. O(n·w) vs. O(n log w) | ⭐⭐⭐ |
| 10 | **Bonus: free-threaded Python** – install `python3.13t` (or newer) and repeat exercise 6. What changes? | ⭐⭐⭐ |

## ✍️ Comprehension Questions

1. Why is `for i in range(len(df)): df.loc[i, "x"]` so extremely slow?
2. When is Numba *worse* than NumPy vectorization?
3. Explain the GIL in 3 sentences. Why does it exist at all (reference counting)?
4. Process vs. thread: what do they share, what not? What does a context switch cost?
5. When is parallelization not worth it? (Small tasks, serialization overhead, memory bandwidth)
6. Why can vectorized code need **more** memory than a loop? How does chunking help?

## 📚 Resources

- *High Performance Python* (Gorelick & Ozsvald, 2nd ed.), **the** book for this module
- [Numba 5-minute guide](https://numba.readthedocs.io/en/stable/user/5minguide.html)
- [Python Speed: Performance Tips](https://wiki.python.org/moin/PythonSpeed/PerformanceTips)
- [PEP 703 – Making the GIL Optional](https://peps.python.org/pep-0703/)

## ✅ Completion Checklist

- [ ] `bench.py` exists and is used in all exercises
- [ ] Exercise 2 with a documented speedup ≥ 100×
- [ ] At least 6 of the 10 exercises solved
- [ ] Comprehension questions answered
