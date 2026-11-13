# ⚙️ C++ 01 – Basics

> **Goal:** Really understand the foundation of C++: the compilation model, the types,
> undefined behavior, references and `const`. In C++, the most expensive bugs are born exactly here.
> **Duration:** ~2 weeks · **Prerequisites:** programming basics · **Phase:** 1
> **Files:** [`ex_basics.hpp`](ex_basics.hpp) (your solutions) · [`test_basics.cpp`](test_basics.cpp) (tests)

```powershell
cd basics/cpp
cmake --preset debug               # once
cmake --build --preset debug       # after every change
build/debug/test_basics.exe        # results with details (Linux/macOS: build/debug/test_basics)
build/debug/test_basics.exe gcd    # only tests with "gcd" in their name
```

---

## 🎯 Learning Objectives

- [ ] The compilation model: preprocessor → compiler → linker, header vs. source, `#include`, the one definition rule
- [ ] Fundamental types and their sizes (`long` **is 4 bytes on Windows and 8 on Linux!**), `<cstdint>`
- [ ] **Undefined behavior**: signed overflow, out-of-bounds access, uninitialized variables
- [ ] Integer division and `%` with negative numbers, implicit conversions, signed/unsigned comparisons
- [ ] References vs. pointers, `const`, parameter passing (by value / `const&` / `&`)
- [ ] `std::string` vs. `std::string_view`, `std::array`, `std::vector`
- [ ] Throwing and catching exceptions
- [ ] Bit operations (`&`, `|`, `^`, `~`, `<<`, `>>`)

## 📖 Theory Overview

| Topic | Key idea |
|---|---|
| Translation unit | Every `.cpp` is compiled *separately*; the linker puts the pieces together. Headers are pasted in textually |
| `inline` | Allows a definition in a header that is included by several `.cpp` files (ODR) |
| Signed overflow | `INT_MAX + 1` is **UB**. The optimizer may assume it never happens. Unsigned overflow, by contrast, is defined (modulo 2ⁿ) |
| `-LLONG_MIN` | Not representable, hence UB. That is why exercise 1 computes in unsigned arithmetic |
| Division | `-7 / 2 == -3` (rounds toward 0), `-7 % 2 == -1` |
| Conversion | `int` < `unsigned` → the `int` becomes unsigned! `-1 < 1u` is **false** |
| `const&` | Pass large objects by `const&` (no copy), small ones (int, double) by value |
| Reference | An alias, never null and cannot be reseated. A pointer can be null and can be reseated |

## 🧪 Coding Exercises (with tests) → `ex_basics.hpp`

| # | Function | Topic | ⭐ |
|---|---|---|---|
| 1 | `sum_digits` | Loops, `%`, **the LLONG_MIN UB trap** | ⭐⭐ |
| 2 | `is_prime` | Loops, the overflow-safe condition `d <= n / d` | ⭐ |
| 3 | `gcd`, `lcm` | Euclid, avoiding overflow | ⭐ |
| 4 | `mean`, `sample_stddev` | `std::vector`, exceptions | ⭐ |
| 5 | `simple_returns` | `reserve`, indices with `size_t` | ⭐ |
| 6 | `popcount` | Bit tricks | ⭐⭐ |
| 7 | `is_power_of_two` | Bit tricks in O(1) | ⭐ |
| 8 | `reverse_words` | `string_view`, string processing | ⭐⭐ |
| 9 | `swap_values` | References | ⭐ |
| 10 | `years_to_double` | Floating-point loop | ⭐ |
| 11 | `digit_histogram` | `std::array`, `char` arithmetic | ⭐ |
| 12 | `newton_sqrt` | Numerics, stopping criterion | ⭐⭐ |
| 13 | `fibonacci` | `uint64_t`, detecting overflow | ⭐⭐ |
| 14 | `to_binary` | Bit shifts | ⭐ |

## 🎯 Bonus Exercises

1. **Compiler Explorer** ⭐⭐ – Copy `sum_digits` to [godbolt.org](https://godbolt.org). Compare the assembly
   at `-O0` and `-O2`. How is `% 10` implemented without a division? *(Keyword: multiplication by a magic constant)*
2. **Experiencing UB live** ⭐⭐ – In [`playground/main.cpp`](../playground/main.cpp), write a loop
   `for (int i = 0; i >= 0; ++i)` and count the iterations. What happens at `-O0`, and what at `-O2`? Why?
3. **Stats CLI** ⭐⭐ – A program `stats` that reads prices line by line from `stdin` and prints the count, mean, std,
   minimum, maximum and max drawdown. Broken lines are reported and skipped.
4. **Multi-file project** ⭐ – Move two functions into `mathutil.hpp` + `mathutil.cpp` (without `inline`)
   and add them to CMake. Deliberately provoke a linker error ("undefined reference") and an
   ODR error ("multiple definition"). Understand both messages.

## ✍️ Comprehension Questions

1. What is undefined behavior? Name 5 examples. Why does UB exist in the language at all?
2. What is the difference between a declaration and a definition? What does the linker do?
3. Why does `for (int i = 0; i < v.size(); ++i)` deserve a warning, and when is it a real bug?
4. When do you pass by value, by `const&`, by `&` and by pointer?
5. What is dangerous about `std::string_view`? *(Lifetime: a view onto a temporary string)*
6. Why is `lcm` as `a * b / gcd(a, b)` dangerous?
7. What does `-1 < 1u` evaluate to, and why?

## 📚 Resources

- [learncpp.com](https://www.learncpp.com/) chapters 0–12, **the** best free tutorial
- *A Tour of C++* (Stroustrup, 3rd ed.), chapters 1–3
- [cppreference.com](https://en.cppreference.com/), the reference (not for learning, but for looking things up)
- [Compiler Explorer](https://godbolt.org/)
- CppCon: *"Back to Basics"* talks (YouTube), e.g. on undefined behavior and references

## ✅ Completion Checklist

- [ ] `test_basics` → 14 passed
- [ ] Bonus 1 and 2 (Godbolt & UB) done
- [ ] Comprehension questions answered out loud
- [ ] [`TODO.md`](../../../TODO.md) updated
