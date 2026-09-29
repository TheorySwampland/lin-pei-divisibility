"""Verify the S9 counterexample by two exact symmetric-product calculations."""

import sys

sys.dont_write_bytecode = True

from construction_check import dmvv_constant, seed
from modular_check import colored_partition, divisor_sum, multiply, power


def inverse(series: list[int], precision: int) -> list[int]:
    assert series[0] == 1
    result = [1] + [0] * precision
    for degree in range(1, precision + 1):
        result[degree] = -sum(
            series[index] * result[degree - index]
            for index in range(1, degree + 1)
        )
    return result


def main() -> None:
    precision = 12
    e4 = [1] + [240 * value for value in divisor_sum(precision, 3)[1:]]
    e6 = [1] + [-504 * value for value in divisor_sum(precision, 5)[1:]]
    inverse_e4_cube = inverse(power(e4, 3, precision), precision)
    inverse_e4_square_e6 = inverse(
        multiply(power(e4, 2, precision), e6, precision), precision
    )
    constant_seed = colored_partition(1, precision)

    # The denominator identity plus a formal residue gives actual CT.
    actual_constant = multiply(
        colored_partition(721, precision), inverse_e4_square_e6, precision
    )
    # Evaluating each modular-function coefficient at j=0 gives another quotient.
    evaluation_at_zero = multiply(
        colored_partition(721, precision), inverse_e4_cube, precision
    )
    assert all(
        (left - right) % 24 == 0
        for left, right in zip(actual_constant, evaluation_at_zero)
    )

    # Independent direct Laurent-series Hecke/DMVV recurrence.
    direct = dmvv_constant(seed(1, 1, precision**2), 1, precision)
    assert direct == actual_constant

    ratio = multiply(
        colored_partition(720, precision), inverse_e4_cube, precision
    )
    assert [value % 4 for value in ratio] == [
        1 if degree == 0 else 2 if degree == 8 else 0
        for degree in range(precision + 1)
    ]
    assert [value % 3 for value in ratio] == [
        1 if degree == 0 else 2 if degree == 9 else 0
        for degree in range(precision + 1)
    ]

    residual = [
        degree * (actual_constant[degree] - constant_seed[degree]) % 12
        for degree in range(precision + 1)
    ]
    assert actual_constant[9] == 6220112958898154797499624
    assert evaluation_at_zero[9] == -8362981615428848833000
    assert constant_seed[9] == 30
    assert residual[:10] == [0] * 9 + [6]

    print("Direct DMVV recurrence and denominator/residue formula agree through N=12.")
    print("CT F_S9(j+1) =", actual_constant[9])
    print("O_S9(1) =", constant_seed[9])
    print("9 * (CT F_S9(j+1) - O_S9(1)) modulo 12 =", residual[9])
    print("Residual for N=0,...,12:", residual)
    print("This disproves the stronger formal congruence, not the VOA conjecture.")


if __name__ == "__main__":
    main()
