"""Prerequisite lookup: found paths, missing commands, and an expanded PATH."""

from __future__ import annotations

import os

import pytest

from lupaxa.check_prerequisite import PrerequisiteCheckError, check_prerequisite
from lupaxa.check_prerequisite.checker import _expanded_path


def test_all_commands_return_their_paths(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_which(command: str, path: str | None = None) -> str:
        del path
        return f"/usr/bin/{command}"

    monkeypatch.setattr("lupaxa.check_prerequisite.checker.shutil.which", fake_which)
    assert check_prerequisite(["python", "git"]) == {"python": "/usr/bin/python", "git": "/usr/bin/git"}


def test_missing_command_is_reported_with_the_ones_that_exist(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_which(command: str, path: str | None = None) -> str | None:
        del path
        if command == "python":
            return "/usr/bin/python"
        return None

    monkeypatch.setattr("lupaxa.check_prerequisite.checker.shutil.which", fake_which)
    with pytest.raises(PrerequisiteCheckError) as raised:
        check_prerequisite(["python", "git"])
    assert raised.value.errors == ["git is not installed"]
    assert str(raised.value) == "1 error(s) found: git is not installed"


def test_every_missing_command_is_listed(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("lupaxa.check_prerequisite.checker.shutil.which", lambda command, path=None: None)
    with pytest.raises(PrerequisiteCheckError) as raised:
        check_prerequisite(["python", "git"])
    assert raised.value.errors == ["python is not installed", "git is not installed"]


def test_fail_fast_stops_at_the_first_missing_command(monkeypatch: pytest.MonkeyPatch) -> None:
    seen: list[str] = []

    def fake_which(command: str, path: str | None = None) -> str | None:
        del path
        seen.append(command)
        if command == "missing":
            return None
        return f"/usr/bin/{command}"

    monkeypatch.setattr("lupaxa.check_prerequisite.checker.shutil.which", fake_which)
    with pytest.raises(PrerequisiteCheckError) as raised:
        check_prerequisite(["python", "missing", "git", "make"], fail_fast=True)
    assert raised.value.errors == ["missing is not installed (fail fast)"]
    assert str(raised.value) == "1 error(s) found: missing is not installed (fail fast)"
    assert seen == ["python", "missing"]


def test_empty_list_returns_an_empty_mapping() -> None:
    assert check_prerequisite([]) == {}


def test_tilde_in_path_is_expanded(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PATH", "~/bin" + os.pathsep + "/usr/bin")
    seen: dict[str, str] = {}

    def fake_which(command: str, path: str | None = None) -> str:
        seen["path"] = path or ""
        return f"/resolved/{command}"

    monkeypatch.setattr("lupaxa.check_prerequisite.checker.shutil.which", fake_which)
    assert check_prerequisite(["git"]) == {"git": "/resolved/git"}
    assert seen["path"] == _expanded_path()
    assert seen["path"].split(os.pathsep)[0] == os.path.expanduser("~/bin")
