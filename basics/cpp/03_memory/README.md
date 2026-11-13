# 🧠 C++ 03 – Memory, RAII & Move Semantics

> **Goal:** Master ownership and object lifetimes so confidently that memory leaks,
> dangling pointers and double `delete` never happen to you. Low-latency systems depend on managing memory
> **deliberately**, and interviews ask about it constantly.
> **Duration:** ~2–3 weeks · **Prerequisites:** [02_stl](../02_stl/README.md) · **Phase:** 1–2
> **Files:** [`ex_memory.hpp`](ex_memory.hpp) · [`test_memory.cpp`](test_memory.cpp)

```powershell
cmake --build --preset debug; build/debug/test_memory.exe
```

> ⚠️ The stubs have **empty destructors** and **no `noexcept`** on the move operations. A `todo()` inside a
> `noexcept` function would terminate the program via `std::terminate`. As soon as you implement them:
> add `noexcept` (the tests check for it)!

---

## 🎯 Learning Objectives

- [ ] Stack vs. heap, automatic vs. dynamic lifetime
- [ ] **RAII**: acquire resources in the constructor and release them in the destructor, even when exceptions occur
- [ ] **Rule of zero / three / five**, the copy-and-swap idiom
- [ ] **Move semantics**: lvalue/rvalue, `std::move` is just a cast, the moved-from state, `noexcept`
- [ ] Smart pointers: `unique_ptr` (the default), `shared_ptr` (rarely really needed), `weak_ptr` (against cycles)
- [ ] Memory layout: `sizeof`, `alignof`, padding, contiguous memory, cache lines (64 bytes)
- [ ] Custom allocation: arena/bump allocator, placement new, object pools

## 📖 Theory Overview

| Topic | Key idea |
|---|---|
| RAII | Resources belong to an object. When the object leaves its scope, the destructor cleans up – always, even on exceptions |
| Rule of zero | If your class owns only RAII members (`vector`, `unique_ptr`, `string`), you write **none** of the 5 functions yourself |
| Rule of five | If you manage a raw resource, you need a destructor, copy constructor and copy assignment, and move constructor and move assignment |
| `std::move` | Moves nothing! It is just `static_cast<T&&>`. The moving happens in the move constructor |
| `noexcept` on move | `std::vector` only moves elements when it grows if the move constructor is `noexcept`. Otherwise it copies! |
| `shared_ptr` costs | A control block on the heap, **atomic** reference counting on every copy |
| Padding | `struct {char a; double b; char c;}` takes 24 bytes, reordered only 16 |
| Bump allocator | An allocation costs just an addition plus alignment, no system calls. Ideal for short-lived per-message objects |

## 🧪 Coding Exercises (with tests) → `ex_memory.hpp`

| # | Class / function | Topic | ⭐ |
|---|---|---|---|
| 1 | `Buffer` | Rule of five, deep copy, move, copy-and-swap. **Leaks are counted!** | ⭐⭐⭐ |
| 2 | `UniquePtr<T>`, `make_unique_ptr` | Exclusive ownership, `= delete`, perfect forwarding | ⭐⭐ |
| 3 | `SharedPtr<T>` | Reference counting, control block | ⭐⭐⭐ |
| 4 | `Matrix`, `operator*` | Contiguous memory, row-major, loop order | ⭐⭐ |
| 5 | `build_list`, `reverse_list`, … | Ownership chains with `unique_ptr` | ⭐⭐ |
| 6 | `Arena` | Alignment, placement new, bump allocation | ⭐⭐⭐ |
| 7 | `count_occurrences` | `string_view` as a non-owning view | ⭐ |

## 🎯 Bonus Exercises

1. **Padding detective** ⭐ – Define a `struct Order { char side; double price; int qty; char type; long long id; }`.
   Print `sizeof` and the `offsetof` of every field. Reorder the fields so that the struct becomes as small as possible.
2. **Find the bug** ⭐⭐ – Each snippet contains a memory error. Find it, explain it and demonstrate it under WSL/Linux with
   `-fsanitize=address`:
   ```cpp
   std::string_view name() { std::string s = "AAPL"; return s; }              // (a)
   const int& max_ref(int a, int b) { return a > b ? a : b; }                 // (b)
   std::vector<int> v{1,2,3}; int& r = v[0]; v.push_back(4); r = 7;           // (c)
   auto p = std::make_unique<int>(1); auto q = std::move(p); *p = 2;          // (d)
   int* a = new int[10]; delete a;                                            // (e)
   ```
3. **`weak_ptr` against cycles** ⭐⭐ – Build two objects that hold each other via `shared_ptr`. Show with
   destructor output that this is a leak, and fix it with `weak_ptr`.
4. **Object pool** ⭐⭐⭐ – `ObjectPool<T, N>` with a free list: `acquire()` and `release(T*)` in O(1), with no heap allocation
   after construction. You will use this data structure in [P03](../../../projects/P03_order_book_engine/README.md).
5. **Recursive destruction** ⭐⭐ – Use `build_list` to build a list of 10⁶ nodes and let it be destroyed. What happens
   (stack overflow)? Write `free_list_iteratively` to solve the problem.

## ✍️ Comprehension Questions

1. What is RAII, and why does it make `try/finally` unnecessary in C++?
2. When *exactly* is the copy constructor called, and when the move constructor? What is copy elision / RVO?
3. What state is an object in after a move? What may you still do with it?
4. Why is `std::make_unique<T>(...)` better than `std::unique_ptr<T>(new T(...))`?
5. Why should the move constructor be `noexcept`? Explain it using `std::vector::push_back` as an example.
6. When is `shared_ptr` the right choice? Why do low-latency teams avoid it on the hot path?
7. Why is stack allocation faster than heap allocation?
8. What is alignment, and what happens on a misaligned access?

## 📚 Resources

- *Effective Modern C++* (Scott Meyers), chapters 4 (smart pointers) and 5 (move semantics). **Required reading**
- [learncpp.com](https://www.learncpp.com/), the chapters on move semantics and smart pointers
- CppCon "Back to Basics: Move Semantics" and "Back to Basics: Smart Pointers"
- [What Every Programmer Should Know About Memory](https://people.freebsd.org/~lstewart/articles/cpumemory.pdf) (Ulrich Drepper), chapter 3

## ✅ Completion Checklist

- [ ] `test_memory` → 15 passed (incl. the `noexcept` checks)
- [ ] Bonus 2 (find the bug) reproduced with a sanitizer under WSL/Linux
- [ ] Bonus 4 (object pool) done
- [ ] Comprehension questions answered
