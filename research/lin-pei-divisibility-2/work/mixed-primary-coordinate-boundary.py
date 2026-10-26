# /// script
# dependencies = ["sympy"]
# ///
"""Universal mixed-primary projection and its exact binomial conductor.

Run with: uv run research/lin-pei-divisibility-2/work/mixed-primary-coordinate-boundary.py

This computes one weight-six mixed negative product at symbolic central charge.
It imports the existing Virasoro commutator routine without running its earlier
certificate. No family of VOAs or characters is enumerated.
"""

from pathlib import Path
import runpy

import sympy as sp


base = runpy.run_path(Path(__file__).with_name("stress-block-norm-obstruction.py"))
c = base["central_charge"]
n, x = sp.symbols("n x")


def mixed_current_row(word, weight):
    """Pair L_-word 1 with a_(1-weight) b, normalized by a_1 b = 1."""
    mode = 1 - weight
    value = sp.Integer(1)
    for positive_mode in word:
        value *= -mode
        mode += positive_mode
    assert mode == 1
    return value


def residue_unit(expression, prime):
    """Certify a rational function is a unit for every integer n at prime."""
    numerator, denominator = sp.cancel(expression).as_numer_denom()
    residues = [
        sp.Poly(term, n, modulus=prime).as_expr()
        for term in (numerator, denominator)
    ]
    assert all(not term.has(n) and term != 0 for term in residues)


def main():
    basis = base["partition"](6)
    assert basis == ((6,), (4, 2), (3, 3), (2, 2, 2))
    gram = sp.Matrix([
        [base["pairing"](left, right) for right in basis]
        for left in basis
    ])
    row = sp.Matrix([mixed_current_row(word, 6) for word in basis])
    assert row == sp.Matrix([5, 5, 10, 15])
    denominator = c * (2 * c - 1) * (5 * c + 22) * (7 * c + 68)
    projection = sp.Matrix([
        20 * (c**3 + 10 * c**2 - 4 * c - 4) / denominator,
        20 * (5 * c**2 + 33 * c - 26) / denominator,
        5 * (17 * c**2 + 150 * c - 56) / (2 * denominator),
        40 * (4 * c - 1) / denominator,
    ])
    assert (gram * projection - row).applyfunc(sp.factor) == sp.zeros(4, 1)

    polynomial = sp.factor(sum(
        coefficient * base["highest_weight_value"](word, x)
        for coefficient, word in zip(projection, basis)
    ))
    newton = [sp.factor(sum(
        (-1) ** (degree - argument) * sp.binomial(degree, argument)
        * polynomial.subs(x, argument)
        for argument in range(degree + 1)
    )) for degree in range(4)]
    expected = [
        sp.Integer(0),
        25 * (4 * c**3 + 77 * c**2 + 362 * c - 200) / denominator,
        20 * (47 * c**2 + 492 * c - 248) / denominator,
        240 * (4 * c - 1) / denominator,
    ]
    assert all(sp.factor(left - right) == 0 for left, right in zip(newton, expected))
    assert sp.factor(newton[3] - 6 * projection[3]) == 0

    specialized = [sp.factor(value.subs(c, 24 * n)) for value in newton[1:]]
    # The normalized coefficients have exact valuations (0,0,1) above 3.
    for value, extra_power in zip(specialized, (0, 0, 1)):
        residue_unit(3 * n * value / 3**extra_power, 3)
    # The normalized coefficients have exact valuations (0,2,1) above 2.
    for value, extra_power in zip(specialized, (0, 2, 1)):
        residue_unit(8 * n * value / 2**extra_power, 2)

    leading = 5 * (96 * n - 1) / (
        4 * n * (48 * n - 1) * (60 * n + 11) * (42 * n + 17)
    )
    assert sp.factor(specialized[2] - leading) == 0
    assert leading.subs(n, 2) == sp.Rational(191, 2011112)

    print("The actual weight-six Ward row, projection, and Newton coefficients passed.")
    print("The exact binomial-polynomial conductor is (3n) above 3 and (8n) above 2.")
    print("At c=48 the leading divided-power coefficient is 191/2011112, a 3-adic unit.")


if __name__ == "__main__":
    main()
