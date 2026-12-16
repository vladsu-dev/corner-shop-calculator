import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FINAL_SCRIPT = ROOT / "corner_shop_calculator.py"
STAGE_1_SCRIPT = ROOT / "stages" / "stage_1_prices.py"
STAGE_2_SCRIPT = ROOT / "stages" / "stage_2_earned_amount.py"

PRICES_OUTPUT = """Prices:
Bubblegum: $2
Toffee: $0.2
Ice cream: $5
Milk chocolate: $4
Doughnut: $2.5
Pancake: $3.2"""

EARNINGS_OUTPUT = """Earned amount:
Bubblegum: $202
Toffee: $118
Ice cream: $2250
Milk chocolate: $1680
Doughnut: $1075
Pancake: $80

Income: $5405.0"""


def run(script, stdin=None):
    result = subprocess.run(
        [sys.executable, str(script)],
        input=stdin,
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout.strip()


class Stage1PricesTests(unittest.TestCase):
    def test_price_list(self):
        self.assertEqual(run(STAGE_1_SCRIPT), PRICES_OUTPUT)


class Stage2EarningsTests(unittest.TestCase):
    def test_earned_amount_and_income(self):
        self.assertEqual(run(STAGE_2_SCRIPT), EARNINGS_OUTPUT)


class FinalCalculatorTests(unittest.TestCase):
    def test_positive_net_income(self):
        expected = EARNINGS_OUTPUT + """
Staff expenses:
Other expenses:
Net income: $3200"""
        self.assertEqual(run(FINAL_SCRIPT, "2000\n205\n"), expected)

    def test_negative_net_income(self):
        expected = EARNINGS_OUTPUT + """
Staff expenses:
Other expenses:
Net income: $-198"""
        self.assertEqual(run(FINAL_SCRIPT, "5203\n400\n"), expected)

    def test_zero_expenses(self):
        expected = EARNINGS_OUTPUT + """
Staff expenses:
Other expenses:
Net income: $5405"""
        self.assertEqual(run(FINAL_SCRIPT, "0\n0\n"), expected)


if __name__ == "__main__":
    unittest.main()
