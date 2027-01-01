"""Check that every algorithm folder is complete and that README links work."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TECHNIQUES = ["DivideAndConquer", "DynamicProgramming"]
SECTIONS = ["## Why it matters", "## Algorithm", "## Walkthrough",
            "## Example Run", "## Example of error handling"]


def algorithm_folders():
    return sorted({path.parent for technique in TECHNIQUES
                   for path in (ROOT / technique).rglob("*.py")})


def main():
    errors = []
    for folder in algorithm_folders():
        name = folder.relative_to(ROOT)
        if not (folder / "main.py").is_file():
            errors.append(f"{name}: missing main.py")
        if not [p for p in folder.glob("*.py") if p.name != "main.py"]:
            errors.append(f"{name}: missing the algorithm file")
        if not (ROOT / "tests" / f"test_{folder.name}.py").is_file():
            errors.append(f"{name}: missing tests/test_{folder.name}.py")

        readme = folder / "README.md"
        if not readme.is_file():
            errors.append(f"{name}: missing README.md")
            continue
        text = readme.read_text(encoding="utf-8")
        lines = text.splitlines()
        for section in SECTIONS:
            if section not in lines:
                errors.append(f"{name}/README.md: missing section '{section}'")
        if "complexity" not in text.lower():
            errors.append(f"{name}/README.md: no time complexity")

        technique_readme = ROOT / name.parts[0] / "README.md"
        link = f"{folder.relative_to(technique_readme.parent).as_posix()}/README.md"
        if link not in technique_readme.read_text(encoding="utf-8"):
            errors.append(f"{name}: not linked from {name.parts[0]}/README.md")

    for readme in ROOT.rglob("README.md"):
        for link in re.findall(r"\]\((?!https?:)([^)#]+)\)", readme.read_text(encoding="utf-8")):
            if not (readme.parent / link).exists():
                errors.append(f"{readme.relative_to(ROOT)}: broken link '{link}'")

    for error in errors:
        print(error)
    print(f"Checked {len(algorithm_folders())} algorithms, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
