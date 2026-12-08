"""Tests for sync_all.py dry-run safety.

Run: python -m unittest scripts.test_sync_all  (from repo root)
or:  python scripts/test_sync_all.py
"""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "sync_all.py"


def run_script(*argv):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *argv],
        cwd=ROOT, capture_output=True, text=True, timeout=60,
    )


def head_rev():
    r = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                       capture_output=True, text=True, timeout=30)
    return r.stdout.strip()


class TestSyncAllDryRun(unittest.TestCase):
    def test_help_exits_zero_without_syncing(self):
        r = run_script("--help")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("--dry-run", r.stdout)
        self.assertNotIn("Fetching all", r.stdout)

    def test_dry_run_plans_without_executing(self):
        before = head_rev()
        r = run_script("--dry-run")
        after = head_rev()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("[dry-run] git fetch --all", r.stdout)
        self.assertIn("[dry-run] git push", r.stdout)
        self.assertEqual(before, after, "dry-run must not move HEAD")


if __name__ == "__main__":
    unittest.main()
