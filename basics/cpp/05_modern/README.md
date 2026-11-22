# ✨ C++ 05 – Modern C++ (C++17 / C++20)

> **Goal:** Know the tools that make today's C++ code safer, shorter and often faster:
> `optional`, `variant`, `constexpr`, ranges, `span`, `string_view`, lambdas, `chrono`, `format`.
> **Duration:** ~2 weeks · **Prerequisites:** [04_oop_templates](../04_oop_templates/README.md) · **Phase:** 2
> **Files:** [`ex_modern.hpp`](ex_modern.hpp) · [`test_modern.cpp`](test_modern.cpp)

```powershell
cmake --build --preset debug; build/debug/test_modern.exe
```

---

## 🎯 Learning Objectives

- [ ] `std::optional` for "maybe no value" instead of sentinel values (-1, NaN, nullptr)
- [ ] `std::variant` + `std::visit` as a type-safe alternative to inheritance for closed sets of types (e.g. messages)
- [ ] `constexpr` / `consteval`: computations at compile time, lookup tables
- [ ] Ranges & views: lazy pipelines with `|`, projections
- [ ] `std::span` and `std::string_view`: non-owning views **and their lifetime dangers**
- [ ] Lambdas: captures, `mutable`, init captures, `std::function` vs. templates
- [ ] `std::chrono`: time points, durations, calendars (C++20)
- [ ] `std::format`

## 📖 Theory Overview

| Feature | When & why |
|---|---|
| `optional<T>` | A return value that may be missing. Costs sizeof(T) plus a `bool` |
| `variant<A,B,C>` | One value from a *fixed* set of types. No heap and no vtable; `visit` becomes a switch. Ideal for protocol messages |
| `constexpr` | Computation at compile time where possible. Lookup tables then cost nothing at runtime |
| Views | Lazy, without copies: `v \| filter(...) \| transform(...)` produces values only while iterating |
| `span<T>` | Pointer + length. One function for `vector`, `array` and C arrays |
| `string_view` | Pointer + length onto someone else's characters. Parsing without allocation, **but never point at temporary strings!** |
| `std::function` | Can store anything callable (type erasure), but may cost a heap allocation and an indirection. On the hot path prefer template parameters |
| `chrono` | Type-safe time units. `sys_days`, `year_month_day`, `weekday` for trading calendars |

## 🧪 Coding Exercises (with tests) → `ex_modern.hpp`

| # | Function | Feature | ⭐ |
|---|---|---|---|
| 1 | `safe_divide` | `optional` | ⭐ |
| 2 | `describe`, `apply_messages` | `variant`, `visit`, the `overloaded` idiom | ⭐⭐⭐ |
| 3 | `best_performer`, `min_max_mean` | Structured bindings, `tuple` | ⭐ |
| 4 | `factorial`, `pow10_table` | `constexpr` (add it yourself!) | ⭐⭐ |
| 5 | `even_squares`, `top_symbols` | Ranges, views, projections | ⭐⭐ |
| 6 | `dot` | `span`, `subspan` | ⭐ |
| 7 | `split` | `string_view` without copies | ⭐⭐ |
| 8 | `make_counter`, `compose` | Stateful lambdas, `std::function` | ⭐⭐ |
| 9 | `weekdays_between`, `third_friday` | `chrono` calendars (option expiry!) | ⭐⭐ |
| 10 | `format_trade` | `std::format` | ⭐ |

## 🎯 Bonus Exercises

1. **Proving constexpr** ⭐ – In [`playground/main.cpp`](../playground/main.cpp): `static_assert(ex::factorial(10) == 3628800);`
   and `static_assert(ex::pow10_table()[5] == 100000);`. This only compiles once your functions are `constexpr`.
2. **`std::expected` (C++23)** ⭐⭐ – Write `parse_price(std::string_view) -> std::expected<std::int64_t, ParseError>`.
   Compile with `-std=c++23` (g++ ≥ 12). Compare with exceptions: which is better on the hot path?
3. **Exchange calendar** ⭐⭐ – Extend `weekdays_between` with a list of holidays (`std::set<sys_days>`). Compute the
   trading days of the current year on the NYSE (or your local exchange – look up the holidays).
4. **Dangling view** ⭐ – Write `std::string_view bad = std::string("temp");` and use `bad`. Under WSL/Linux with ASan:
   what does the sanitizer report?
5. **Benchmarking `variant` vs. `virtual`** ⭐⭐⭐ – Process 10⁷ messages, once with `visit` and once via a
   virtual base class with `unique_ptr`. Release build; explain the result (cache, indirection, heap).

## ✍️ Comprehension Questions

1. When does a function return `optional<T>`, when does it throw an exception, and when does it return `expected`?
2. Why is `std::variant` often better than a class hierarchy for exchange messages?
3. What is the difference between `constexpr`, `consteval` and `constinit`?
4. Why are views "lazy"? What happens if the underlying container dies before the view?
5. When is `std::function` expensive? How do you avoid the cost?
6. What is an init capture (`[x = std::move(y)]`), and what do you need it for?
7. Why is the third Friday important for options traders?

## 📚 Resources

- *C++17 – The Complete Guide* and *C++20 – The Complete Guide* (Nicolai Josuttis)
- [cppreference: Ranges](https://en.cppreference.com/w/cpp/ranges) and [chrono calendar](https://en.cppreference.com/w/cpp/chrono)
- CppCon "Back to Basics: Lambdas" and "C++20 Ranges in Practice"
- [modernescpp.com](https://www.modernescpp.com/) (Rainer Grimm)

## ✅ Completion Checklist

- [ ] `test_modern` → 11 passed
- [ ] Bonus 1 (static_assert) compiles
- [ ] Comprehension questions answered
