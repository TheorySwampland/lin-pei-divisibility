# /// script
# dependencies = ["sympy"]
# ///
"""Exact source of the actual divided-string secondary-kernel witness.

Run with: uv run research/lin-pei-divisibility-2/work/actual-divided-kernel-witness.py

This calculates the new source polynomial, with n indeterminate.
The companion final-filler certificate handles the new level-two Verma trace.
"""

import sympy as sp


kappa, n, x = sp.symbols("kappa n x")
polynomial_r = 4200 * kappa**2 + 6610 * kappa - 251
polynomial_z = x * (
    polynomial_r * x**3
    + (5040 * kappa**2 - 996 * kappa + 918) * x**2
    + (2424 * kappa**2 - 1402 * kappa - 829) * x
    + 432 * kappa**2 + 156 * kappa - 6
) / (24 * polynomial_r)


def multiplier(index):
    return sp.prod(x + 8 + 2 * step for step in range(index)) / sp.factorial(index)


polynomial_u = sp.factor((multiplier(6) + multiplier(3)) * polynomial_z)
values = {point: sp.factor(polynomial_u.subs(x, point)) for point in (-2, 0, 2, 4)}
assert values[0] == 0
assert sp.factor(
    values[2] - 1125040 * kappa * (60 * kappa + 47) / polynomial_r
) == 0
assert sp.factor(
    values[4] - 90048 * (19976 * kappa**2 + 22314 * kappa - 261) / polynomial_r
) == 0
assert sp.factor(
    values[-2] - 1872 * (1488 * kappa**2 + 4492 * kappa - 611) / polynomial_r
) == 0

section_source = sp.factor(
    values[2] + kappa * (values[4] - values[2] + values[-2] - values[0]) / 8
)
unit_polynomial = 108380124 * kappa**2 + 156555151 * kappa + 24898045
assert sp.factor(section_source - 2 * kappa * unit_polynomial / polynomial_r) == 0

assert sp.Poly(polynomial_r.subs(kappa, 12 * n), n, modulus=3).as_expr() == 1
assert sp.Poly(unit_polynomial.subs(kappa, 12 * n), n, modulus=3).as_expr() == 1

# The exact and simpler source numerators differ by a multiple of 3.
# Since s <= v_varpi(3), this difference is integral after division by varpi^s.
difference = sp.expand(
    2 * n**2 * unit_polynomial.subs(kappa, 12 * n)
    - 1125040 * n**2 * (720 * n + 47)
)
assert sp.Poly(difference, n, modulus=3).as_expr() == 0

print("The exact section-source polynomial and its three evaluations passed.")
print("Both R and the remaining source polynomial are 3-adic units.")
print("For 0 < s <= min(r,e), the witness source has annihilator varpi^s S.")
