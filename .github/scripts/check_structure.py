"""Check that added or modified algorithm folders are complete and README links work."""
import re
import sys

from changed import ROOT, TECHNIQUES, selected_folders

# every README of a kind has these sections, in this order
ALGORITHM_SECTIONS = ["Why it matters", "How it works", "Algorithm", "Complexity",
                      "Walkthrough", "Things to know", "Example Run",
                      "Example of error handling"]
TECHNIQUE_SECTIONS = ["How it works", "When to use it", "Algorithms", "Study order"]


def check_sections(readme, required, optional=()):
    headings = re.findall(r"^## (.+)$", readme.read_text(encoding="utf-8"), re.M)
    if [h for h in headings if h not in optional] == required:
        return []
    return [f"{readme.relative_to(ROOT)}: sections must be, in order: {', '.join(required)}"]


def main():
    errors = []
    folders = selected_folders()
    for folder in folders:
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
        errors += check_sections(readme, ALGORITHM_SECTIONS, optional=["References"])

        technique_readme = ROOT / name.parts[0] / "README.md"
        link = f"{folder.relative_to(technique_readme.parent).as_posix()}/README.md"
        if link not in technique_readme.read_text(encoding="utf-8"):
            errors.append(f"{name}: not linked from {name.parts[0]}/README.md")

    for technique in TECHNIQUES:
        errors += check_sections(ROOT / technique / "README.md", TECHNIQUE_SECTIONS)

    for readme in ROOT.rglob("README.md"):
        for link in re.findall(r"\]\((?!https?:)([^)#]+)\)", readme.read_text(encoding="utf-8")):
            if not (readme.parent / link).exists():
                errors.append(f"{readme.relative_to(ROOT)}: broken link '{link}'")

    for error in errors:
        print(error)
    print(f"Checked {len(folders)} algorithms, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
