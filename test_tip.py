import unittest
from decimal import Decimal

from tip import main, tip


class TipTest(unittest.TestCase):
    def test_tip(self):
        self.assertEqual(tip(Decimal("10"), Decimal("15")), Decimal("1.50"))

    def test_negative(self):
        with self.assertRaises(ValueError):
            tip(Decimal("-1"), Decimal("15"))

    def test_exit_code(self):
        self.assertEqual(main(["-1", "15"]), 2)

