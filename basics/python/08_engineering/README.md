# 🛠️ Python 08 – Software Engineering

> **Goal:** Turn scripts into maintainable software: package structure, tests, types, linting, CLI, logging, CI.
> This is exactly what separates "knows Python" from "can write production code in a team", and it is exactly what
> quant developer interviews and code reviews look for.
> **Duration:** ~2 weeks · **Prerequisites:** [02_advanced](../02_advanced/README.md) · **Phase:** 2
> **Extra packages:** `pip install mypy hypothesis pytest-cov pre-commit typer`

---

## 🎯 Learning Objectives

- [ ] A real package with a `src` layout and `pyproject.toml`, installed with `pip install -e .`
- [ ] pytest like a professional: fixtures, `parametrize`, `tmp_path`, `monkeypatch`, coverage
- [ ] **Property-based testing** with `hypothesis`
- [ ] Static type checking with `mypy --strict`
- [ ] Linting & formatting with `ruff`, automated via `pre-commit`
- [ ] `logging` instead of `print`, configuration via TOML, a CLI with `argparse` or `typer`
- [ ] Continuous integration with GitHub Actions
- [ ] Notebook hygiene: notebooks for exploring, modules for the code

## 📖 Theory Overview

| Topic | Key idea |
|---|---|
| src layout | `src/quantlib/...` prevents tests from accidentally importing the local folder instead of the installed package |
| Test pyramid | Many fast unit tests, some integration tests, few end-to-end tests |
| Property-based | Instead of examples you state **properties** ("drawdown always lies in [0, 1]"), and hypothesis searches for counterexamples |
| Types | Types are executable documentation. `mypy --strict` finds bugs before they corrupt a backtest result |
| Reproducibility | Pinned dependencies (lockfile), fixed seeds, versioned data. A research result that cannot be reproduced is worthless |
| Logging | Log levels (DEBUG/INFO/WARNING/ERROR), timestamps, one logger per module: `logging.getLogger(__name__)` |

## 🧪 Exercises

Work in `basics/python/08_engineering/quantlib/`. This package becomes the **foundation of your projects**.

| # | Exercise | ⭐ |
|---|---|---|
| 1 | **Create the package:** `quantlib/pyproject.toml` and `quantlib/src/quantlib/{returns,risk,io}.py`. Move your best functions from modules 01–04 into it (returns, drawdown, VWAP, bars …), then `pip install -e .` | ⭐⭐ |
| 2 | **Test suite:** `quantlib/tests/` with pytest, at least 90 % coverage (`pytest --cov=quantlib --cov-report=term-missing`). Use fixtures for sample data and `parametrize` for edge cases | ⭐⭐ |
| 3 | **Property-based:** write 4 hypothesis tests, e.g. `0 <= max_drawdown(p) <= 1`, "the SMA of a constant is the constant", `rle_decode(rle_encode(s)) == s`, "Rational behaves like `fractions.Fraction`". Did hypothesis find a bug? | ⭐⭐ |
| 4 | **Types:** `mypy --strict src/` without errors. Use `numpy.typing.NDArray[np.float64]`, `Protocol`, `TypedDict` where it makes sense | ⭐⭐ |
| 5 | **Lint & format:** `ruff check` and `ruff format`, wired up via `.pre-commit-config.yaml`. From now on both run before every commit | ⭐ |
| 6 | **CLI:** `quantlib stats data/prices.csv --window 20 --format table\|json` with `typer` (or `argparse`). Exit codes: 0 = ok, 2 = invalid input. `-v` / `-vv` control the log level | ⭐⭐ |
| 7 | **Configuration:** load backtest parameters from `config.toml` (`tomllib`) into a `@dataclass(frozen=True)` with validation. Invalid configurations produce understandable error messages | ⭐⭐ |
| 8 | **CI:** a workflow in `.github/workflows/` at the repo root that runs ruff, mypy and pytest on every push (matrix Python 3.12 & 3.13). The repo already ships [`checks.yml`](../../../.github/workflows/checks.yml) as a starting point – extend it or add your own. For this you need to push the repo to GitHub | ⭐⭐ |
| 9 | **Notebook hygiene:** a notebook that imports *only* `quantlib` and shows results. It must run without errors after "Restart & Run All". Strip outputs before committing (`nbstripout`) | ⭐ |
| 10 | **Code review exercise:** re-read your own code from module 01 after 6 weeks. Write 10 review comments as if for a colleague and apply them | ⭐ |

## ✍️ Comprehension Questions

1. What is the difference between `pip install .` and `pip install -e .`?
2. When is a test a good test? (Fast, deterministic, tests behavior rather than implementation, one clear cause when it fails)
3. What is the difference between a mock, a stub and a fake? When is mocking harmful?
4. Why is 100 % coverage no proof of correct code?
5. How do you make sure a research result is reproducible in 6 months? (Code version, data version, seeds, environment)
6. Why should you almost never write `except Exception: pass`?

## 📚 Resources

- [Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/)
- [pytest docs: How-to guides](https://docs.pytest.org/en/stable/how-to/index.html)
- [Hypothesis Quickstart](https://hypothesis.readthedocs.io/en/latest/quickstart.html)
- [mypy cheat sheet](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html)
- [The Missing Semester of Your CS Education](https://missing.csail.mit.edu/) (MIT), lectures on Git, the shell and debugging

## ✅ Completion Checklist

- [ ] `quantlib` is installable, tested (≥ 90 %), typed and linted
- [ ] pre-commit hooks active
- [ ] CI runs green on GitHub
- [ ] Comprehension questions answered
