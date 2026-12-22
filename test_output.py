import contextlib
import io
import unittest

from tip import main


class OutputTest(unittest.TestCase):
    def test_tip_and_total(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(["10", "15"]), 0)
        self.assertEqual(out.getvalue(), "tip 1.50 total 11.50\n")

    def test_wrong_number_of_arguments(self):
        for args in ([], ["10"], ["10", "15", "20"], ["10", "--split", "2"]):
            with self.subTest(args), contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(main(args), 2)
                self.assertEqual(
                    err.getvalue(),
                    "error: give one amount and one percent: tip.py AMOUNT PERCENT [--split N]\n",
                )

    def test_not_a_number(self):
        for args, text in ((["ten", "15"], "ten"), (["10", "nan"], "nan"), (["inf", "15"], "inf")):
            with self.subTest(args), contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(main(args), 2)
                self.assertEqual(err.getvalue(), f"error: not a number: {text}\n")

    def test_split_is_not_a_whole_number(self):
        for text in ("two", "2.5"):
            with self.subTest(text), contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(main(["10", "15", "--split", text]), 2)
                self.assertEqual(err.getvalue(), f"error: --split needs a whole number: {text}\n")
