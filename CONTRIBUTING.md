# Contributing

Thanks for helping to make this learning lab better! Contributions of all sizes are welcome.

## What Is Especially Helpful

- 🐛 **Bugs in tests or exercises** – a test that rejects a correct solution, an ambiguous docstring, a wrong expected value
- ❌ **Wrong content** – a mistake in an explanation, a formula or an interview solution
- 🔗 **Broken links** or outdated resources
- ✏️ **Clarity** – explanations that could be easier to follow
- 💡 **New exercises, interview problems or project ideas** (please open an issue first to discuss them)

## What Not to Submit

- **Solutions to the exercises.** The stubs (`raise NotImplementedError` / `todo()`) are meant to stay empty so that
  everyone can solve them on their own. Keep your solutions in your own fork.
- Confidential interview questions from real interviews (many firms ask candidates not to share them).

## How to Contribute

1. **Open an issue** describing the problem (for a failing test: the module, your environment and the error message).
2. **Fork** the repo and create a branch: `git switch -c fix/<short-description>`.
3. Make your change. If you change a test, make sure a correct reference solution still passes it –
   verify this locally and briefly describe how in the pull request (don't commit the solution itself).
4. Run the checks:
   ```bash
   pytest basics -q                                   # must run without errors (todo is fine)
   cd basics/cpp && cmake --preset debug && cmake --build --preset debug
   ```
5. Use a commit message in the style `type(scope): what`, e.g. `fix(math-04): tolerance in test_bootstrap_ci`
   (see [docs/CONVENTIONS.md](docs/CONVENTIONS.md)), and open a pull request.

## Style

- Everything is written in **English**.
- Python: `ruff check` and `ruff format` (configuration in [`pyproject.toml`](pyproject.toml)), type hints, docstrings.
- C++: C++20, formatted with [`.clang-format`](.clang-format).
- Markdown: one module README follows the structure of [`docs/templates/MODULE_TEMPLATE.md`](docs/templates/MODULE_TEMPLATE.md).
  Remember to escape pipes inside tables (`\|`).

By contributing, you agree that your contributions are licensed under the repository's licenses
([MIT](LICENSE) for code, [CC BY 4.0](LICENSE-CONTENT.md) for content).
