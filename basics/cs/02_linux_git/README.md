# 🐧 CS 02 – Linux, Shell & Git

> **Goal:** Become so fluent on the command line that it is faster than any GUI. At practically every quant firm,
> research clusters, backtests and production systems run on Linux. If you are clumsy there, you look inexperienced
> on day one of your internship. **No job posting mentions this, but it is silently expected.**
> **Duration:** ~2 weeks (basics), then use it every day · **Prerequisites:** none · **Phase:** 0–1
> **Setup:** WSL2 with Ubuntu (or native Linux/macOS), see [docs/SETUP.md](../../../docs/SETUP.md)

---

## 🎯 Learning Objectives

- [ ] File system, paths, permissions (`chmod`, `chown`), processes (`ps`, `top`/`htop`, `kill`, `jobs`, `nohup`)
- [ ] Text processing: `grep`, `sed`, `awk`, `cut`, `sort`, `uniq`, `wc`, `head`/`tail`, `xargs`, pipes and redirections
- [ ] Shell scripts (bash): variables, loops, conditionals, exit codes, `set -euo pipefail`
- [ ] Remote work: `ssh` (keys!), `scp`/`rsync`, `tmux` (sessions that keep running)
- [ ] A terminal editor is enough for emergencies: `vim` basics (open, edit, save, quit!)
- [ ] **Git** beyond add/commit: branches, rebase, merge conflicts, `bisect`, `reflog`, good commit messages, pull requests
- [ ] Environment variables, `PATH`, package managers (`apt`), cron jobs

## 🧪 Exercises

Put your scripts under `basics/cs/02_linux_git/scripts/`.

| # | Exercise | ⭐ |
|---|---|---|
| 1 | **Set up WSL2:** install Ubuntu, clone this repo under `~/`, install a Python venv and g++/CMake in WSL, run `ctest` in `basics/cpp` | ⭐ |
| 2 | **Log analysis without Python:** use Python to generate a CSV with 10⁶ trades (`ts,symbol,side,qty,price`). Answer using shell tools only: trades per symbol, largest trade, volume per hour, top 5 symbols by notional (`awk`!) | ⭐⭐ |
| 3 | **A robust bash script** `run_backtest.sh`: check arguments, activate the venv, start a Python script, write a log with timestamps, exit code ≠ 0 and a message on failure. With `set -euo pipefail` | ⭐⭐ |
| 4 | **Processes:** start a long job in the background, watch it with `htop`, change its priority (`nice`/`renice`), end it with `kill -TERM`. What is `kill -9` reserved for? | ⭐ |
| 5 | **tmux workflow:** a session with 3 windows (editor, build, logs). Detach, reattach, split panes. Write down 10 shortcuts | ⭐ |
| 6 | **Surviving vim:** work through `vimtutor` completely (30 min) | ⭐ |
| 7 | **SSH:** generate a key pair, add it to GitHub, push a repo via SSH. Create a `~/.ssh/config` with an alias | ⭐ |
| 8 | **Git freestyle** (in a test repo): (a) feature branch + resolve a merge conflict, (b) `git rebase -i` to clean up 5 commits (locally, in your own terminal), (c) use `git bisect` to find a deliberately planted bug among 20 commits, (d) rescue a "lost" commit via `git reflog`, (e) `git stash` and `git cherry-pick` | ⭐⭐ |
| 9 | **Good commits:** read [How to Write a Git Commit Message](https://cbea.ms/git-commit/) and apply the rules in this repo from now on | ⭐ |
| 10 | **Cron:** a script that downloads price data every day at 22:00 (see [python/09_data](../../python/09_data/README.md) exercise 7) and writes to a log | ⭐⭐ |

## ✍️ Comprehension Questions

1. What is the difference between `>` and `>>`, between `|` and `&&`, between `2>&1` and `&>`?
2. What do the permissions `-rwxr-x---` mean?
3. What happens technically with `kill -TERM` vs. `kill -KILL`? Why can a process not catch SIGKILL?
4. What is the difference between `git merge` and `git rebase`? When is rebasing dangerous?
5. What is a "detached HEAD"?
6. What is an exit code, and why is `set -e` important in scripts?

## 📚 Resources

- [The Missing Semester of Your CS Education](https://missing.csail.mit.edu/) (MIT), **exactly this module, as a course**. A must!
- *The Linux Command Line* (William Shotts, [free](https://linuxcommand.org/tlcl.php))
- [Pro Git](https://git-scm.com/book/en/v2) (free, available in many languages)
- [Learn Git Branching](https://learngitbranching.js.org/), interactive
- [explainshell.com](https://explainshell.com/) breaks shell commands down

## ✅ Completion Checklist

- [ ] WSL2 runs, and the repo builds and tests there
- [ ] Exercise 2 solved entirely in the shell
- [ ] Git freestyle (exercise 8) played through
- [ ] From now on you work in the terminal every day
