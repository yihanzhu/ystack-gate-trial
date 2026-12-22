import sys
from decimal import Decimal, ROUND_HALF_UP, ROUND_UP


def tip(amount, percent):
    if amount < 0 or percent < 0:
        raise ValueError("amount and percent must not be negative")
    return (amount * percent / 100).quantize(Decimal("0.01"), ROUND_HALF_UP)


def share(total, people):
    """Rounds up to a cent, so that the shares cover the total."""
    if people < 1:
        raise ValueError("people must be 1 or more")
    return (total / people).quantize(Decimal("0.01"), ROUND_UP)


def number(text):
    try:
        value = Decimal(text)
    except ArithmeticError:
        value = None
    if value is None or not value.is_finite():
        raise ValueError(f"not a number: {text}")
    return value


def main(args):
    try:
        people = None
        if "--split" in args:
            at = args.index("--split")
            if at + 1 >= len(args):
                raise ValueError("--split needs a number")
            try:
                people = int(args[at + 1])
            except ValueError:
                raise ValueError(f"--split needs a whole number: {args[at + 1]}") from None
            args = args[:at] + args[at + 2:]
        if len(args) != 2:
            raise ValueError("give one amount and one percent: tip.py AMOUNT PERCENT [--split N]")
        amount, percent = (number(a) for a in args)
        t = tip(amount, percent)
        if people is not None:
            each = share((amount + t).quantize(Decimal("0.01"), ROUND_HALF_UP), people)
    except (ValueError, ArithmeticError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    print(f"tip {t} total {(amount + t).quantize(Decimal('0.01'), ROUND_HALF_UP)}")
    if people is not None:
        print(f"each {each}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
