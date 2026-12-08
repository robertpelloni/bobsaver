import argparse
import os
import subprocess

# Submodules to process
SUBMODULES = [
    "apophysis-j",
    "electricsheep",
    "geiss",
    "MilkDrop3",
    "projectm",
    "JWildfire"
]

DEFAULT_TIMEOUT_SEC = 25

# --- Protocol Sync Guardrail (added 2026-12-08; see workspace AGENTS.md) ---
# Twice an empty-tree / deletion-marker branch was merged over a full project
# (ddc #277, Simply-Love-SM5 #336). Rule 1: never merge a branch whose tree is
# empty or below half of the target's top-level entries. Rule 2: after a merge,
# before pushing, block the push if the result's top-level entries dropped below
# half versus the merge's first parent. Both probes resolve parent SHAs via
# rev-list, never `HEAD^1` (caret is the cmd.exe escape character).
MIN_TREE_RATIO = 0.5

DRY_RUN = False

def run_git(cmd, cwd=None, timeout=DEFAULT_TIMEOUT_SEC):
    """Executes a git command with timeout and returns the output.

    In dry-run mode nothing is executed: the planned command is printed
    and an empty successful result is returned so planning can continue.
    """
    if DRY_RUN:
        print(f"[dry-run] git {' '.join(cmd)}  (cwd={cwd})")
        return subprocess.CompletedProcess(["git"] + cmd, 0, "", "")
    try:
        result = subprocess.run(
            ["git"] + cmd,
            cwd=cwd,
            capture_output=True,
            text=True,
            check=False,
            timeout=timeout
        )
        return result
    except subprocess.TimeoutExpired:
        print(f"Warning: git {' '.join(cmd)} timed out after {timeout}s in {cwd}")
        return None
    except Exception as e:
        print(f"Error running git {' '.join(cmd)} in {cwd}: {e}")
        return None

def get_primary_branch(repo_path):
    """Determines if the primary branch is 'main' or 'master'."""
    res = run_git(["branch", "-a"], cwd=repo_path)
    if not res or res.returncode != 0:
        return "main"
    branches = res.stdout
    if "* main" in branches or "remotes/origin/main" in branches:
        return "main"
    if DRY_RUN:
        # No command was executed, so branch discovery is unavailable;
        # assume the common default for planning purposes.
        return "main"
    return "master"

def count_top_level_entries(path, ref):
    """Counts top-level tree entries of a ref (guardrail tree-health probe).

    Returns None when the ref or tree cannot be read so callers can fail
    closed: an unreadable tree must never pass a health check.
    """
    res = run_git(["ls-tree", "--name-only", ref], cwd=path)
    if res is None or res.returncode != 0:
        return None
    return len([line for line in res.stdout.split('\n') if line.strip()])

def get_parent_shas(path, commit):
    """Returns parent SHAs of a commit via rev-list (no caret notation:
    `HEAD^1` is unsafe in cmd.exe because '^' is its escape character)."""
    res = run_git(["rev-list", "--parents", "-n", "1", commit], cwd=path)
    if res is None or res.returncode != 0:
        return []
    parts = res.stdout.strip().split()
    return parts[1:]  # parts[0] is the commit itself

def check_merge_source(path, branch, primary):
    """Guardrail rule 1: refuse to merge an empty or near-empty branch.

    A deletion-marker branch (backup/*-docs-delete style) has a tree far
    smaller than the target; merging it silently wipes the project. The
    comparison is top-level entries: cheap, stable, and sufficient to catch
    empty-tree and half-tree disasters without reading full file lists.
    """
    src = count_top_level_entries(path, branch)
    dst = count_top_level_entries(path, primary)
    if src is None or dst is None:
        print(f"GUARDRAIL: cannot read trees for {branch} vs {primary}; refusing merge (fail closed).")
        return False
    if src == 0:
        print(f"GUARDRAIL: {branch} has an EMPTY tree; refusing to merge (deletion-marker pattern).")
        return False
    if src < dst * MIN_TREE_RATIO:
        print(f"GUARDRAIL: {branch} has {src} top-level entries vs {dst} on {primary} "
              f"(below {MIN_TREE_RATIO:.0%}); refusing to merge.")
        return False
    return True

def verify_merge_result(path, merge_commit):
    """Guardrail rule 2: tree-check a fresh merge against its first parent.

    Returns True when healthy. On failure the merge is rolled back to its
    first parent with --keep (refuses if the working tree would lose changes)
    and the merge SHA is reported: it stays recoverable via reflog for
    investigation, but never reaches the push.
    """
    parents = get_parent_shas(path, merge_commit)
    if not parents:
        print(f"GUARDRAIL: cannot resolve parents of {merge_commit}; treating as unhealthy.")
        return False
    result_n = count_top_level_entries(path, merge_commit)
    parent_n = count_top_level_entries(path, parents[0])
    if result_n is None or parent_n is None:
        print(f"GUARDRAIL: cannot read trees for merge {merge_commit}; treating as unhealthy.")
        return False
    if result_n >= parent_n * MIN_TREE_RATIO:
        return True
    print(f"GUARDRAIL: merge {merge_commit} shrunk top-level entries {parent_n} -> {result_n} "
          f"(below {MIN_TREE_RATIO:.0%} of first parent {parents[0][:9]}); blocking push.")
    # Roll back so the broken merge cannot be pushed; the SHA survives in
    # reflog and is printed for manual investigation.
    res = run_git(["reset", "--keep", parents[0]], cwd=path)
    if res is not None and res.returncode == 0:
        print(f"GUARDRAIL: rolled back to {parents[0][:9]}; recover {merge_commit[:9]} via reflog if needed.")
    else:
        print(f"GUARDRAIL: rollback failed; DO NOT PUSH {path} until {merge_commit[:9]} is investigated.")
    return False

