# /// script
# dependencies = ["sympy"]
# ///
"""Exact consistency checks for lattice-defect.md; run with uv run <this-file>."""

from fractions import Fraction

import sympy as sp

from modular_check import (
    colored_partition,
    divisor_sum,
    euler_product,
    multiply,
    power,
)


def check_branch() -> None:
    count = exceptional = 0
    for n in range(1, 121):
        for m in range(3, 12 * n + 1, 3):
            r = a = 24 * n - 2 * m
            if m < a or (m - a) % 2:
                continue
            t = (m - a) // 2
            assert 3 * a + 4 * t == 24 * n
            assert t % 3 == 0
            assert t >= 3 or n % 3 == 0
            if t == 0:
                assert a == m == r == 8 * n
                exceptional += 1
            count += 1
    print(f"Branch: {count} admissible tuples; {exceptional} defect-one cases, all 3|n.")

    sigma = divisor_sum(120, 1)
    assert (9 * Fraction(2, 9)).denominator == 1
    for i in range(1, 121):
        coefficient = Fraction(2, 3) * sigma[i]
        if i % 3 == 0:
            coefficient -= 2 * sigma[i // 3]
        assert (9 * coefficient).denominator == 1
    print("Twisted insertion: constant and 120 coefficients have denominator dividing 9.")


def check_isometry() -> None:
    roots = sp.Matrix(
        [
            [sp.Rational(x, 2) for x in [1, -1, -1, -1, -1, -1, -1, 1]],
            [1, 1, 0, 0, 0, 0, 0, 0],
            [-1, 1, 0, 0, 0, 0, 0, 0],
            [0, -1, 1, 0, 0, 0, 0, 0],
            [0, 0, -1, 1, 0, 0, 0, 0],
            [0, 0, 0, -1, 1, 0, 0, 0],
            [0, 0, 0, 0, -1, 1, 0, 0],
            [0, 0, 0, 0, 0, -1, 1, 0],
        ]
    )
    gram = roots * roots.T
    identity = sp.eye(8)
    assert gram.det() == 1
    assert all(gram[i, i] == 2 for i in range(8))
    assert all(entry.is_Integer for entry in gram)
    coxeter = identity
    for i in range(8):
        coxeter = coxeter * (identity - identity[:, i] * gram[i, :])
    nu = coxeter**10
    assert nu**3 == identity
    assert identity + nu + nu**2 == sp.zeros(8)
    assert nu.T * gram * nu == gram
    assert all(entry.is_Integer for entry in nu)
    print("E8: integral isometry of order 3, fixed-point-free, on an even unimodular Gram matrix.")


def check_example() -> None:
    precision = 4
    e4 = [1] + [240 * x for x in divisor_sum(precision, 3)[1:]]
    j_bar = multiply(
        power(e4, 3, precision), colored_partition(24, precision), precision
    )
    lattice_dimension = power(j_bar, 4, precision)[4]
    e4_at_three = [e4[i // 3] if i % 3 == 0 else 0 for i in range(5)]
    partition = colored_partition(36, 1)
    inverse_at_three = [partition[i // 3] if i % 3 == 0 else 0 for i in range(5)]
    twining = multiply(
        multiply(
            power(e4_at_three, 3, precision),
            power(euler_product(precision), 12, precision),
            precision,
        ),
        inverse_at_three,
        precision,
    )
    twining_constant = twining[4]
    fixed_rank = 3 * 8
    moving_rank = 9 * 8 - fixed_rank + 3 * 8
    m = moving_rank // 2
    discriminant_exponent = fixed_rank
    assert (m - discriminant_exponent) % 2 == 0
    defect = 3 ** ((m - discriminant_exponent) // 2)
    assert defect == 9**3 == 729
    numerator = lattice_dimension + 2 * twining_constant
    assert numerator % 3 == 0
    orbifold_dimension = numerator // 3 + 2 * defect
    assert lattice_dimension == 2042124031080
    assert twining_constant == -9171
    assert orbifold_dimension == 680708005704
    assert orbifold_dimension % 24 == 0
    print(f"E8^12: lattice={lattice_dimension}, twining={twining_constant}, defect={defect}.")
    print(f"Orbifold grade 4: {orbifold_dimension}=24*{orbifold_dimension // 24}.")
    print(f"Both twisted sectors contribute: {2 * defect} states at grade 4.")


if __name__ == "__main__":
    check_branch()
    check_isometry()
    check_example()
