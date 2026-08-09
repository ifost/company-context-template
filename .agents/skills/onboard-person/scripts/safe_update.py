#!/usr/bin/env python3
"""Fast-forward a clean Company Context clone without discarding local work."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import subprocess
import sys


def git(repo: Path, *args: str, capture: bool = True) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=repo,
        check=True,
        capture_output=capture,
        text=True,
    )
    return result.stdout.strip() if capture else ""


def remote_default_branch(repo: Path) -> str:
    try:
        symbolic = git(repo, "symbolic-ref", "--quiet", "--short", "refs/remotes/origin/HEAD")
        return symbolic.removeprefix("origin/")
    except subprocess.CalledProcessError:
        advertised = git(repo, "ls-remote", "--symref", "origin", "HEAD")
        match = re.search(r"^ref: refs/heads/([^\t]+)\tHEAD$", advertised, flags=re.MULTILINE)
        if not match:
            raise RuntimeError("could not determine the remote default branch")
        return match.group(1)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("repo", nargs="?", default=".", help="Company Context checkout")
    args = parser.parse_args()
    repo = Path(args.repo).expanduser().resolve()

    try:
        if git(repo, "rev-parse", "--is-inside-work-tree") != "true":
            raise RuntimeError("not a Git working tree")
        if git(repo, "status", "--porcelain"):
            raise RuntimeError("working tree is not clean")
        branch = git(repo, "symbolic-ref", "--quiet", "--short", "HEAD")
        expected = remote_default_branch(repo)
        if branch != expected:
            raise RuntimeError(f"current branch is {branch!r}; expected {expected!r}")

        before = git(repo, "rev-parse", "HEAD")
        git(repo, "fetch", "origin")
        counts = git(repo, "rev-list", "--left-right", "--count", f"HEAD...origin/{branch}").split()
        ahead, behind = map(int, counts)
        if ahead:
            raise RuntimeError(f"local branch is {ahead} commit(s) ahead or diverged")
        if behind:
            git(repo, "merge", "--ff-only", f"origin/{branch}")
        after = git(repo, "rev-parse", "HEAD")
        print(f"before={before}")
        print(f"after={after}")
        print(f"updated_commits={behind}")
        return 0
    except (OSError, RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"STOP: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
