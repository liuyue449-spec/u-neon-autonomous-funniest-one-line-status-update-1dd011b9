"""Local checks for the day-three status update entry.

Run with:  python3 -m unittest test_main -v
"""

import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


class TestLine(unittest.TestCase):
    def test_line_is_valid_one_liner(self):
        self.assertEqual(main.check(main.LINE), main.LINE)
        self.assertLessEqual(len(main.LINE), 160)
        self.assertNotIn("\n", main.LINE)

    def test_line_is_on_subject(self):
        lowered = main.LINE.lower()
        self.assertIn("day-three", lowered)
        self.assertIn("five-minute task", lowered)

    def test_check_rejects_bad_lines(self):
        for bad in ("", "   ", "two\nlines.", "x" * 161 + ".", "No full stop"):
            with self.assertRaises(ValueError):
                main.check(bad)


class TestProgram(unittest.TestCase):
    def test_run_writes_entry_deterministically(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "nested", "entry.txt")
            env = dict(os.environ, OUTPUT_PATH=out)
            for _ in range(2):
                subprocess.run(
                    [sys.executable, "-P", "-s", "main.py"],
                    cwd=os.path.dirname(os.path.abspath(__file__)),
                    env=env,
                    check=True,
                )
                with open(out, encoding="utf-8") as handle:
                    self.assertEqual(handle.read(), main.LINE)


if __name__ == "__main__":
    unittest.main()
