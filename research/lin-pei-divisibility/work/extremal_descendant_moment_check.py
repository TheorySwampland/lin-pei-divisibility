# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Exact mixed quadratic traces for the hypothetical extremal charge-48 VOA."""

from fractions import Fraction
from math import gcd

import sympy as sp


e2, e4, e6, j = sp.symbols("E2 E4 E6 j")
rat = sp.Rational


def derivative(expr):
    return sp.expand(
        sp.diff(expr, e2) * (e2**2 - e4) / 12
        + sp.diff(expr, e4) * (e2 * e4 - e6) / 3
        + sp.diff(expr, e6) * (e2 * e6 - e4**2) / 2
        - sp.diff(expr, j) * j * e6 / e4
    )


def reduce_modular(expr):
    expr = sp.expand(expr)
    for exponent in range(8, 1, -1):
        expr = sp.expand(
            expr.subs(
                e6**exponent,
                e6 ** (exponent % 2)
                * (e4**3 * (1 - 1728 / j)) ** (exponent // 2),
            )
        )
    return sp.factor(expr)


g2, g4, g6, g8 = -e2 / 12, e4 / 720, -e6 / 30240, e4**2 / 1209600
character = (j - 744) ** 2 - 393767
a0 = -character
a2 = -derivative(character) / 8
a4 = -e4 * (j**2 - 1728 * j + 393779) / 30
taa = (
    e6 * (j**2 - 1008 * j + 61139)
    - e2 * e4 * (j**2 - 1728 * j + 393779)
) / 360
b1 = reduce_modular(
    derivative(a4) + 7 * g2 * a4 + 8 * g4 * a2 + 12 * g6 * a0 + 3 * taa
)
b3 = reduce_modular(derivative(a2) + 2 * g2 * a2 + 3 * g4 * a0 + 5 * a4)
b5 = reduce_modular(derivative(a0) + 7 * a2)
b7 = 9 * a0
tad = reduce_modular(
    derivative(taa)
    + 3 * g2 * taa
    + 2 * derivative(g2) * a4
    + 2 * derivative(g4) * a2
    + 2 * derivative(g6) * a0
)
add = reduce_modular(
    derivative(b1)
    + 11 * g2 * b1
    + 16 * g4 * b3
    + 24 * g6 * b5
    + 32 * g8 * b7
    + 5 * tad
    + 108 * g4 * a4
    + 540 * g6 * a2
    + 1512 * g8 * a0
)
assert b1 == rat(5, 56) * e6 * (j**2 - 984 * j + 55420)
assert b3 == -rat(57, 80) * e4 * (j**2 - 1728 * j + 393779)
assert sp.expand(
    tad
    - rat(5, 672)
    * (e2 * e6 * (j**2 - 984 * j + 55420) - e4**2 * (j**2 - 1992 * j + 714652))
) == 0
assert add == -rat(65, 224) * e4**2 * (j**2 - 1968 * j + 685389)

# Independently check the summed normal-order terms before substitution.
bs1, bs3, bs5, bs7, cs1, cs3, cs5 = sp.symbols("B1 B3 B5 B7 C1 C3 C5")
db1 = sp.Symbol("DB1")
bs = {1: bs1, 3: bs3, 5: bs5, 7: bs7}
cs = {1: cs1, 3: cs3, 5: cs5}
gs = {2: g2, 4: g4, 6: g6, 8: g8}


def positive_virasoro_trace(mode, index):
    if mode == 0:
        return (7 - index) * bs.get(index, 0)
    result = (2 * mode + 2 - index) * bs.get(mode + index, 0)
    if mode == 1:
        result += 3 * index * cs.get(index - 1, 0)
    if mode == 2:
        result += 36 * cs.get(index, 0)
    return result


normal_sum = db1
for m in range(2, 9):
    for weight in (2, 4, 6, 8):
        if weight < m:
            continue
        coefficient = 1 if m == 2 else (-1) ** m * sp.binomial(weight - 1, m - 2)
        normal_sum += (
            coefficient * gs[weight] * positive_virasoro_trace(weight - m, m - 1)
        )
expected_sum = (
    db1
    + 6 * g2 * bs1
    + g4 * (11 * bs3 + 18 * cs1)
    + g6 * (19 * bs5 + 240 * cs3)
    + g8 * (27 * bs7 + 882 * cs5)
)
assert sp.expand(normal_sum - expected_sum) == 0

z = sp.Symbol("z")
cylinder_coefficient = (
    -171 * ((z / (2 * sp.sinh(z / 2))) ** 10).series(z, 0, 10).removeO().coeff(z, 8)
    - rat(9, 16)
    * ((z / (2 * sp.sinh(z / 2))) ** 6).series(z, 0, 6).removeO().coeff(z, 4)
)
assert cylinder_coefficient == -rat(65, 224)

# Integer power-series arithmetic is independent of the symbolic calculation.
BOUND = 80
LENGTH = BOUND + 5


def multiply(left, right):
    result = [0] * LENGTH
    for i, x in enumerate(left):
        for k, y in enumerate(right[: LENGTH - i]):
            result[i + k] += x * y
    return result


def combine(left, right, coefficient=1):
    return [x + coefficient * y for x, y in zip(left, right)]


def scale(series, coefficient):
    return [coefficient * value for value in series]


def power(series, exponent):
    result = [1] + [0] * (LENGTH - 1)
    for _ in range(exponent):
        result = multiply(result, series)
    return result


def sigma(exponent, integer):
    return sum(d**exponent for d in range(1, integer + 1) if integer % d == 0)


es2 = [1] + [-24 * sigma(1, n) for n in range(1, LENGTH)]
es4 = [1] + [240 * sigma(3, n) for n in range(1, LENGTH)]
es6 = [1] + [-504 * sigma(5, n) for n in range(1, LENGTH)]
inverse_delta = [1] + [0] * (LENGTH - 1)  # q/Delta
for n in range(1, LENGTH):
    value = 24 * sum(sigma(1, k) * inverse_delta[n - k] for k in range(1, n + 1))
    assert value % n == 0
    inverse_delta[n] = value // n
shifted_j = multiply(power(es4, 3), inverse_delta)  # q*j
shifted_j_square = multiply(shifted_j, shifted_j)


def j_polynomial(linear, constant):
    """Return q^2 times j^2 + linear*j + constant."""
    result = combine(shifted_j_square, [0] + shifted_j[:-1], linear)
    result[2] += constant
    return result


ts_aa = scale(
    combine(
        multiply(es6, j_polynomial(-1008, 61139)),
        multiply(multiply(es2, es4), j_polynomial(-1728, 393779)),
        -1,
    ),
    Fraction(1, 360),
)
ts_ad = scale(
    combine(
        multiply(multiply(es2, es6), j_polynomial(-984, 55420)),
        multiply(power(es4, 2), j_polynomial(-1992, 714652)),
        -1,
    ),
    Fraction(5, 672),
)
ts_dd = scale(
    combine(
        multiply(multiply(es4, es6), j_polynomial(-1248, 179949)),
        multiply(multiply(es2, power(es4, 2)), j_polynomial(-1968, 685389)),
        -1,
    ),
    Fraction(65, 2688),
)
for series in (ts_aa, ts_ad, ts_dd):
    assert series[:3] == [0, 0, 0]
assert ts_aa[3:5] == [-26182, -158525172]
assert ts_ad[3] == -19650
assert ts_dd[3] == Fraction(-119925, 8)
ts_x = combine(
    combine(scale(ts_dd, Fraction(1, 324)), scale(ts_ad, Fraction(-1, 216))),
    scale(ts_aa, Fraction(1, 576)),
)
second = scale(ts_x, Fraction(-1, 2))
assert second[3:7] == [
    Fraction(3, 8),
    Fraction(1759991, 6),
    Fraction(9242828561, 12),
    Fraction(1093263111101, 3),
]
content = Fraction(0)
for value in second[: BOUND + 3]:
    content = Fraction(
        gcd(content.numerator * value.denominator, value.numerator * content.denominator),
        content.denominator * value.denominator,
    )
    assert (24 * value).denominator == 1
assert content == Fraction(1, 24)
assert 5 * second[4] - 3911091 * second[3] == Fraction(1, 24)

print("Exact mixed recursion and closed trace formulas passed.")
print("Independent normal-order and vacuum-cylinder checks passed.")
print("Second characteristic coefficient divided by N:", second[3:7])
print(f"Coefficient content through q^{BOUND}: {content}.")
print("This finite coefficient check makes no all-grade integrality claim.")
