"""Tests for sync_all.py dry-run safety and the tree-health guardrail.

Run: python -m unittest scripts.test_sync_all  (from repo root)
or:  python scripts/test_sync_all.py
"""
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "sync_all.py"

# Load sync_all as a module so the guard functions can be unit-tested
# against throwaway git repos without running a full sync. Wrapped in a
# function so the Optional spec/loader narrows properly for type checkers:
# a None spec must fail loudly, not produce an opaque AttributeError.
def _load_sync_all():
    spec = importlib.util.spec_from_file_location("sync_all", SCRIPT)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sync_all = _load_sync_all()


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


def make_repo_with_files(n_files):
    """Throwaway git repo with n top-level files on branch main."""
    d = Path(tempfile.mkdtemp(prefix="sync_guard_test_"))
    def git(*args):
        return subprocess.run(["git", *args], cwd=d, capture_output=True,
                              text=True, timeout=30)
    git("init", "-q", "-b", "main")
    git("config", "user.email", "test@test")
    git("config", "user.name", "test")
    for i in range(n_files):
        (d / f"file{i}.txt").write_text(f"content {i}")
    git("add", "-A")
    git("commit", "-q", "-m", "init")
    return d, git


class TestTreeHealthGuard(unittest.TestCase):
    """Guardrail rules 1-2 from workspace AGENTS.md (ddc #277, #336)."""

    def test_count_top_level_entries(self):
        d, _ = make_repo_with_files(7)
        self.assertEqual(sync_all.count_top_level_entries(d, "HEAD"), 7)

    def test_count_fails_closed_on_bad_ref(self):
        d, _ = make_repo_with_files(3)
        self.assertIsNone(sync_all.count_top_level_entries(d, "no-such-ref"))

    def test_empty_branch_refused(self):
        # Deletion-marker pattern: an orphan branch with an empty tree.
        d, git = make_repo_with_files(10)
        git("checkout", "-q", "--orphan", "empty-marker")
        # -f is required: on an orphan branch the index still carries the
        # previous branch's files, and plain `git rm -r` refuses to remove
        # staged changes (would silently commit a non-empty tree instead).
        git("rm", "-rfq", ".")
        git("commit", "-q", "--allow-empty", "-m", "wipe")
        git("checkout", "-q", "main")
        self.assertFalse(sync_all.check_merge_source(d, "empty-marker", "main"))

    def test_half_tree_branch_refused(self):
        # A branch that deleted most files must not merge over a full tree.
        d, git = make_repo_with_files(10)
        git("checkout", "-q", "-b", "deleter")
        for i in range(8):
            (d / f"file{i}.txt").unlink()
        git("add", "-A")
        git("commit", "-q", "-m", "delete 8 of 10")
        git("checkout", "-q", "main")
        self.assertFalse(sync_all.check_merge_source(d, "deleter", "main"))

    def test_healthy_branch_accepted(self):
        d, git = make_repo_with_files(10)
        git("checkout", "-q", "-b", "feature")
        (d / "new.txt").write_text("x")
        git("add", "-A")
        git("commit", "-q", "-m", "add")
        git("checkout", "-q", "main")
        self.assertTrue(sync_all.check_merge_source(d, "feature", "main"))

    def test_verify_merge_result_rolls_back_shrink_merges(self):
        # Simulate the disaster: merge a deletion branch with -X theirs-style
        # resolution that wipes files; the guard must roll the merge back.
        d, git = make_repo_with_files(10)
        git("checkout", "-q", "-b", "deleter")
        for i in range(9):
            (d / f"file{i}.txt").unlink()
        git("add", "-A")
        git("commit", "-q", "-m", "delete 9 of 10")
        git("checkout", "-q", "main")
        # Force-merge despite rule 1 to build the bad merge commit.
        git("merge", "-q", "--no-edit", "-X", "theirs", "deleter")
        head = git("rev-parse", "HEAD").stdout.strip()
        self.assertFalse(sync_all.verify_merge_result(d, head))
        # Rolled back: HEAD is the first parent again, tree intact.
        self.assertEqual(sync_all.count_top_level_entries(d, "HEAD"), 10)

    def test_verify_merge_result_passes_healthy_merges(self):
        d, git = make_repo_with_files(10)
        git("checkout", "-q", "-b", "feature")
        (d / "new.txt").write_text("x")
        git("add", "-A")
        git("commit", "-q", "-m", "add")
        git("checkout", "-q", "main")
        git("merge", "-q", "--no-edit", "feature")
        head = git("rev-parse", "HEAD").stdout.strip()
        self.assertTrue(sync_all.verify_merge_result(d, head))
        self.assertEqual(sync_all.count_top_level_entries(d, "HEAD"), 11)

    def test_get_parent_shas_avoids_caret_notation(self):
        # Regression: probes must use rev-list SHAs, never HEAD^1
        # (caret is the cmd.exe escape character).
        d, git = make_repo_with_files(3)
        (d / "f.txt").write_text("x")
        git("add", "-A")
        git("commit", "-q", "-m", "second")
        head = git("rev-parse", "HEAD").stdout.strip()
        parents = sync_all.get_parent_shas(d, head)
        self.assertEqual(len(parents), 1)
        self.assertTrue(all(len(p) == 40 for p in parents))


if __name__ == "__main__":
    unittest.main()
