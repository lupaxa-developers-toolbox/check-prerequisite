"""Check that required commands are installed and return the path of each one.

The PyPI distribution name is ``lupaxa-check-prerequisite``. Import this package
as ``lupaxa.check_prerequisite``. There are no runtime dependencies.
"""

from __future__ import annotations

from lupaxa.check_prerequisite.checker import check_prerequisite
from lupaxa.check_prerequisite.exceptions import PrerequisiteCheckError
from lupaxa.check_prerequisite.version import __version__, get_version

__all__ = ["PrerequisiteCheckError", "__version__", "check_prerequisite", "get_version"]
