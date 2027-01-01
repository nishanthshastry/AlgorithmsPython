"""Run the tests for the added or modified algorithms only."""
import os
import sys
import unittest

from changed import ROOT, selected_folders


def main():
    folders = selected_folders()
    if not folders:
        print("No algorithm changed, so there is nothing to test")
        return 0

    # read by tests/test_main_programs.py
    os.environ["ALGORITHM_FOLDERS"] = os.pathsep.join(str(folder) for folder in folders)
    tests = ROOT / "tests"
    sys.path.insert(0, str(tests))
    # a missing test file is reported by check_structure.py
    names = [f"test_{folder.name}" for folder in folders
             if (tests / f"test_{folder.name}.py").is_file()]
    suite = unittest.defaultTestLoader.loadTestsFromNames(names + ["test_main_programs"])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())
