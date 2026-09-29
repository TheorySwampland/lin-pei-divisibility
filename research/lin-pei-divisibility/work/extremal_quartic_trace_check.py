# /// script
# dependencies = ["sympy"]
# ///
"""Exact checks for the finite quartic collision reduction, not VOA existence."""

from functools import cache
from math import comb, factorial

import sympy as sp


def divisor_sum(power, exponent):
    return sum(d**power for d in sp.divisors(exponent))


def h_series(m, s, bound):
    """Positive-q coefficients from the rescaled source kernel."""
    if (m - s) % 2 == 0:
        return [sp.S.Zero] * bound
    return [
        sp.Rational(2, factorial(m))
        * sum(d**m * (exponent // d) ** s for d in sp.divisors(exponent))
        for exponent in range(1, bound + 1)
    ]


def h_derivative(m, s, bound):
    if (m - s) % 2 == 0:
        return [sp.S.Zero] * bound
    difference, order = abs(m - s), min(m, s)
    return [
        sp.Rational(2, factorial(m))
        * exponent**order
        * divisor_sum(difference, exponent)
        for exponent in range(1, bound + 1)
    ]


for s in range(1, 3):
    for m in range(1, 15):
        assert h_series(m, s, 30) == h_derivative(m, s, 30)

# Independently check the source constant-term normalization for s=0.
z = sp.Symbol("z")
for m in range(1, 10):
    rational_part = (-1) ** m * sp.diff(1 / (sp.exp(z) - 1), z, m)
    constant = sp.expand(sp.series(rational_part, z, 0, 1).removeO()).coeff(z, 0)
    expected = -sp.bernoulli(m + 1) / (m + 1)
    assert sp.simplify(constant - expected) == 0
    # Divide by m! to obtain -B_(m+1)/(m+1)!.


@cache
def paths(power, weight):
    """(terminal weight, total coefficient weight, correction count)."""
    if power == 0:
        return ((weight, 0, 0),)
    result = list(paths(power - 1, weight + 3))
    r = power - 1
    for s in range(r + 1):
        for m in range(1, weight + 2 + 2 * s + 1):
            if (m - s) % 2 == 0:
                continue
            kernel_weight = s + m + 1
            next_weight = weight + 2 + 2 * s - m
            for terminal, coefficient, corrections in paths(r - s, next_weight):
                result.append(
                    (terminal, coefficient + kernel_weight, corrections + 1)
                )
    return tuple(result)


quartic_paths = paths(3, 3)
assert sum(corrections == 0 for _, _, corrections in quartic_paths) == 1
assert (12, 0, 0) in quartic_paths
for terminal, coefficient, corrections in quartic_paths:
    assert terminal + coefficient == 12
    assert terminal % 2 == 0
    if corrections:
        assert coefficient >= 2
        assert terminal <= 10

# Heisenberg model: only a[1]a=N*1 survives, so the recursion must recover Wick.
N, G = sp.symbols("N G")


@cache
def heisenberg(power, particles):
    if power == 0:
        return sp.Symbol(f"Z{particles}")
    result = heisenberg(power - 1, particles + 1)
    if particles:
        result -= particles * N * G * heisenberg(power - 1, particles - 1)
    return sp.expand(result)


Z0, Z2, Z4 = sp.symbols("Z0 Z2 Z4")
assert heisenberg(3, 1) == Z4 - 6 * N * G * Z2 + 3 * N**2 * G**2 * Z0
assert sp.expand(
    heisenberg(3, 1).subs({Z4: 3 * N**2 * G**2 * Z0, Z2: N * G * Z0})
) == 0

forced_block = sp.Matrix([[0, -N / 16], [6, 0]])
assert sp.trace(forced_block**4) == sp.Rational(9, 32) * N**2
assert (-1) ** (12 + 3) == -1

print("PASS: rescaled collision kernels and Eisenstein derivatives")
print(f"PASS: {len(quartic_paths)} formal weight paths; unique weight-12 terminal")
print("PASS: Heisenberg Wick sign, forced fourth-power block, Casimir sign")
