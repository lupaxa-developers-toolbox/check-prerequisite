"""Errors raised when a prerequisite command is missing."""

from __future__ import annotations


class PrerequisiteCheckError(Exception):
    """One or more commands are not on ``PATH``.

    ``errors`` lists one message per missing command, in the order they were checked.
    """

    def __init__(self, errors: list[str]) -> None:
        self.errors = errors
        super().__init__(f"{len(errors)} error(s) found: " + ", ".join(errors))
