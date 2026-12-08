# mypy: ignore-errors


import subprocess
import sys

from pexpect import EOF

import conftest

def test_mypy_1_pt() -> None:
    cmd = conftest.Console(
        f"{sys.executable} -m mypy --exclude 'test' --strict . ",
        timeout=30,
    )
    assert "Success: no issues found" in cmd, "mypy validation failed"

