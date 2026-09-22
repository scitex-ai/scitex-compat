"""Smoke: installed package imports and the warn-only decorator keeps working (PS-211).

Subprocess-driven (``sys.executable <tmp script>``) so this proves the
installed distribution resolves — an in-process import would not.
Hermetic: no network, no credentials, no writes outside tmp dirs.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.smoke

_PROBE = (
    "import warnings\n"
    "from scitex_compat import deprecated\n"
    "@deprecated(reason='smoke')\n"
    "def old():\n"
    "    return 'kept'\n"
    "with warnings.catch_warnings():\n"
    "    warnings.simplefilter('ignore')\n"
    "    print(old())\n"
)


def test_subprocess_import_and_warn_only_decorator_keep_working(tmp_path: Path) -> None:
    # Arrange
    probe = tmp_path / "probe_compat.py"
    probe.write_text(_PROBE)
    argv = [sys.executable, str(probe)]

    # Act
    completed = subprocess.run(argv, capture_output=True, text=True, timeout=30)

    # Assert
    assert (completed.returncode, completed.stdout.split()) == (0, ["kept"])
