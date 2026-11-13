# 📏 Conventions & Workflow

## 1. The Flow of an Exercise

```
read the module README  →  look up the theory  →  replace the stub in ex_*.py / ex_*.hpp
        →  run the test  →  passing? → clean up → commit  →  next exercise
                            failing? → read the message, debug, do NOT change the test
```

- **Never change the tests.** If you find a genuine bug in a test, please [open an issue](../CONTRIBUTING.md) or fix it in a separate commit (`fix(tests): ...`).
- **Think for yourself first:** 30–45 minutes of your own attempt before you look for help. Then documentation and textbooks first, not finished solutions.
- **Getting help is allowed**, but afterwards write down in your own words *which idea you were missing*. That is how you learn from it.
- The stubs prescribe signatures and docstrings. You may freely add helper functions, classes and private members.

## 2. Reading Test Results

| Output | Meaning |
|---|---|
| `passed` / `[ PASS ]` | solved ✅ |
| `failed` / `[ FAIL ]` | implemented, but wrong. Read the message |
| `todo` / `[ TODO ]` | stub not replaced yet (`NotImplementedError` or `todo()`) |

This is made possible by [`conftest.py`](../conftest.py) in the repo root and by [`check.hpp`](../basics/cpp/common/check.hpp) for C++.

## 3. Files & Folders

- Exercise files are named `ex_<topic>.py` / `ex_<topic>.hpp`, tests `test_ex_<topic>.py` / `test_<topic>.cpp`
- Visualizations: `plots.py` in the module folder, output to `figures/` (create the folder in code: `Path(__file__).parent / "figures"`)
- **Python file names must be unique across the entire repo.** pytest imports every module by its file name.
  Never name your own files like libraries (`numpy.py`, `pandas.py`, `math.py` …) – that "shadows" the real library
- Data belongs in `data/` (ignored by Git). You can deliberately add small sample files with `git add -f`
- Your own notes per module, optionally, in `notes.md`

## 4. Code Style

**Python**
- PEP 8 via `ruff` (configuration in [`pyproject.toml`](../pyproject.toml)): `ruff check .` and `ruff format .`
- Type hints everywhere. Docstrings in English
- No global random state: pass `rng = np.random.default_rng(seed)` as a parameter

**C++**
- Formatting via [`.clang-format`](../.clang-format): `clang-format -i file.cpp`
- Names: functions/variables `snake_case`, types `PascalCase`, private members with a trailing underscore (`size_`), constants `kName`
- No raw `new`/`delete` outside of RAII classes. `const` and `noexcept` where appropriate. Integer ticks for prices

## 5. Git Workflow

- **Small commits** after every solved exercise. Commit messages in the style `type(scope): what`:
  ```
  feat(py-core): moving_average in O(n)
  feat(cpp-memory): Buffer with the rule of five
  docs(math-prob): add derivation of E[HH] = 6
  fix(p03): cancel in the middle of a queue
  ```
  Types: `feat` (exercise/feature), `fix`, `docs`, `test`, `refactor`, `perf`, `chore`
- **Branches for projects:** `git switch -c project/p03-orderbook`, merge into `main` when a milestone is done
- You may commit basics directly to `main`
- Never commit: `.venv/`, `build/`, data, credentials, private journal entries. The [`.gitignore`](../.gitignore) takes care of the usual cases

## 6. Symbols in the READMEs

| Symbol | Meaning |
|---|---|
| 🧪 | Coding exercise with an automated test |
| 📊 | Visualization (check it against the [chart checklist](../basics/python/05_matplotlib/README.md#-checklist-good-charts)) |
| ✍️ | Theory/derivation on paper |
| 🎯 | Interview question: answer out loud, with a time limit |
| ⭐ ⭐⭐ ⭐⭐⭐ | easy · medium · hard |

## 7. Tracking Progress

1. **[TODO.md](../TODO.md)**: tick off the checkboxes and commit them
2. **`python scripts/progress.py`**: an overview of the tests (Python & C++) and the TODO checkboxes
3. **[Journal](../journal/README.md)**: a 10-minute review once a week

## 8. Creating New Modules or Projects

Use the templates in [`docs/templates/`](templates/):
- [`MODULE_TEMPLATE.md`](templates/MODULE_TEMPLATE.md) for a new basics module
- [`PROJECT_TEMPLATE.md`](templates/PROJECT_TEMPLATE.md) as the README for portfolio projects
- [`RESEARCH_MEMO_TEMPLATE.md`](templates/RESEARCH_MEMO_TEMPLATE.md) for research results
