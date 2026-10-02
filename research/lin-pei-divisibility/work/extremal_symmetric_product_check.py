# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Exact consequences for the symmetric primary-four OPE, not VOA existence."""

from itertools import combinations, permutations, product

import sympy as s


q, z = s.symbols("q z")
t = 2 * s.sinh(z / 2)


def cylinder_coefficient(weight):
    return s.series((z / t) ** (2 * weight), z, 0, 2 * weight).removeO().coeff(
        z, 2 * weight - 2
    )


alpha = cylinder_coefficient(4)
omega = alpha + cylinder_coefficient(3) / 3 + 2 * cylinder_coefficient(2) / 3
assert alpha == -s.Rational(1, 140)
assert omega == -s.Rational(3, 28)


def eisenstein(weight):
    multiplier = {2: -24, 4: 240, 6: -504}[weight]
    return 1 + multiplier * sum(s.divisor_sigma(n, weight - 1) * q**n for n in range(1, 9))


e2, e4, e6 = (eisenstein(weight) for weight in (2, 4, 6))
delta = s.series((e4**3 - e6**2) / 1728, q, 0, 8).removeO()
j = s.series(e4**3 / delta, q, 0, 6).removeO()
A = s.series(-e6 * (j**2 - 984 * j + 55455) / 140, q, 0, 3).removeO().expand()
T = s.series(
    (e4**2 * (j**2 - 1992 * j + 714687) - e2 * e6 * (j**2 - 984 * j + 55455)) / 1680,
    q, 0, 3,
).removeO().expand()
assert [A.coeff(q, n) for n in (-2, -1, 0)] == [alpha, 0, omega]
assert [T.coeff(q, n) for n in (-2, -1, 0, 1, 2)] == [0, 0, 0, 1593, 22699710]

# Ordinary vacuum Gram and primary-line zero modes.
w4 = s.Matrix([-s.Rational(69, 2096), -s.Rational(1, 131)])
vacuum_gram = s.Matrix([[240, 144], [144, 1344]])
vacuum_norm = (w4.T * vacuum_gram * w4)[0]
assert vacuum_norm == s.Rational(861, 2096)
vacuum_zero_mode = 9 * w4[0] + 15 * w4[1]
g = s.Rational(75, 2096)
assert vacuum_zero_mode + s.Rational(3, 8) == -g
assert 6 * s.Rational(8, 75) + 12 * s.Rational(3, 25) - s.Rational(9, 2) + 3 == s.Rational(29, 50)

# Check the crossing signs against the mode-derived intermediate equation.
# The tensors below are arbitrary test tensors, not claimed VOA tensors.
size = 4
basis = [s.eye(size)[:, i] for i in range(size)]
tensor = {}
for triple in combinations(range(size), 3):
    value = sum((position + 2) * (index + 1) for position, index in enumerate(triple))
    for perm in permutations(triple):
        inversions = sum(perm[i] > perm[k] for i in range(3) for k in range(i + 1, 3))
        tensor[perm] = (-1)**inversions * value


def psi(i, k):
    return s.Matrix([tensor.get((i, k, r), 0) for r in range(size)])


def pairing(left, right):
    return (left.T * right)[0]


def delta_index(i, k):
    return int(i == k)


def phi(i, k, r, n):
    return 2 + sum((index + 1)**2 for index in (i, k, r, n))


def gram_s(i, k, r, n):
    return (
        phi(i, k, r, n)
        + (pairing(psi(i, r), psi(k, n)) + pairing(psi(i, n), psi(k, r))) / 2
        - g * delta_index(i, k) * delta_index(r, n)
    )


def gram_f(i, k, r, n):
    return (
        pairing(psi(i, r), psi(k, n)) - pairing(psi(k, r), psi(i, n))
        - s.Rational(2, 25) * pairing(psi(i, k), psi(r, n))
        + s.Rational(3, 8) * (delta_index(i, r) * delta_index(k, n) - delta_index(i, n) * delta_index(k, r))
    )


for i, k, r, n in product(range(size), repeat=4):
    lhs = (
        gram_s(i, k, r, n) + s.Rational(3, 2) * pairing(psi(i, k), psi(r, n))
        + vacuum_norm * delta_index(i, k) * delta_index(r, n)
    )
    rhs = (
        gram_s(i, r, k, n) + gram_f(i, r, k, n)
        + s.Rational(29, 50) * pairing(psi(i, r), psi(k, n))
        + s.Rational(3, 8) * delta_index(i, n) * delta_index(k, r)
        + g * delta_index(i, r) * delta_index(k, n)
    )
    assert lhs == rhs
    tab = (basis[i] * basis[k].T + basis[k] * basis[i].T) / 2
    tcd = (basis[r] * basis[n].T + basis[n] * basis[r].T) / 2
    expected_metric = s.Rational(1, 2) * (
        delta_index(i, r) * delta_index(k, n) + delta_index(i, n) * delta_index(k, r)
    )
    assert s.trace(tab * tcd) == expected_metric

D = 42987519
K = -s.Rational(104725, 4)
trace_h = (s.Rational(3, 2) * K + g * (D - 1)) * D
dim_v4 = 2 * 864299970 + 196884**2
dim_p4 = dim_v4 - D - 2
assert dim_p4 == 40448921875
assert trace_h == 64435132546875 == 1593 * dim_p4

print("PASS: primary-four cylinder and modular trace, t4=1593")
print("PASS: vacuum Gram, commutator constants, and symmetric-square metric")
print("PASS: all 256 crossing-sign tests on independent test tensors")
print("PASS: projection trace equals 1593 times the character's primary-four dimension")
