# 🔧 Setup – Preparing Your Development Environment

> Written primarily for **Windows 11 + VS Code**, with notes for **Linux and macOS**. Section 5 shows **WSL2 (Linux on Windows)**,
> which you need from phase 2 on at the latest for sanitizers, `gdb`, `valgrind` and `perf`.

## Requirements

| Tool | Version | Notes |
|---|---|---|
| Python | ≥ 3.12 (3.13 recommended) | [python.org](https://www.python.org/downloads/) or your package manager |
| C++ compiler | GCC ≥ 13 (C++20 incl. `<format>`) | Windows: MSYS2 UCRT64 · Linux: `build-essential` · macOS: `brew install gcc` |
| CMake | ≥ 3.25 | for the presets |
| Ninja | any recent | the generator used by the presets |
| Git | any recent | |

---

## 1. Git & GitHub

```powershell
git config --global user.name  "Your Name"
git config --global user.email "your-id+username@users.noreply.github.com"   # keeps your real email private
git config --global init.defaultBranch main
git config --global pull.rebase true
```

> 💡 You find your personal `noreply` address under GitHub → Settings → Emails ("Keep my email addresses private").
> Every commit you push contains the email address you configure here, and it becomes public.

Line endings are handled by the [`.gitattributes`](../.gitattributes) in the repo, so there is nothing to do.

**Get the repo:**
1. On GitHub, click **Fork** on [Kihyu/quant-learning-lab](https://github.com/Kihyu/quant-learning-lab) (or **Use this template** if available).
   Your solutions then live in your own copy.
2. Create an SSH key and add it to GitHub: `ssh-keygen -t ed25519 -C "your-github-username"`
3. `git clone git@github.com:<your-username>/quant-learning-lab.git`

> If your fork is public, your solutions are public too. Prefer a **private** copy if you don't want that
> (GitHub: "Import repository" or "Use this template" → private).

## 2. VS Code

When you open the folder, VS Code suggests the extensions from [`.vscode/extensions.json`](../.vscode/extensions.json). Install all of them.
They are Python, Pylance, Jupyter, Ruff, C/C++, CMake Tools, a Mermaid preview and WSL.

## 3. Python Environment

```powershell
# in the repo root
py -3.13 -m venv .venv                # Linux/macOS: python3 -m venv .venv
.\.venv\Scripts\Activate.ps1          # Linux/macOS: source .venv/bin/activate
                                      # on error: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
python -m pip install --upgrade pip
pip install -r requirements.txt

# Test: all exercises should show up as "todo"
pytest basics -q
```

Expected output: `... todo in X.XXs` and **no** errors. In VS Code, open the flask icon (Testing) on the left:
there you see all tests and can run them individually. Select the `.venv` interpreter in the bottom right.

> On Linux/macOS, change `python.defaultInterpreterPath` in [`.vscode/settings.json`](../.vscode/settings.json)
> to `${workspaceFolder}/.venv/bin/python`.

## 4. C++

### Windows (MSYS2 + CMake + Ninja)

```powershell
winget install Kitware.CMake Ninja-build.Ninja MSYS2.MSYS2
# in the MSYS2 UCRT64 shell:
pacman -S mingw-w64-ucrt-x86_64-gcc mingw-w64-ucrt-x86_64-gdb
# then add C:\msys64\ucrt64\bin to your PATH and check with:  g++ --version
```

> ⚠️ **Why the presets force `g++`:** without it, CMake may find an LLVM `clang++` first that targets the MSVC libraries.
> If those are missing, the build fails. The presets in [`basics/cpp/CMakePresets.json`](../basics/cpp/CMakePresets.json) therefore set
> `CMAKE_CXX_COMPILER=g++`. Requirement: `g++` must be on your `PATH`.

### Linux / WSL

```bash
sudo apt update && sudo apt install -y build-essential cmake ninja-build gdb
```

### macOS

```bash
brew install gcc cmake ninja
# Apple's /usr/bin/g++ is really clang – point the presets at the Homebrew GCC, e.g.:
cmake --preset debug -DCMAKE_CXX_COMPILER=g++-14
```

### Build & test (all platforms)

```powershell
cd basics/cpp
cmake --preset debug               # configure (once)
cmake --build --preset debug       # build
ctest --preset debug               # all modules (initially all "Failed", because of the todo stubs)
build/debug/test_basics.exe        # details for one module (Linux/macOS: build/debug/test_basics)
```

In VS Code: CMake Tools picks up the presets automatically because `cmake.sourceDirectory` is set in [`.vscode/settings.json`](../.vscode/settings.json).
Select the **debug** preset in the status bar at the bottom. Debugging works with F5 (gdb).

## 5. WSL2 (Ubuntu): recommended from phase 2 on (Windows only)

```powershell
wsl --install -d Ubuntu-24.04
```

In Ubuntu:
```bash
sudo apt update && sudo apt install -y build-essential cmake ninja-build gdb valgrind \
    clang clang-tidy clang-format python3-venv python3-pip git tmux htop linux-tools-generic

# Clone the repo into the Linux file system (NOT under /mnt/c – that is very slow)
cd ~ && git clone git@github.com:<your-username>/quant-learning-lab.git && cd quant-learning-lab
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
cd basics/cpp && cmake --preset asan && cmake --build --preset asan && ctest --preset asan
```

VS Code: install the "WSL" extension, then run `code .` in the WSL terminal. VS Code then runs *inside* Linux.

> Note: hardware performance counters (e.g. `perf stat -e cache-misses`) are often **not** available in WSL2.
> For [cpp/07](../basics/cpp/07_performance/README.md) and [P09](../projects/P09_low_latency_toolkit/README.md), a native Linux
> (live USB, dual boot) or a small cloud VM helps.

## 6. Jupyter

```powershell
pip install jupyterlab      # already included in requirements.txt
jupyter lab                 # or: open a .ipynb file directly in VS Code and choose the ".venv" kernel
```

Rule: notebooks for **exploring**, Python modules for **code that stays**, see [CONVENTIONS.md](CONVENTIONS.md).

## 7. Additional Packages (later)

See the lower part of [`requirements.txt`](../requirements.txt): `numba`, `polars`, `duckdb`, `hypothesis`, `mypy`, `cvxpy`, `lightgbm`, `pybind11`, `yfinance`.
Install them only when a module or project needs them.

## 8. Troubleshooting

| Problem | Solution |
|---|---|
| `Activate.ps1 cannot be loaded` | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| pytest: `import file mismatch` | Two test files with the same name. File names must be **unique** across the repo (see the conventions) |
| pytest doesn't find `ex_*.py` | Run pytest from the repo root or the module folder, not from a subfolder |
| CMake picks the wrong compiler | Delete the build folder (`basics/cpp/build`) and reconfigure with `cmake --preset debug` |
| `<format>` not found | Your GCC is too old – you need GCC ≥ 13 |
| `.exe` doesn't start (missing DLL) | The tests are linked statically on MinGW. Check that you used the preset |
| A test hangs (C++ concurrency) | A deadlock in your solution: Ctrl+C, then look at the hanging threads with the debugger (`thread apply all bt` in gdb) |
