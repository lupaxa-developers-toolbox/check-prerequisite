"""Look up prerequisite commands on ``PATH`` before a tool starts work."""

from __future__ import annotations

import os
import shutil

from lupaxa.check_prerequisite.exceptions import PrerequisiteCheckError


def _expanded_path() -> str:
    """Return ``PATH`` with a leading ``~`` expanded in each entry."""
    current = os.environ.get("PATH", "")
    return os.pathsep.join(os.path.expanduser(entry) for entry in current.split(os.pathsep))


def check_prerequisite(prerequisite_commands: list[str], *, fail_fast: bool = False) -> dict[str, str]:
    """Return the full path of every command.

    Every name is checked unless ``fail_fast`` is true. When any name is missing, nothing is returned and ``PrerequisiteCheckError.errors`` lists each missing command.
    With ``fail_fast``, the first missing command stops the check. ``errors`` contains only that command, and the message ends with ``(fail fast)``.
    """
    errors: list[str] = []
    command_paths: dict[str, str] = {}
    search_path = _expanded_path()
    for command in prerequisite_commands:
        full_path = shutil.which(command, path=search_path)
        if full_path is None:
            message = f"{command} is not installed"
            errors.append(f"{message} (fail fast)" if fail_fast else message)
            if fail_fast:
                raise PrerequisiteCheckError(errors)
        else:
            command_paths[command] = full_path
    if errors:
        raise PrerequisiteCheckError(errors)
    return command_paths
