# 🐍 Python 01 – Core Language

> **Goal:** Master Python so well that the language is never the problem – only the task is.
> **Duration:** ~1–2 weeks · **Prerequisites:** none · **Phase:** 1
> **Files:** [`ex_core.py`](ex_core.py) (your solutions) · [`test_ex_core.py`](test_ex_core.py) (tests – do not modify)

```powershell
pytest basics/python/01_core            # all exercises
pytest basics/python/01_core -k vwap    # a single exercise
```

**Rule:** Standard library only – no numpy/pandas. The point is to understand the language itself.

---

## 🎯 Learning Objectives

- [ ] Know the built-in data types and their **complexities** (list, tuple, dict, set, str)
- [ ] Understand mutability, references & aliasing (why `b = a` is not a copy)
- [ ] Write clean functions: defaults, `*args/**kwargs`, keyword-only, type hints
- [ ] Use comprehensions, `enumerate`, `zip` and slicing fluently
- [ ] Apply `collections` (Counter, defaultdict, deque) and `sorted(key=...)`
- [ ] Raise & catch exceptions deliberately, validate inputs
- [ ] Recursion vs. iteration, first steps in dynamic programming

## 📖 Theory Overview

| Topic | What you need to know | Read more |
|---|---|---|
| Numbers | `int` is arbitrarily large; `float` is an IEEE-754 double → `0.1 + 0.2 != 0.3` | [Floating Point Arithmetic](https://docs.python.org/3/tutorial/floatingpoint.html) |
| Containers | `list` append O(1)*, `insert(0)` O(n), `x in list` O(n) vs. `x in set` O(1) | [TimeComplexity](https://wiki.python.org/moin/TimeComplexity) |
| Mutability | list/dict/set are mutable, tuple/str/frozenset are not; the default-argument trap `def f(acc=[])` | Fluent Python ch. 6 |
| Iteration | Iterables vs. iterators, `enumerate`, `zip`, `itertools` | [itertools docs](https://docs.python.org/3/library/itertools.html) |
| Functions | Scope (LEGB), closures, lambdas, `functools` | Python tutorial ch. 4 |
| Strings | f-strings, `split/join/strip`, the `re` module | [Regex HOWTO](https://docs.python.org/3/howto/regex.html) |
| Errors | `raise ValueError(...)`, `try/except/else/finally`, custom exceptions | Python tutorial ch. 8 |
| Files | `with open(...)`, `pathlib.Path`, `csv`, `json`, `datetime` | Python docs |

## 🧪 Coding Exercises (with tests) → `ex_core.py`

| # | Function | Topic | ⭐ |
|---|---|---|---|
| 1 | `simple_returns` | Lists, `zip`, comprehensions | ⭐ |
| 2 | `cumulative_return` | Loops, generators as input | ⭐ |
| 3 | `moving_average` | Sliding window in **O(n)** (runtime is tested!) | ⭐⭐ |
| 4 | `max_drawdown` | Running maximum – a risk-management classic | ⭐⭐ |
| 5 | `vwap` | Validation, `ValueError` | ⭐ |
| 6 | `parse_trade` | String parsing, `datetime`, robust input handling | ⭐⭐ |
| 7 | `net_positions` | `dict` / `defaultdict` | ⭐ |
| 8 | `top_k_words` | `Counter`, regex, sorting with `key` | ⭐⭐ |
| 9 | `is_balanced` | Stack | ⭐⭐ |
| 10 | `binary_search` | O(log n), edge cases (first occurrence!) | ⭐⭐ |
| 11 | `flatten` | Recursion | ⭐⭐ |
| 12 | `count_change` | Dynamic programming | ⭐⭐⭐ |
| 13 | `rle_encode` / `rle_decode` | String algorithms | ⭐⭐ |
| 14 | `primes_up_to` | Sieve of Eratosthenes | ⭐⭐ |

> 💡 When you are stuck: try on your own for 30 minutes, then re-read the docstring, then look for
> **one** hint (documentation, not a solution). Write down *what* you were missing.

## 🎯 Bonus Exercises (no tests – create your own file)

1. **Mental math trainer** (`mental_math.py`) ⭐⭐
   CLI program: random problems (+, −, ×, ÷ with integer results), 120-second time limit,
   score, high scores in `highscores.json`. Afterwards, use it every day →
   [interview/01_mental_math](../../../interview/01_mental_math/README.md).
2. **FIFO PnL calculator** (`fifo_pnl.py`) ⭐⭐⭐ – *a real interview question!*
   Given a list of trades `(symbol, side, qty, price)`, compute the **realized PnL** per
   symbol using FIFO (shares bought first are sold first) and the remaining open
   position with its cost basis. Careful: short positions (SELL first, then BUY) must work too.
   Hint: one `collections.deque` per symbol. Write 5 test cases yourself.
3. **Project Euler 1–10** (`euler.py`) ⭐–⭐⭐ – [projecteuler.net](https://projecteuler.net/archives).
   Solve each problem so that it runs in < 1 second.

## ✍️ Comprehension Questions (answer out loud – like in an interview)

1. Why is `0.1 + 0.2 != 0.3`? How would you store prices at an exchange? *(Keywords: integer ticks, `decimal`)*
2. What is the complexity of `x in list`, `x in set`, `list.append`, `list.insert(0, x)`, `dict[key]`? Why?
3. What happens with `def f(x, acc=[]): acc.append(x); return acc` when you call `f(1)` twice?
4. How does a `dict` work internally? Why must keys be hashable, and why is a list not hashable?
5. Difference between `is` and `==`? Shallow copy vs. deep copy?
6. Why is `sorted` **stable**, and why was that useful in exercise 8?
7. When is a generator better than a list? *(Memory, infinite streams, market data)*
8. Recursion vs. iteration: what is Python's recursion limit, and why is there no tail-call optimization?

## 📚 Resources

- [Official Python tutorial](https://docs.python.org/3/tutorial/) – chapters 3–9
- *Fluent Python* (Ramalho), chapters 1–7 – **the** book for idiomatic Python
- [Python Tutor](https://pythontutor.com/) – visualizes references & aliasing step by step
- *Effective Python* (Slatkin) – 90 concrete best practices

## ✅ Completion Checklist

- [ ] `pytest basics/python/01_core` → all green
- [ ] At least 2 bonus exercises done
- [ ] All comprehension questions answered out loud, in your own words
- [ ] Entry in [`TODO.md`](../../../TODO.md) checked off and committed
