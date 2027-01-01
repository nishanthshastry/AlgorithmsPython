import os
import subprocess
import sys
import unittest

from helpers import ROOT


class MainProgramTests(unittest.TestCase):
    def test_every_main_starts_and_exits(self):
        programs = sorted(ROOT.rglob("main.py"))
        self.assertTrue(programs)
        for program in programs:
            with self.subTest(program=str(program.relative_to(ROOT))):
                result = subprocess.run(
                    [sys.executable, "main.py"], cwd=program.parent, input="exit\n",
                    capture_output=True, text=True, timeout=60,
                    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
                self.assertEqual(result.returncode, 0, result.stderr)