def verify_push_safety(path, primary):
    """Final gate: tree-check every not-yet-pushed merge commit before push.

    Covers merges made earlier in the run and any pre-existing local merges:
    nothing that shrinks a tree past the threshold reaches origin.
    """
    res = run_git(["rev-list", "--parents", f"origin/{primary}..{primary}"], cwd=path)
    if res is None or res.returncode != 0:
        # No upstream tracking ref yet, or the range is unreadable: nothing
        # merged in this run to check, so don't block unrelated first pushes.
        return True
    ok = True
    for line in res.stdout.split('\n'):
        parts = line.split()
        if len(parts) < 3:
            continue  # plain commit, not a merge — nothing to tree-check
        commit = parts[0]
        result_n = count_top_level_entries(path, commit)
        parent_n = count_top_level_entries(path, parts[1])
        if result_n is None or parent_n is None:
            print(f"GUARDRAIL: cannot read trees for {commit[:9]}; blocking push (fail closed).")
            ok = False
            continue
        if result_n < parent_n * MIN_TREE_RATIO:
            print(f"GUARDRAIL: unpushed merge {commit[:9]} shrunk top-level entries "
                  f"{parent_n} -> {result_n}; blocking push.")
            ok = False
    return ok

def sync_repo(name, path):
    print(f"\n--- Syncing {name} ({path}) ---")
    
    # 1. Fetch all with safety timeout
    print("Fetching all...")
    run_git(["fetch", "--all"], cwd=path, timeout=30)
    
    primary = get_primary_branch(path)
    print(f"Primary branch identified as: {primary}")
    
    # 2. Ensure we are on primary
    run_git(["checkout", primary], cwd=path)
    run_git(["pull", "origin", primary], cwd=path, timeout=30)
    
    # 3. Identify feature branches to merge
    res = run_git(["branch", "-r"], cwd=path)
    if not res:
        return
    
    remote_branches = [line.strip() for line in res.stdout.split('\n') if line.strip()]
    feature_patterns = ["origin/copilot-", "origin/wip-", "origin/jules-", "origin/feat/"]
    
    to_merge = []
    for rb in remote_branches:
        if any(pattern in rb for pattern in feature_patterns):
            if primary in rb:
                continue
            to_merge.append(rb)
            
    for branch in to_merge:
        # Guardrail rule 1: never merge an empty / deletion-marker branch.
        if not check_merge_source(path, branch, primary):
            print(f"Skipping {branch} (guardrail). Investigate before merging.")
            continue
        print(f"Merging {branch} into {primary}...")
        res = run_git(["merge", branch], cwd=path)
        if res is None or res.returncode != 0:
            print(f"CONFLICT or timeout encountered while merging {branch}. Attempting to resolve...")
            run_git(["merge", "--abort"], cwd=path)
            print(f"Retrying merge with '-X theirs' for {branch}...")
            res = run_git(["merge", "-X", "theirs", branch, "-m", f"Merge {branch} into {primary} (favoring feature branch)"], cwd=path)
            if res is None or res.returncode != 0:
                print(f"FAILED to merge {branch} even with '-X theirs'. Skipping for now.")
                run_git(["merge", "--abort"], cwd=path)
                continue
            else:
                print(f"Successfully merged {branch} with '-X theirs'.")
        else:
            print(f"Successfully merged {branch}.")
        # Guardrail rule 2: tree-check the merge result before it can spread.
        if not DRY_RUN:
            head_res = run_git(["rev-parse", "HEAD"], cwd=path)
            if head_res and head_res.returncode == 0:
                verify_merge_result(path, head_res.stdout.strip())
            
    # 4. Pull upstream if it's a fork
    res = run_git(["remote"], cwd=path)
    if res and "upstream" in res.stdout:
        print("Syncing with upstream...")
        upstream_res = run_git(["fetch", "upstream"], cwd=path, timeout=30)
        if upstream_res and upstream_res.returncode == 0:
            run_git(["merge", f"upstream/{primary}"], cwd=path)

    # 5. Push changes — final guardrail gate on every unpushed merge
    if not DRY_RUN and not verify_push_safety(path, primary):
        print(f"GUARDRAIL: push of {name}/{primary} blocked; investigate shrink merges above.")
        return
    print(f"Pushing {primary} to origin...")
    run_git(["push", "origin", primary], cwd=path, timeout=30)

def main():
    global DRY_RUN
    ap = argparse.ArgumentParser(
        description="Fetch, merge feature branches, and push every submodule repo."
    )
    ap.add_argument(
        "--dry-run",
        action="store_true",
        help="print planned git commands without executing them",
    )
    args = ap.parse_args()
    DRY_RUN = args.dry_run
    if DRY_RUN:
        print("[dry-run] Planning only; no git commands will be executed.")
        print("[dry-run] Merge candidates require a real fetch and are not listed.")

    root_path = os.getcwd()
    
    # Sync root repo
    sync_repo("Root", root_path)
    
    # Sync submodules
    for sm in SUBMODULES:
        sm_path = os.path.join(root_path, sm)
        if os.path.exists(sm_path):
            sync_repo(sm, sm_path)
        else:
            print(f"Submodule path not found: {sm_path}")

if __name__ == "__main__":
    main()
