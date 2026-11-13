"""Pytest configuration for the whole learning repo.

The exercise files (``ex_*.py``) contain stubs that raise
``NotImplementedError``. So that you can tell "not started yet" apart from
"implemented incorrectly", this plugin reports such tests as **TODO** instead
of FAILED:

    ========== 3 passed, 11 todo in 0.12s ==========

* ``passed`` – exercise solved
* ``failed`` – you implemented something, but it is still wrong
* ``todo``   – stub not replaced yet
"""

from __future__ import annotations

import pytest

_TODO_PREFIX = "TODO"


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    excinfo = call.excinfo
    if (
        report.when in ("setup", "call")
        and excinfo is not None
        and excinfo.errisinstance(NotImplementedError)
    ):
        message = str(excinfo.value) or "not implemented yet"
        if not message.startswith(_TODO_PREFIX):
            message = f"{_TODO_PREFIX}: {message}"
        report.outcome = "skipped"
        report.longrepr = (str(item.path), item.location[1] or 0, message)
    return report


def pytest_report_teststatus(report, config):
    if report.skipped and isinstance(report.longrepr, tuple):
        reason = str(report.longrepr[2])
        if reason.startswith(_TODO_PREFIX):
            return "todo", "T", ("TODO", {"yellow": True})
    return None
