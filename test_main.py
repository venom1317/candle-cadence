import unittest
from main import analyze


class Tests(unittest.TestCase):
    def test_gap(self):
        self.assertEqual(analyze("60\n2026-01-01T00:00Z\n2026-01-01T00:02Z")["gaps"][0]["missing"], 1)

    def test_naive(self):
        self.assertRaises(ValueError, analyze, "60\n2026-01-01T00:00")

    def test_dup(self):
        self.assertEqual(analyze("60\n2026-01-01T00:00Z\n2026-01-01T01:00+01:00")["duplicate_lines"], [3])
