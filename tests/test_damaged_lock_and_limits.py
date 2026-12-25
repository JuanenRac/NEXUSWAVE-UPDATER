"""NEXUSWAVE-UPDATER - a lock file that is damaged and step limits that cannot be counted with."""
import json
import math

import pytest

from nexuswave_updater import git_ops, promotion


@pytest.mark.parametrize("text", [
    "", "{", "[]", "null", "7", '{"pid": 1}', '{"pid": "x", "at": 1}', '{"pid": [], "at": 1}', '{"pid": NaN, "at": 1}',
    '{"pid": 1e999, "at": 1}', '{"pid": 1, "at": "never"}', '{"pid": 100000000000000000000000000, "at": 1e30}', '{"pid": -5, "at": 1e30}',
    "[" * 20000, "\udcff",
])
def test_a_damaged_lock_file_is_taken_over(tmp_path, text):
    path = promotion.state_directory(tmp_path) / promotion.LOCK_FILE
    path.parent.mkdir(parents=True)
    path.write_bytes(text.encode("utf-8", "surrogateescape"))
    lock = promotion.WorkspaceLock(tmp_path, now=lambda: 2.0)
    with lock:
        assert json.loads(path.read_text(encoding="utf-8"))["at"] == 2.0
    assert not path.exists()


def test_releasing_a_lock_that_was_never_taken_leaves_the_file(tmp_path):
    path = promotion.state_directory(tmp_path) / promotion.LOCK_FILE
    path.parent.mkdir(parents=True)
    path.write_text("other", encoding="utf-8")
    promotion.WorkspaceLock(tmp_path).release()
    assert path.read_text(encoding="utf-8") == "other"


@pytest.mark.parametrize("value", [math.nan, math.inf, -math.inf, -1, 10**400, 1e300, True, "30", None, [], {}])
def test_a_limit_that_cannot_be_used_leaves_the_default(monkeypatch, value):
    monkeypatch.setattr(git_ops, "load_settings", lambda: {"git_timeout_s": value, "build_timeout_s": value})
    assert git_ops.step_timeout(["git", "fetch"]) == git_ops.DEFAULT_GIT_TIMEOUT_S
    assert git_ops.step_timeout(["cmd"]) == git_ops.DEFAULT_BUILD_TIMEOUT_S
