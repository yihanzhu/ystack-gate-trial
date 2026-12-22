import contextlib
import io
import unittest

from tip import main


class OutputTest(unittest.TestCase):
    def test_tip_and_total(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(["10", "15"]), 0)
        self.assertEqual(out.getvalue(), "tip 1.50 total 11.50\n")

    def test_not_a_number(self):
        for args, name in ((["ten", "15"], "amount"), (["10", "x"], "percent")):
            with self.subTest(args), contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(main(args), 2)
                self.assertIn(f"error: {name} must be a number", err.getvalue())
