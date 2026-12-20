from decimal import Decimal, ROUND_HALF_UP

E1_PREDICTIONS = {
    "7 / 2": 3.5,
    "7 // 2": 3,
    "-7 // 2": -4,
    "7 % 3": 1,
    "divmod(17, 5)": (3, 2),
    "2 ** 1000_len": 302,
}

float_share = round(100 / 3, 2)
float_sum = float_share * 3

after_tax = (Decimal("1000") * Decimal("1.16")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
after_tip = (after_tax * Decimal("1.10")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

e4_float_decimal = Decimal(0.1)
e4_str_decimal = Decimal("0.1")

if __name__ == "__main__":
    print("E1:", 7 / 2, 7 // 2, -7 // 2, 7 % 3, divmod(17, 5), len(str(2 ** 1000)))
    print("E2:", float_share, "sum:", float_sum, "missing:", round(100 - float_sum, 2))
    print("E3:", after_tip)
    print("E4:", e4_float_decimal, "!=", e4_str_decimal, "->", e4_float_decimal != e4_str_decimal)
    print("E4 why: Decimal(0.1) wraps the binary float approximation; Decimal('0.1') reads exact '0.1'.")
