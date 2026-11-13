# 🧰 C++ 08 – Tooling: CMake, Tests, Sanitizers, Debuggers, pybind11

> **Goal:** Confidently use the tool ecosystem of a professional C++ developer. Many applicants can
> write C++. Few can build, test, debug and connect it to Python cleanly.
> **Duration:** ~2 weeks · **Prerequisites:** [01](../01_basics/README.md)–[03](../03_memory/README.md) · **Phase:** 2
> **Recommendation:** from here on, use **Linux or WSL2 (Ubuntu)**, see [docs/SETUP.md](../../../docs/SETUP.md). Sanitizers, `gdb`, `valgrind`
> and `perf` work much better on Linux.

---

## 🎯 Learning Objectives

- [ ] Modern CMake: targets instead of variables, `target_*` commands, `PRIVATE/PUBLIC/INTERFACE`, `FetchContent`, presets
- [ ] A real test framework: **GoogleTest** (or Catch2), fixtures, parameterized tests
- [ ] **Sanitizers:** AddressSanitizer, UndefinedBehaviorSanitizer, ThreadSanitizer
- [ ] Debugging with `gdb`/`lldb` or the VS Code debugger: breakpoints, watches, backtraces, core dumps
- [ ] `valgrind` (memcheck, callgrind) on Linux
- [ ] Static analysis & formatting: `clang-tidy`, `clang-format`, compiler warnings as errors (`-Werror`)
- [ ] **pybind11:** calling C++ code from Python (the bridge between research and production)
- [ ] Optional: CI for C++ (GitHub Actions with a gcc/clang build matrix)

## 🧪 Exercises

| # | Exercise | ⭐ |
|---|---|---|
| 1 | **Understanding CMake:** read [`../CMakeLists.txt`](../CMakeLists.txt) and [`../CMakePresets.json`](../CMakePresets.json) line by line. Explain in comments: what is an INTERFACE target? Why `target_link_libraries` instead of `include_directories`? | ⭐ |
| 2 | **Your own library:** create `08_tooling/mylib/` with `include/mylib/stats.hpp`, `src/stats.cpp` and its own `CMakeLists.txt` (`add_library(mylib ...)`). Move `OnlineStats` and `FixedPrice` there. An executable links against it | ⭐⭐ |
| 3 | **GoogleTest via FetchContent:** migrate the tests from [01_basics](../01_basics/test_basics.cpp) to GoogleTest (`TEST`, `EXPECT_EQ`, `ASSERT_THROW`, `TEST_P` for parameterized cases). Then `ctest --output-on-failure` | ⭐⭐ |
| 4 | **Sanitizer obstacle course (Linux/WSL):** write 5 small programs with one bug each: heap overflow, use-after-free, signed overflow, data race, memory leak. Find each with the matching sanitizer (`cmake --preset asan`, TSan separately). Note down the error message | ⭐⭐ |
| 5 | **Debugger training:** in `test_memory`, set a breakpoint in `Buffer`'s move constructor, inspect `this` and `other` and walk up the call stack. In VS Code with `launch.json`, and under Linux/WSL also with `gdb` on the command line (`bt`, `frame`, `print`, `watch`) | ⭐⭐ |
| 6 | **clang-format & clang-tidy:** format all files with the [`.clang-format`](../../../.clang-format) from the repo root. Run `clang-tidy` with `modernize-*`, `bugprone-*`, `performance-*` over your solutions. What does it find? | ⭐ |
| 7 | **Stricter warnings:** build everything with `-Wconversion -Wsign-conversion -Werror`. Fix all warnings in your solutions | ⭐⭐ |
| 8 | **The pybind11 bridge:** make `OnlineStats` and a function `rolling_mean(np.ndarray)` importable from Python (`import fastlib`). Benchmark against NumPy and a Python loop. Pay attention to zero-copy with `py::array_t<double>` | ⭐⭐⭐ |
| 9 | **Valgrind/Callgrind (Linux/WSL):** profile `test_stl` with `valgrind --tool=callgrind` and look at the result in `kcachegrind` | ⭐⭐ |
| 10 | **CI:** GitHub Actions builds `basics/cpp` with gcc and clang on Ubuntu, Debug and Release, and runs `ctest` | ⭐⭐ |

## ✍️ Comprehension Questions

1. What is the difference between `PRIVATE`, `PUBLIC` and `INTERFACE` in `target_link_libraries`?
2. What does ASan do technically (shadow memory, redzones)? Why can't you use ASan and TSan at the same time?
3. What is the difference between a debug and a release build? Why can a bug appear only in the release build?
4. What is a core dump, and how do you analyze one?
5. How does pybind11 pass a NumPy array to C++ without copying? What about the GIL?
6. What is the difference between a static and a dynamic library (`.a/.lib` vs. `.so/.dll`)?

## 📚 Resources

- [An Introduction to Modern CMake](https://cliutils.gitlab.io/modern-cmake/) (free)
- CppCon 2017: Mathieu Ropert, *"Using Modern CMake Patterns to Enforce a Good Modular Design"*
- [GoogleTest Primer](https://google.github.io/googletest/primer.html)
- [Clang Sanitizers](https://clang.llvm.org/docs/AddressSanitizer.html)
- [pybind11 documentation](https://pybind11.readthedocs.io/), especially "NumPy"
- [The Missing Semester](https://missing.csail.mit.edu/), lecture "Debugging and Profiling"

## ✅ Completion Checklist

- [ ] Your own library built with a GoogleTest suite
- [ ] All 5 sanitizer bugs found and documented
- [ ] pybind11 module works and is benchmarked, as the foundation for [P12](../../../projects/P12_capstone_trading_system/README.md)
- [ ] Comprehension questions answered
