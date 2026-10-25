# /// script
# dependencies = ["sympy"]
# ///
"""Universal Gram certificate for the actual vacuum projection through weight 8.

Run with: uv run research/lin-pei-divisibility-2/work/low-grade-vacuum-lattice.py

The reused Virasoro commutator routine is independent of this note's lattice
argument. No VOA family or parameter sample is used.
"""

from pathlib import Path
import runpy

import sympy as sp


base = runpy.run_path(
    Path(__file__).with_name("stress-block-norm-obstruction.py")
)
central_charge = base["central_charge"]
kappa, parameter = sp.symbols("kappa n")


def gram(weight):
    basis = base["partition"](weight)
    matrix = sp.Matrix(
        [
            [
                base["pairing"](left, right).subs(central_charge, 2 * kappa)
                for right in basis
            ]
            for left in basis
        ]
    )
    return basis, matrix


def residue_polynomial(expression):
    numerator, denominator = sp.cancel(expression).as_numer_denom()
    numerator = sp.Poly(numerator, parameter, modulus=3).as_expr()
    denominator = sp.Poly(denominator, parameter, modulus=3).as_expr()
    assert not denominator.has(parameter)
    assert denominator != 0
    return sp.Poly(
        numerator * pow(int(denominator) % 3, -1, 3),
        parameter,
        modulus=3,
    ).as_expr()


basis5, gram5 = gram(5)
assert basis5 == ((5,), (3, 2))
assert (
    gram5 / kappa - sp.Matrix([[20, 8], [8, 4 * (kappa + 3)]])
).applyfunc(sp.factor) == sp.zeros(2)
assert sp.factor(gram5.det() / kappa**2 - 16 * (5 * kappa + 11)) == 0

basis6, gram6 = gram(6)
assert basis6 == ((6,), (4, 2), (3, 3), (2, 2, 2))
change6 = sp.diag(1, 1, 1, sp.Rational(1, 6))
gram6 = change6 * gram6 * change6
norm6 = kappa * (kappa + 4) * (kappa + 8) / 6
assert sp.factor(gram6[3, 3] - norm6) == 0
cross6 = sp.Matrix([8 * kappa, kappa * (3 * kappa + 8), 10 * kappa])
assert (gram6[:3, 3:4] - cross6).applyfunc(sp.factor) == sp.zeros(3, 1)
orthogonal6 = gram6[:3, :3] - cross6 * cross6.T / norm6
det6 = (
    16
    * (4 * kappa - 1)
    * (5 * kappa + 11) ** 2
    * (7 * kappa + 34)
    / ((kappa + 4) * (kappa + 8))
)
assert sp.factor(orthogonal6.det() / kappa**3 - det6) == 0
translation6 = {
    word: sp.cancel(coefficient / 6)
    for word, coefficient in base["action"](-1, (2, 2, 2)).items()
}
assert translation6 == {
    (3, 2, 2): sp.Rational(1, 2),
    (5, 2): sp.Rational(1, 2),
    (7,): sp.Rational(1, 2),
}

basis7, gram7 = gram(7)
assert basis7 == ((7,), (5, 2), (4, 3), (3, 2, 2))
det7 = (
    512
    * (4 * kappa - 1)
    * (5 * kappa + 11) ** 2
    * (7 * kappa + 34)
)
assert sp.factor(gram7.det() / kappa**4 - det7) == 0

basis8, gram8 = gram(8)
assert basis8 == (
    (8,), (6, 2), (5, 3), (4, 4), (4, 2, 2), (3, 3, 2), (2, 2, 2, 2)
)
change8 = sp.eye(7)
change8[6, 6] = sp.Rational(1, 24)
relative8 = (change8 * gram8 * change8 / kappa).applyfunc(sp.factor)
relative8 = relative8.subs(kappa, 12 * parameter).applyfunc(sp.factor)
det8 = (
    1024
    * (36 * parameter + 23)
    * (40 * parameter + 1)
    * (42 * parameter + 17) ** 2
    * (48 * parameter - 1) ** 2
    * (60 * parameter + 11) ** 4
)
assert sp.factor(relative8.det() - det8) == 0
minor8 = (
    4096
    * (42 * parameter + 17)
    * (48 * parameter - 1)
    * (60 * parameter + 11) ** 3
    * (604800 * parameter**2 + 79320 * parameter - 251)
)
assert sp.factor(relative8[:6, :6].det() - minor8) == 0
assert residue_polynomial(minor8) == -1
assert residue_polynomial(det8 / (40 * parameter + 1)) == -1
for entry in relative8:
    residue_polynomial(entry)

print("The universal weight-5, weight-6, weight-7 and weight-8 Gram identities passed.")
print("The weight-6 unit-line split and divided-translation identity passed.")
print("The weight-8 six-dimensional block and residual determinant are units at 3.")
