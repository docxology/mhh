"""Tests for the version metadata consistency checker."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_versioning.py"


class CheckVersioningTests(unittest.TestCase):
    def test_root_option_checks_the_requested_project(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "project"
            root.mkdir()
            (root / "pyproject.toml").write_text(
                '[project]\nname = "root-test"\nversion = "9.9.9"\n',
                encoding="utf-8",
            )
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--root", str(root)],
                cwd=Path(temp_dir),
                capture_output=True,
                text=True,
                check=False,
            )

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS pyproject version: 9.9.9", result.stdout)


if __name__ == "__main__":
    unittest.main()
