"""Local checks for the entry line: gate limits and one-sentence shape."""

import unittest

from main import LINE


class TestLine(unittest.TestCase):
    def test_gate_limits(self):
        # Gate: UTF-8 text of 1 to 200 characters, not only white space.
        self.assertTrue(1 <= len(LINE) <= 200)
        self.assertTrue(LINE.strip())
        LINE.encode("utf-8")

    def test_one_line(self):
        self.assertNotIn("\n", LINE)

    def test_on_subject(self):
        self.assertIn("2026", LINE)


if __name__ == "__main__":
    unittest.main()
