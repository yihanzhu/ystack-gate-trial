import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP, ROUND_UP


def number(text, name):
    try:
        return Decimal(text)
    except InvalidOperation:
        raise ValueError(f"{name} must be a number, not {text!r}") from None


def tip(amount, percent):
    if amount < 0 or percent < 0:
        raise ValueError("amount and percent must not be negative")
    return (amount * percent / 100).quantize(Decimal("0.01"), ROUND_HALF_UP)


def share(total, people):
    """Rounds up to a cent, so that the shares cover the total."""
    if people < 1:
        raise ValueError("people must be 1 or more")
    return (total / people).quantize(Decimal("0.01"), ROUND_UP)


def main(args):
    try:
        people = None
        if "--split" in args:
            at = args.index("--split")
            if at + 1 >= len(args):
                raise ValueError("--split needs a number")
            people = int(args[at + 1])
            args = args[:at] + args[at + 2:]
        amount = number(args[0], "amount")
        percent = number(args[1], "percent")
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
