# /// script
# dependencies = ["sympy"]
# ///
"""Exact descendant certificate for the charged weight-two row.

Run with uv run <path-to-this-file>.
The Gram calculation uses two universal Virasoro highest-weight factors,
with symbolic charge and highest weight, not eligible VOA examples.
"""

from math import comb, factorial

import sympy as sp


def tensor_gram_check(level):
    """Compute the norm of S for a partial conformal vector directly."""
    h, charge = sp.symbols("h c")
    other_weight = level - h

    # Coefficient of T_A^j T_B^(N-j) in
    # -T^[N-1] T_A + (N-1) h T^[N].
    coefficient = [
        sp.Rational((level - 1) * comb(level, j), factorial(level)) * h
        - (
            sp.Rational(comb(level - 1, j - 1), factorial(level - 1))
            if j
            else 0
        )
        for j in range(level + 1)
    ]

    norm = 2 * level * h + charge * sp.Rational(level**3 - level, 12)
    norm += 2 * coefficient[level] * factorial(level + 1) * h
    for j, scalar in enumerate(coefficient):
        norm += (
            scalar**2
            * factorial(j)
            * sp.rf(2 * h, j)
            * factorial(level - j)
            * sp.rf(2 * other_weight, level - j)
        )

    q = comb(3 * level - 1, level)
    s = comb(3 * level, level - 1)
    t = comb(level + 1, 3)
    quadratic = q * (level - 2) ** 2 - sp.Rational(2 * s, level) + 2 * (level**2 - 1)
    predicted = t * charge / 2 + 2 * (s - level**2) * h + quadratic * h**2
    assert sp.expand(norm - predicted) == 0

    # Recover the earlier total-stress formula without suppressing its return.
    total = predicted.subs({h: level, charge: 24 * level})
    expected = level**2 * (
        2 * (2 * level**2 - level - 2) + (level - 2) ** 2 * q
    )
    assert sp.expand(total - expected) == 0


def coefficient_check():
    level, q = sp.symbols("N q", nonzero=True)
    s = 3 * level * q / (2 * (2 * level + 1))
    t = level * (level**2 - 1) / 6
    t_double = level * (4 * level**2 - 1) / 3
    a = (s - level**2) / t
    quadratic = q * (level - 2) ** 2 - 2 * s / level + 2 * (level**2 - 1)
    b = quadratic / t - (2 * level - 1) ** 2 / t_double
    a_third = (3 * q - 2 * level * (2 * level + 1)) / (
        (2 * level + 1) * (level**2 - 1)
    )
    gamma = (
        12
        - 3 * (2 * level - 1) / (2 * level + 1)
        + 6 * q / (level**2 - 1) * ((level - 2) ** 2 - 3 / (2 * level + 1))
    )
    assert sp.cancel(a / 3 - a_third) == 0
    assert sp.cancel(level * b - gamma) == 0


def main():
    coefficient_check()
    for level in range(2, 11):
        tensor_gram_check(level)
    print("Universal coefficient identities passed.")
    print("Symbolic tensor-Virasoro Gram contractions passed at levels 2 through 10.")
    print("The total-stress specialization retains every descendant cross term.")
    print("All-weight arithmetic and primary trace parity are proved in the companion note.")


if __name__ == "__main__":
    main()
