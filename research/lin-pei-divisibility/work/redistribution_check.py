# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Exact finite correction map for Moonshine bracket weight seven."""

from fractions import Fraction
from math import comb

from sympy import Matrix


MAX_POLE = 12
ORDER = 2 * MAX_POLE + 8


def multiply_series(a, b):
    return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(ORDER + 1)]


def multiply(a, b):
    result = {}
    for i, ai in a.items():
        for j, bj in b.items():
            if -ORDER <= i + j <= ORDER:
                result[i + j] = result.get(i + j, 0) + ai * bj
    return {k: v for k, v in result.items() if v}


def add(a, b):
    result = dict(a)
    for k, value in b.items():
        result[k] = result.get(k, 0) + value
    return {k: v for k, v in result.items() if v}


def scale(a, scalar):
    return {k: value * scalar for k, value in a.items() if value * scalar}


def sigma(k, power):
    return sum(d**power for d in range(1, k + 1) if k % d == 0)


delta_unit = [1] + [0] * ORDER
for m in range(1, ORDER + 1):
    factor = [0] * (ORDER + 1)
    for k in range(min(24, ORDER // m) + 1):
        factor[m * k] = (-1) ** k * comb(24, k)
    delta_unit = multiply_series(delta_unit, factor)

inverse_unit = [1] + [0] * ORDER
for k in range(1, ORDER + 1):
    inverse_unit[k] = -sum(delta_unit[i] * inverse_unit[k - i] for i in range(1, k + 1))

e2 = {0: 1, **{k: -24 * sigma(k, 1) for k in range(1, ORDER + 1)}}
e4 = [1] + [240 * sigma(k, 3) for k in range(1, ORDER + 1)]
j_unit = multiply_series(multiply_series(multiply_series(e4, e4), e4), inverse_unit)
j = {k - 1: value for k, value in enumerate(j_unit)}
J = add(j, {0: -744})
delta = {k + 1: value for k, value in enumerate(delta_unit)}
delta_inverse = {k - 1: value for k, value in enumerate(inverse_unit)}
H = add(add(multiply(j, j), scale(j, -1464)), {0: 142560})
Dj = {k: k * value for k, value in j.items() if k}
W = multiply(e2, delta)
S = scale(multiply(delta, add(multiply(e2, H), multiply(J, Dj))), Fraction(1, 12))

assert all(S.get(k, 0) == 0 for k in range(-1, 2))
assert W[1] == 1 and W[2] == -48 and W[3] == 756
assert all(W.get(k, 0) == k * delta.get(k, 0) for k in range(1, MAX_POLE + 1))


def profile(Q, pole):
    first_multiplier = multiply(Q, delta_inverse)
    second_multiplier = multiply(multiply(Q, H), delta_inverse)
    result = [
        S.get(s - 1, 0) * first_multiplier.get(1 - s, 0)
        - Fraction(W.get(s - 1, 0) * second_multiplier.get(1 - s, 0), 12)
        for s in range(2, pole + 2)
    ]
    assert sum(result) == 0
    return result


assert profile({0: 1}, 3) == [-129, 192, -63]
assert 64 * (-129) + 43 * 192 == 0
assert 64 * 4 + 43 * (-8) == -88

for pole in range(3, MAX_POLE + 1):
    columns = []
    Q = {0: 1}
    for degree in range(pole - 2):
        columns.append(profile(Q, pole))
        if degree == pole - 3:
            assert columns[-1][-1] == -Fraction(pole * delta[pole], 12)
        Q = multiply(Q, j)
    matrix = Matrix.hstack(*(Matrix(column) for column in columns))
    assert matrix.rank() == pole - 2
    assert len(matrix.T.nullspace()) == 2

print("Pole-three correction profile: (-129, 192, -63)")
print("Pole-three invariants: total trace and 64 beta_2 + 43 beta_3")
print("Correction ranks are R-2 for poles R=3 through 12.")
print("Each checked cokernel has dimension one inside the zero-sum hyperplane.")
print("All exact redistribution checks passed.")
