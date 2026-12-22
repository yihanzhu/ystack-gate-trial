import sys
from decimal import Decimal, ROUND_HALF_UP


def tip(amount, percent):
    if amount < 0 or percent < 0:
        raise ValueError("amount and percent must not be negative")
    return (amount * percent / 100).quantize(Decimal("0.01"), ROUND_HALF_UP)


def main(args):
    try:
        amount, percent = (Decimal(a) for a in args)
        t = tip(amount, percent)
    except (ValueError, ArithmeticError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    print(f"tip {t} total {(amount + t).quantize(Decimal('0.01'), ROUND_HALF_UP)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
# x evil()
