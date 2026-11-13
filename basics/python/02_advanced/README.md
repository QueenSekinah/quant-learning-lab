# 🐍 Python 02 – Advanced Python

> **Goal:** Write code that doesn't just work but *feels* like good Python:
> clear classes, protocols, generators, decorators, context managers.
> **Duration:** ~2 weeks · **Prerequisites:** [01_core](../01_core/README.md) · **Phase:** 1
> **Files:** [`ex_advanced.py`](ex_advanced.py) · [`test_ex_advanced.py`](test_ex_advanced.py)

```powershell
pytest basics/python/02_advanced
```

Why this matters for quant roles: research code quickly turns into production code. A backtester,
a data pipeline job or an order gateway is built from exactly these building blocks –
events (exercise 8), strategies behind an interface (exercise 9), clean error handling
(exercise 3) and exact arithmetic (exercise 2).

---

## 🎯 Learning Objectives

- [ ] Design classes: invariants, encapsulation (`_private`), properties, `@staticmethod`/`@classmethod`
- [ ] Use `dataclasses` (incl. `frozen=True`, `__post_init__`) deliberately
- [ ] Python data model: `__eq__`, `__hash__`, `__lt__`, `__add__`/`__radd__`, `__len__`, `__getitem__`, `__iter__`, `__contains__`
- [ ] Iterator protocol & generators (`yield`), lazy evaluation, `itertools`
- [ ] Decorators and decorator factories, `functools.wraps`
- [ ] Context managers (class-based and `@contextmanager`), guarantees under exceptions
- [ ] Protocols / duck typing (`typing.Protocol`), type hints
- [ ] Custom exception hierarchies

## 📖 Theory Overview

| Topic | Key idea |
|---|---|
| Data model | For `a + b` Python calls `a.__add__(b)`; on `NotImplemented` → `b.__radd__(a)` |
| `__eq__` & `__hash__` | Equal objects **must** have equal hashes. If you define `__eq__`, you lose the default hash |
| Generators | A function with `yield` → produces values *on demand*; perfect for streams (ticks, log lines) |
| Decorators | `@d` above `def f` is just `f = d(f)`. Factory: `@retry(3)` → `f = retry(3)(f)` |
| Context managers | `__enter__`/`__exit__` – guaranteed cleanup (files, locks, connections) |
| Protocol | Structural typing: "has an `on_price` method" instead of "inherits from a base class" |
| Composition > inheritance | Prefer plugging objects together over deep class hierarchies |

## 🧪 Coding Exercises (with tests) → `ex_advanced.py`

| # | Exercise | Topic | ⭐ |
|---|---|---|---|
| 1 | `Order` | Frozen dataclass, validation in `__post_init__`, property | ⭐ |
| 2 | `Rational` | Operator overloading, `NotImplemented`, `__hash__`, `total_ordering` | ⭐⭐ |
| 3 | `Portfolio` | State & invariants, custom exceptions, defensive copies | ⭐⭐ |
| 4 | `rolling_window`, `batched` | Generators, laziness, infinite iterators | ⭐⭐ |
| 5 | `memoize`, `retry` | Decorators & decorator factories | ⭐⭐ |
| 6 | `Timer`, `temporary_attribute` | Context managers (class & generator) | ⭐⭐ |
| 7 | `Range` | Sequence protocol, O(1) `__contains__`, edge cases with negative `step` | ⭐⭐⭐ |
| 8 | `EventBus` | Closures, callbacks, publish/subscribe | ⭐⭐ |
| 9 | `MovingAverageCrossStrategy` | Protocol, O(1) updates with running sums | ⭐⭐ |

## 🎯 Bonus Exercises

1. **Order book light** ⭐⭐⭐ – Using `dataclass` + `heapq`, build a mini order book that accepts limit orders
   and matches them when they cross. (The full version comes later in C++ in project
   [P03](../../../projects/P03_order_book_engine/README.md).)
2. **Your own `lru_cache`** ⭐⭐ – with `maxsize`, statistics (`hits`, `misses`) and `cache_clear()`.
3. **Plugin system** ⭐⭐ – Register strategies via a decorator: `@register("ma_cross")`.
   Afterwards: `create_strategy("ma_cross", short=5, long=20)`.
4. **Typing exercise** ⭐ – Make `mypy --strict ex_advanced.py` run without errors. What do you learn from it?

## ✍️ Comprehension Questions

1. What happens with `1 + Rational(1, 2)`? Explain the role of `__radd__` and `NotImplemented`.
2. Why must a mutable object with value equality not be hashable?
3. What is the difference between an iterable and an iterator? Can you iterate over a generator twice?
4. What does `functools.wraps` do, and what breaks without it?
5. Why does `Portfolio.positions` return a copy? What would be the danger without it?
6. What is the difference between `@staticmethod`, `@classmethod` and a regular method?
7. When is a `dataclass` the wrong choice?
8. Duck typing vs. inheritance: what are the pros and cons of `Protocol` compared to `abc.ABC`?

## 📚 Resources

- *Fluent Python* (2nd ed.), parts III–V: data model, functions as objects, iterators, context managers
- [Python Data Model](https://docs.python.org/3/reference/datamodel.html) – the reference for all `__dunder__` methods
- [PEP 544 – Protocols](https://peps.python.org/pep-0544/)
- *Architecture Patterns with Python* (Percival & Gregory) – free online, for later

## ✅ Completion Checklist

- [ ] `pytest basics/python/02_advanced` → all green
- [ ] At least 2 bonus exercises done
- [ ] Comprehension questions answered
- [ ] [`TODO.md`](../../../TODO.md) updated
