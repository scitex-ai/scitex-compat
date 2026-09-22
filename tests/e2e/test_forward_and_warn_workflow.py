"""E2E: deprecate, forward to the replacement, and count the warning (PS-212).

The full story — a deprecated entry point forwards through ``importlib``
to ``json.dumps``, the caller gets the replacement's return value, and
exactly one ``DeprecationWarning`` is recorded. Real code paths, real
filesystem, no network. Gated on ``RUN_E2E=1`` (skipped by default).
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = [
    pytest.mark.e2e,
    pytest.mark.skipif(
        os.environ.get("RUN_E2E") != "1",
        reason="e2e: set RUN_E2E=1 to run end-to-end workflows",
    ),
]

_PROBE = (
    "import warnings\n"
    "from scitex_compat import deprecated\n"
    "@deprecated(reason='moved', forward_to='json.dumps')\n"
    "def old(obj):\n"
    "    return obj\n"
    "with warnings.catch_warnings(record=True) as caught:\n"
    "    warnings.simplefilter('always')\n"
    "    print(old('hello'))\n"
    "    print(sum(1 for w in caught if issubclass(w.category, DeprecationWarning)))\n"
)


def test_deprecated_entry_point_forwards_and_warns_once(tmp_path: Path) -> None:
    # Arrange
    probe = tmp_path / "probe_e2e.py"
    probe.write_text(_PROBE)
    argv = [sys.executable, str(probe)]

    # Act
    completed = subprocess.run(argv, capture_output=True, text=True, timeout=60)

    # Assert
    assert (completed.returncode, completed.stdout.split()) == (0, ['"hello"', "1"])
