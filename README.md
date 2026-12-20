# Bill Splitter (OSSD Assignment 3)

Exact bill splitter built with Python `Decimal`, `ROUND_HALF_UP`, whole-paisa `divmod`, and `Fraction`.

## Memory Explorer Predictions
- Dynamic typing after reassignment: `str`
- `a == b`: `True`, `a is b`: `True`
- `a == c`: `True`, `a is c`: `False`
- `None is None`: `True`
- `0.1 + 0.2 == 0.3`: `False`
- `256 is 256`: `True`

## Exercises E1-E4
- **E1:** `7 / 2 = 3.5`, `7 // 2 = 3`, `-7 // 2 = -4`, `7 % 3 = 1`, `divmod(17, 5) = (3, 2)`, `2 ** 1000` has `302` digits
- **E2:** `round(100 / 3, 2) = 33.33`; `33.33 * 3 = 99.99` (missing `0.01` / 1 paisa)
- **E3:** Rs `1000` + 16% tax = Rs `1160.00`; + 10% tip = Rs `1276.00`
- **E4:** `Decimal(0.1)` wraps the binary float approximation, while `Decimal("0.1")` parses exact base-10 `0.1`
