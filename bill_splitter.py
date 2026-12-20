from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction

PAISA = Decimal("0.01")


def to_money(value) -> Decimal:
    return Decimal(str(value)).quantize(PAISA, rounding=ROUND_HALF_UP)


def add_tax(amount: Decimal, tax_percent="16") -> Decimal:
    tax_rate = Decimal(str(tax_percent)) / Decimal("100")
    return to_money(amount * (Decimal("1") + tax_rate))


def add_tip(bill: Decimal, tip_percent="10") -> Decimal:
    tip_rate = Decimal(str(tip_percent)) / Decimal("100")
    return to_money(bill * (Decimal("1") + tip_rate))


def split_equally(total: Decimal, people: int) -> list[Decimal]:
    if people <= 0:
        raise ValueError("People must be greater than 0")
    total_money = to_money(total)
    paisa = int((total_money * 100).to_integral_value(rounding=ROUND_HALF_UP))
    each, leftover = divmod(paisa, people)
    shares = []
    for i in range(people):
        extra = 1 if i < leftover else 0
        shares.append(Decimal(each + extra) / Decimal("100"))
    return shares


def split_by_fractions(total: Decimal, fractions: list[str]) -> list[Decimal]:
    total_money = to_money(total)
    parts = [Fraction(f) for f in fractions]
    if sum(parts) != Fraction(1, 1):
        raise ValueError("Parts must add up to 1")
    shares = [
        to_money(total_money * Decimal(p.numerator) / Decimal(p.denominator))
        for p in parts
    ]
    shares[-1] = to_money(shares[-1] + (total_money - sum(shares)))
    return shares


def main() -> None:
    print(f"0.1 + 0.2 = {0.1 + 0.2}")
    print(f"0.1 + 0.2 == 0.3 ? {(0.1 + 0.2) == 0.3}")

    bill = Decimal(input("Bill amount (Rs): ").strip())
    tip_percent = input("Tip percent (e.g. 10): ").strip()
    people = int(input("How many friends? ").strip())

    total_with_tip = add_tip(bill, tip_percent)
    print(f"Total with tip: Rs {total_with_tip:.2f}")

    equal_shares = split_equally(total_with_tip, people)
    for idx, share in enumerate(equal_shares, start=1):
        print(f"  Friend {idx} pays Rs {share:.2f}")
    print(f"Check: shares add up to Rs {sum(equal_shares):.2f}")

    fractions = ["1/2", "1/3", "1/6"]
    uneven_shares = split_by_fractions(total_with_tip, fractions)
    print("Uneven split example (1/2, 1/3, 1/6):")
    for frac, share in zip(fractions, uneven_shares):
        print(f"  {frac} -> Rs {share:.2f}")


if __name__ == "__main__":
    main()
