"""Work out which algorithm folders a push or pull request added or modified.

The commit to compare against is read from BASE_SHA. Every algorithm is
selected when it is empty (a manual or local run) or cannot be compared.
"""
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TECHNIQUES = [
    "DivideAndConquer",
    "DynamicProgramming",
    "GreedyAlgorithms",
    "Backtracking",
    "GraphAlgorithms",
    "BranchAndBound",
    "StringMatching",
]


def algorithm_folders():
    return sorted({path.parent for technique in TECHNIQUES
                   for path in (ROOT / technique).rglob("*.py")})


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout


def changed_files(base):
    """Files changed since base, or None if that cannot be worked out."""
    try:
        if set(base) == {"0"}:  # first push of a branch
            default = os.environ.get("DEFAULT_BRANCH", "master")
            base = git("merge-base", f"origin/{default}", "HEAD").strip()
            if base == git("rev-parse", "HEAD").strip():
                return None
        output = git("diff", "--name-only", "--no-renames", "-z", f"{base}...HEAD")
    except subprocess.CalledProcessError:  # for example, after a force push
        return None
    return [ROOT / name for name in output.split("\0") if name]


def selected_folders():
    folders = algorithm_folders()
    base = os.environ.get("BASE_SHA", "")
    files = changed_files(base) if base else None
    if files is None:
        print("Checking all algorithms")
        return folders

    selected = [folder for folder in folders
                if any(folder in path.parents
                       or path == ROOT / "tests" / f"test_{folder.name}.py"
                       for path in files)]
    print(f"Added or modified algorithms: {len(selected)}")
    for folder in selected:
        print(f"  {folder.relative_to(ROOT).as_posix()}")
    return selected
