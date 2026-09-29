# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Exact Fourier check for the Moonshine mixed matrix realization."""

from fractions import Fraction
from math import comb


ORDER = 14


def multiply(a: list[int], b: list[int]) -> list[int]:
    return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(ORDER + 1)]


def inverse(a: list[int]) -> list[int]:
    assert a[0] == 1
    result = [1] + [0] * ORDER
    for k in range(1, ORDER + 1):
        result[k] = -sum(a[i] * result[k - i] for i in range(1, k + 1))
    return result


def sigma(k: int, power: int) -> int:
    return sum(d**power for d in range(1, k + 1) if k % d == 0)


delta_unit = [1] + [0] * ORDER
for m in range(1, ORDER + 1):
    factor = [0] * (ORDER + 1)
    for k in range(min(24, ORDER // m) + 1):
        factor[m * k] = (-1) ** k * comb(24, k)
    delta_unit = multiply(delta_unit, factor)

e2 = [1] + [-24 * sigma(k, 1) for k in range(1, ORDER + 1)]
e4 = [1] + [240 * sigma(k, 3) for k in range(1, ORDER + 1)]
delta_inverse_unit = inverse(delta_unit)
j_unit = multiply(multiply(multiply(e4, e4), e4), delta_inverse_unit)
J = {k - 1: value for k, value in enumerate(j_unit)}
J[0] -= 744

J_over_delta = {
    power: sum(J.get(i, 0) * delta_inverse_unit[power - i + 1]
               for i in range(-1, power + 2)
               if 0 <= power - i + 1 <= ORDER)
    for power in range(-2, ORDER - 1)
}
normalized_U = {k + 1: value for k, value in enumerate(multiply(e2, delta_unit))}

assert [J[k] for k in [-1, 0, 1, 2]] == [1, 0, 196884, 21493760]
assert [J_over_delta[k] for k in [-2, -1, 0]] == [1, 24, 197208]
assert [normalized_U[k] for k in [1, 2]] == [1, -48]

beta = [
    Fraction(J_over_delta.get(1 - s, 0) * normalized_U.get(s - 1, 0), 6)
    for s in range(4)
]
assert beta == [0, 0, 4, -8]
constant = Fraction(sum(e2[k] * J.get(-k, 0) for k in range(ORDER + 1)), 6)
assert constant == sum(beta) == -4
assert all(value.denominator == 1 and value.numerator % 2 == 0 for value in beta)

p = [J[k - 1] for k in range(ORDER + 1)]
c = multiply(p, delta_inverse_unit)
w = multiply(e2, delta_unit)
p_power = [1] + [0] * ORDER
for n in range(1, 13):
    p_power = multiply(p_power, p)
    tensor_beta = [Fraction(0), Fraction(0)] + [
        Fraction(n * c[n - s + 2] * w[s - 2], 6)
        for s in range(2, n + 3)
    ]
    assert all(value.denominator == 1 and value.numerator % 2 == 0
               for value in tensor_beta)
    assert sum(tensor_beta) == Fraction(n * multiply(e2, p_power)[n], 6)
    assert all(c[k] % 3 == 0 and w[k] % 3 == 0
               for k in range(ORDER + 1) if k % 3 != 0)
    assert all(c[k] % 4 == 0 and w[k] % 4 == 0
               for k in range(ORDER + 1) if k % 4 != 0)
    if n == 2:
        assert p_power[2] == 393768
        assert tensor_beta == [0, 0, 65736, -384, 65880]
        assert sum(tensor_beta) == 131232
    w = multiply(w, p)

print("J/Delta leading coefficients: 1, 24, 197208")
print("E2 Delta leading coefficients: 1, -48")
print("Grade contributions: 0, 0, 4, -8")
print("Constant coefficient: -4")
print("Tensor-square contributions: 0, 0, 65736, -384, 65880")
print("All separate grade contributions are even for tensor powers 1 through 12.")
print("All exact Moonshine matrix checks passed.")
