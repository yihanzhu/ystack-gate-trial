import contextlib
import io
import unittest
from decimal import Decimal

from tip import main, share, tip


class TipTest(unittest.TestCase):
    def test_tip(self):
        self.assertEqual(tip(Decimal("10"), Decimal("15")), Decimal("1.50"))

    def test_negative(self):
        with self.assertRaises(ValueError):
            tip(Decimal("-1"), Decimal("15"))

    def test_exit_code(self):
        self.assertEqual(main(["-1", "15"]), 2)

    def test_share_rounds_up(self):
        self.assertEqual(share(Decimal("10.00"), 3), Decimal("3.34"))

    def test_share_needs_a_person(self):
        with self.assertRaises(ValueError):
            share(Decimal("10"), 0)

    def test_split_exit_codes(self):
        self.assertEqual(main(["10", "15", "--split", "2"]), 0)
        self.assertEqual(main(["10", "15", "--split", "0"]), 2)
        self.assertEqual(main(["10", "15", "--split"]), 2)

    def test_split_output(self):
        for args, last in ((["10", "15", "--split", "2"], "each 5.75"), (["10.001", "0", "--split", "1"], "each 10.00")):
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(main(args), 0)
            self.assertEqual(out.getvalue().splitlines()[-1], last)

    def test_negative_percent(self):
        self.assertEqual(main(["10", "-1"]), 2)
