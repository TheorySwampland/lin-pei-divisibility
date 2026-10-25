# /// script
# dependencies = ["sympy"]
# ///
"""A new integral divided-descendant relation for the weight-eight glue state.

Run with: uv run research/lin-pei-divisibility-2/work/divided-descendant-glue.py

The certificate imports only reusable PBW functions from the older module.
It does not run the older certificate or specialize a family of VOAs.
"""

from math import comb, factorial
from pathlib import Path
import runpy

import sympy as sp


pbw = runpy.run_path(
    Path(__file__).with_name("stress-block-norm-obstruction.py")
)
kappa, parameter, x = sp.symbols("kappa n x")
polynomial_r = 4200 * kappa**2 + 6610 * kappa - 251
state = {
    (8,): -(2520 * kappa**2 + 4630 * kappa - 543) / (4 * polynomial_r),
    (6, 2): -(600 * kappa**2 + 1138 * kappa + 67) / polynomial_r,
    (5, 3): -(252 * kappa - 487) / (2 * polynomial_r),
    (4, 4): 9 * (168 * kappa**2 + 530 * kappa - 167) / (8 * polynomial_r),
    (4, 2, 2): -(2520 * kappa**2 + 6942 * kappa - 557)
    / (4 * polynomial_r),
    (3, 3, 2): (930 * kappa - 127) / (2 * polynomial_r),
    (2, 2, 2, 2): sp.Rational(1, 24),
}

descendant = {}
for word, coefficient in state.items():
    for output, value in pbw["negative_word"]((2, 2) + word).items():
        descendant[output] = descendant.get(output, 0) + coefficient * value / 3
descendant = {
    word: sp.factor(value)
    for word, value in descendant.items()
    if sp.factor(value) != 0
}

n = parameter
table = {
    (12,): -8 * (1161216 * n**2 + 148944 * n - 655),
    (10, 2): -32 * (245376 * n**2 + 30852 * n + 187),
    (9, 3): -20 * (3024 * n - 487),
    (8, 4): 48 * (24192 * n**2 + 6360 * n - 167),
    (8, 2, 2): -4 * (2010240 * n**2 + 356568 * n - 613),
    (7, 5): -12 * (3024 * n - 487),
    (7, 3, 2): 576 * (113 * n + 5),
    (6, 6): 24 * (24192 * n**2 + 6360 * n - 167),
    (6, 4, 2): 24 * (24192 * n**2 + 6360 * n - 167),
    (6, 2, 2, 2): -160 * (44928 * n**2 + 9696 * n - 49),
    (5, 5, 2): 192 * (113 * n + 5),
    (5, 3, 2, 2): 8 * (13872 * n - 7),
    (4, 4, 2, 2): 6 * (24192 * n**2 + 6360 * n - 167),
    (4, 2, 2, 2, 2): -16 * (362880 * n**2 + 83304 * n - 557),
    (3, 3, 2, 2, 2): 8 * (11160 * n - 127),
    (2, 2, 2, 2, 2, 2): 80 * (604800 * n**2 + 79320 * n - 251),
}
assert set(descendant) == set(table)
for word, coefficient in descendant.items():
    # b_word divides only the rightmost repeated L_-2 factors by r!.
    coordinate_coefficient = sp.factor(
        8 * polynomial_r * factorial(word.count(2)) * coefficient
    ).subs(kappa, 12 * n)
    assert sp.expand(coordinate_coefficient - table[word]) == 0
    assert sp.Poly(table[word], n).domain == sp.ZZ

assert sp.factor(
    factorial(6) * descendant[(2, 2, 2, 2, 2, 2)]
) == 10
assert sp.Poly(polynomial_r.subs(kappa, 12 * n), n, modulus=3).as_expr() == 1

polynomial_p = sp.factor(sum(
    coefficient * pbw["highest_weight_value"](word, x)
    for word, coefficient in state.items()
))
polynomial_h = sp.factor(sum(
    coefficient * pbw["highest_weight_value"](word, x)
    for word, coefficient in descendant.items()
))
assert sp.factor(polynomial_h - (x + 10) * (x + 8) * polynomial_p / 3) == 0
value1 = 7 * (72 * kappa**2 + 26 * kappa - 1) / polynomial_r
value5 = 20 * (64 * kappa - 1) * (108 * kappa + 131) / polynomial_r
assert sp.factor(polynomial_p.subs(x, 1) - value1) == 0
assert sp.factor(polynomial_p.subs(x, 5) - value5) == 0
evaluation_matrix = sp.Matrix([
    [value1, 9 * value1],
    [value5, 13 * value5],
])
assert sp.factor(evaluation_matrix.det() - 4 * value1 * value5) == 0


def divided_descendant(power):
    output = {}
    for word, coefficient in state.items():
        for target, value in pbw["negative_word"]((2,) * power + word).items():
            output[target] = output.get(target, 0) + coefficient * value / sp.factorial(power)
    return {word: sp.factor(value) for word, value in output.items() if value != 0}


def zhu(vector):
    return sp.factor(sum(
        coefficient * pbw["highest_weight_value"](word, x)
        for word, coefficient in vector.items()
    ))


def first_normalized_trace(vector, weight):
    lowered = {}
    for word, coefficient in vector.items():
        for target, value in pbw["action"](1, word).items():
            lowered[target] = lowered.get(target, 0) + coefficient * value
    raw = sp.cancel(sp.Rational(weight - 1, 2) * (zhu(lowered) + weight * zhu(vector)) / x)
    return sp.cancel(raw - raw.subs(x, 0))


def reduced_newton(polynomial):
    # Multiplication by R clears the only parameter-dependent denominator.
    polynomial = sp.cancel(polynomial_r * polynomial)
    degree = sp.degree(polynomial, x)
    values = [
        sp.cancel(polynomial.subs(x, h).subs(kappa, 12 * n))
        for h in range(degree + 1)
    ]
    residue = {}
    for index in range(degree + 1):
        coefficient = sp.factor(sum(
            (-1) ** (index - h) * comb(index, h) * values[h]
            for h in range(index + 1)
        ))
        numerator, denominator = coefficient.as_numer_denom()
        denominator = int(denominator)
        assert denominator % 3 != 0
        reduced = sp.Poly(numerator * pow(denominator, -1, 3), n, modulus=3).as_expr()
        if reduced:
            residue[index] = reduced
    return residue


string3 = divided_descendant(3)
string4 = divided_descendant(4)
string6 = divided_descendant(6)
assert reduced_newton(zhu(string3)) == {5: 1, 7: -1}
assert reduced_newton(zhu(string4)) == {5: 1, 8: 1}
assert reduced_newton(zhu(string6)) == {5: -1, 7: 1}
assert reduced_newton(
    first_normalized_trace(string3, 14)
    + first_normalized_trace(string6, 20)
) == {5: -1, 8: -1}
assert sp.expand(
    2 * (12 * n + 36) * (12 * n + 32)
    - 3 * 32 * (n + 3) * (3 * n + 8)
) == 0

print("The 16-term integral coordinate expansion of L_-2^2 z / 3 passed.")
print("Its top divided PBW coefficient is 10, proving coordinate primitivity.")
print("The descendant Zhu identity and the unit evaluation determinant passed.")
print("The divided-string P and D congruences and lowering normalization passed.")
