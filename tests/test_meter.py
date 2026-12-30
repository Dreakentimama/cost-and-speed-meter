import unittest
from meter import summarise

class MeterTest(unittest.TestCase):
    def test_cost_and_no_passes(self):
        run = {"model": "m", "input_tokens": 1_000_000, "output_tokens": 0, "seconds": 2, "passed": False}
        row = summarise([run], {"m": {"input": 3, "output": 0}})[0]
        self.assertEqual(row["total_cost"], 3)
        self.assertIsNone(row["cost_per_pass"])
