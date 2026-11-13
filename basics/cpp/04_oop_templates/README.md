# 🧩 C++ 04 – OOP & Templates

> **Goal:** Master dynamic polymorphism (`virtual`) and static polymorphism (templates, CRTP, concepts)
> and know what each costs at runtime. HFT code is full of templates because they allow abstraction **without**
> runtime cost.
> **Duration:** ~2–3 weeks · **Prerequisites:** [03_memory](../03_memory/README.md) · **Phase:** 2
> **Files:** [`ex_oop_templates.hpp`](ex_oop_templates.hpp) · [`test_oop_templates.cpp`](test_oop_templates.cpp)

```powershell
cmake --build --preset debug; build/debug/test_oop_templates.exe
```

---

## 🎯 Learning Objectives

- [ ] Classes, constructors, access specifiers, `override`/`final`, virtual destructors
- [ ] **vtable & vptr**: how a virtual call works and what it costs (indirection, no inlining)
- [ ] Function and class templates, template argument deduction, specialization
- [ ] **CRTP** for static polymorphism
- [ ] **Concepts** (C++20) instead of SFINAE
- [ ] Variadic templates & fold expressions
- [ ] Operator overloading and `<=>` (spaceship)
- [ ] Type traits and `if constexpr`
- [ ] The iterator abstraction: generic code over `vector`, `list` and raw arrays

## 📖 Theory Overview

| Topic | Key idea |
|---|---|
| Virtual call | Object → vptr → vtable → function pointer. Costs a few nanoseconds and blocks inlining, often with a cache miss |
| Virtual destructor | Mandatory as soon as you delete through a base-class pointer. Otherwise it is UB |
| Slicing | `Base b = derived;` copies only the base part. Polymorphism only works through a reference or a pointer |
| Templates | The compiler generates separate code per type. That is fast, but increases compile time and binary size |
| CRTP | `class D : Base<D>`. The base calls `static_cast<D&>(*this).impl()`, resolved at **compile time** |
| Concepts | Readable template constraints and clear error messages: `template <std::floating_point T>` |
| Fixed point | Store prices as integer ticks (int64): exact, fast, comparable. Exchange protocols do exactly the same |

## 🧪 Coding Exercises (with tests) → `ex_oop_templates.hpp`

| # | Class / function | Topic | ⭐ |
|---|---|---|---|
| 1 | `Stock`, `CallOption`, `PutOption`, `Portfolio` | Inheritance, `virtual`, `unique_ptr` in a container | ⭐⭐ |
| 2 | `RingBuffer<T, N>` | Class template with a non-type parameter, modulo indices | ⭐⭐ |
| 3 | `OnlineStats<T>` | Concepts, **Welford's algorithm** (numerically stable!) | ⭐⭐ |
| 4 | `Circle`, `Rectangle`, `total_area` | CRTP, static polymorphism | ⭐⭐ |
| 5 | `total_notional` | Using a given concept | ⭐⭐ |
| 6 | `sum_all`, `concat`, `all_equal` | Variadic templates, fold expressions | ⭐⭐ |
| 7 | `FixedPrice` | Operator overloading, `<=>`, fixed-point arithmetic | ⭐⭐⭐ |
| 8 | `type_category<T>` | Type traits, `if constexpr` | ⭐ |
| 9 | `max_value` | `iterator_traits`, generic algorithms | ⭐⭐ |

## 🎯 Bonus Exercises

1. **Measuring vtable cost** ⭐⭐⭐ – Sum 10⁷ areas once via `std::vector<std::unique_ptr<VirtualShape>>` and once
   via `std::vector<Circle>` (CRTP). Measure in a release build. Look at both on [godbolt.org](https://godbolt.org).
   Is the CRTP call inlined?
2. **sizeof with a vptr** ⭐ – Compare the `sizeof` of a class with and without a virtual function. Where does the vptr live?
3. **Type erasure** ⭐⭐⭐ – Build an `AnyStrategy` class that can hold arbitrary types with `on_price(double) -> int`
   without them inheriting from a base class (the principle behind `std::function`).
4. **Policy-based design** ⭐⭐ – `OrderBook<PriceLevelContainer>` as a template that works with `std::map` or a sorted
   `std::vector`. Benchmark both variants (preparation for [P03](../../../projects/P03_order_book_engine/README.md)).
5. **`std::variant` instead of inheritance** ⭐⭐ – Rebuild exercise 1 with `std::variant<Stock, CallOption, PutOption>` and `std::visit`.
   Pros and cons? (A preview of [05_modern](../05_modern/README.md))

## ✍️ Comprehension Questions

1. How does a virtual function call work at the machine level? Why can the compiler usually not inline it?
2. Why does a polymorphic base class need a virtual destructor? What happens without one?
3. What is object slicing? How do you prevent it?
4. CRTP vs. `virtual`: when do you use which? What can CRTP *not* do? (Heterogeneous containers!)
5. Why does template code (almost always) live in the header?
6. Why is Welford's algorithm more stable than `E[x²] − E[x]²`? (See the test with values around 10⁹.)
7. Why do exchanges compute with integer ticks instead of `double`?
8. What does `= default` do for `operator<=>`, and when is it enough?

## 📚 Resources

- *C++ Templates: The Complete Guide* (Vandevoorde, Josuttis, Gregor), as a reference
- *C++ Software Design* (Klaus Iglberger), design patterns in modern C++ (type erasure, strategy, visitor)
- CppCon "Back to Basics: Templates" and "Back to Basics: Virtual Dispatch"
- [cppreference: Constraints and concepts](https://en.cppreference.com/w/cpp/language/constraints)

## ✅ Completion Checklist

- [ ] `test_oop_templates` → 13 passed
- [ ] Bonus 1 (vtable cost) with measurements
- [ ] Comprehension questions answered
