#!/usr/bin/env python3
"""Exact untwisted Pauli invariant character; no twisted sector is included.

Run from the repository root:
    uv run python research/lin-pei-divisibility/work/computation/extraspecial_sixteen_untwisted.py --n 6

For G = 2_+^{1+8} on 3*n copies of its real 16-dimensional representation,
average the full NS exterior Fock traces over the 512 actual group elements.
Use x = q^(1/2) for F_± and q for H_±.  Binomial multiplication and an
independently implemented logarithmic-derivative recurrence must agree at
every coefficient through the requested cutoff.  Only Python integers and
the standard library are used.
"""

from __future__ import annotations

import argparse
import json
from math import comb


def odd_binomial_product(multiplicity: int, degree: int, sign: int) -> list[int]:
    """Truncate product_{r odd > 0} (1 + sign*z^r)^multiplicity."""
    coefficients = [1] + [0] * degree
    for step in range(1, degree + 1, 2):
        result = [0] * (degree + 1)
        for power in range(min(multiplicity, degree // step) + 1):
            shift = step * power
            factor = comb(multiplicity, power) * sign**power
            for source in range(degree - shift + 1):
                result[source + shift] += coefficients[source] * factor
        coefficients = result
    return coefficients


def odd_divisor_sum(value: int) -> int:
    return sum(divisor for divisor in range(1, value + 1, 2) if value % divisor == 0)


def logarithmic_recurrence(multiplicity: int, degree: int, sign: int) -> list[int]:
    """Independent exact recurrence from z*P'(z)/P(z).

    If sign=+1, its z^j coefficient is
        multiplicity * (-1)^(j+1) * sum_{r|j, r odd} r.
    If sign=-1, it is
        -multiplicity * sum_{r|j, r odd} r.
    Then j*a_j = sum_{i=1}^j log_i*a_{j-i}.
    """
    logarithmic = [0] * (degree + 1)
    for index in range(1, degree + 1):
        if sign == 1:
            coefficient_sign = 1 if index % 2 else -1
        else:
            coefficient_sign = -1
        logarithmic[index] = multiplicity * coefficient_sign * odd_divisor_sum(index)

    coefficients = [1] + [0] * degree
    for index in range(1, degree + 1):
        numerator = sum(
            logarithmic[part] * coefficients[index - part]
            for part in range(1, index + 1)
        )
        quotient, remainder = divmod(numerator, index)
        if remainder:
            raise ArithmeticError(f"Nonintegral recurrence coefficient at degree {index}")
        coefficients[index] = quotient
    return coefficients


def verified_product(multiplicity: int, degree: int, sign: int) -> list[int]:
    product = odd_binomial_product(multiplicity, degree, sign)
    recurrence = logarithmic_recurrence(multiplicity, degree, sign)
    if product != recurrence:
        raise ArithmeticError("Product and logarithmic recurrence disagree")
    return product


def calculate(parameter: int) -> dict[str, object]:
    if parameter <= 0:
        raise ValueError("n must be positive")
    fermions = 48 * parameter
    half_step_cutoff = 2 * parameter
    f_plus = verified_product(fermions, half_step_cutoff, 1)
    f_minus = verified_product(fermions, half_step_cutoff, -1)
    h_plus = verified_product(fermions // 2, parameter, 1)
    h_minus = verified_product(fermions // 2, parameter, -1)

    # Odd powers in the factors imply P_-(z) = P_+(-z).
    assert f_minus == [(-1) ** index * value for index, value in enumerate(f_plus)]
    assert h_minus == [(-1) ** index * value for index, value in enumerate(h_plus)]

    invariant_half_steps = []
    for half_step in range(half_step_cutoff + 1):
        numerator = f_plus[half_step] + f_minus[half_step]
        if half_step % 2 == 0:
            grade = half_step // 2
            numerator += 240 * h_plus[grade] + 270 * h_minus[grade]
        quotient, remainder = divmod(numerator, 512)
        if remainder or quotient < 0:
            raise ArithmeticError(f"Invalid Reynolds average at half-step {half_step}")
        if half_step % 2 and quotient:
            raise ArithmeticError("Odd NS parity survived the central average")
        invariant_half_steps.append(quotient)

    critical_f_plus = f_plus[half_step_cutoff]
    critical_f_minus = f_minus[half_step_cutoff]
    critical_h_plus = h_plus[parameter]
    critical_h_minus = h_minus[parameter]
    numerator = (
        critical_f_plus
        + critical_f_minus
        + 240 * critical_h_plus
        + 270 * critical_h_minus
    )
    critical = invariant_half_steps[half_step_cutoff]
    assert numerator == 512 * critical

    f_occupation_check = None
    h_occupation_check = None
    if parameter == 6:
        # The 15 odd-part occupations of x-degree 12, independently grouped.
        multiplicity = 288
        choose = {power: comb(multiplicity, power) for power in range(13)}
        f_occupation_check = (
            choose[12]
            + multiplicity * (choose[9] + choose[7] + choose[5] + choose[3])
            + choose[2] * choose[6]
            + choose[3] ** 2
            + choose[4]
            + multiplicity**2 * choose[4]
            + 2 * multiplicity**2 * choose[2]
            + choose[2] ** 2
            + 3 * multiplicity**2
        )
        assert f_occupation_check == critical_f_plus
        # The four possible occupations of odd q-modes 1, 3, 5 at grade six.
        h_occupation_check = (
            comb(144, 6) + 144 * comb(144, 3) + comb(144, 2) + 144**2
        )
        assert h_occupation_check == critical_h_plus
        assert critical_h_minus == critical_h_plus
        assert 256 * critical == critical_f_plus + 255 * critical_h_plus

    return {
        "scope": "untwisted invariant contribution only; no magnetic or other twisted sector",
        "n": parameter,
        "real_fermions": fermions,
        "group_order": 512,
        "group_element_count": {
            "identity": 1,
            "central_parity": 1,
            "anisotropic_lift": 240,
            "noncentral_singular_lift": 270,
        },
        "critical_trace_coefficient": {
            "F_plus": critical_f_plus,
            "F_minus": critical_f_minus,
            "H_plus": critical_h_plus,
            "H_minus": critical_h_minus,
        },
        "weighted_reynolds_numerator": numerator,
        "numerator_mod_6144": numerator % (512 * 12),
        "untwisted_critical_dimension": critical,
        "critical_residue": {str(modulus): critical % modulus for modulus in (2, 3, 4, 12)},
        "untwisted_dimension_by_integral_grade": invariant_half_steps[::2],
        "product_recurrence_agreement": "all four trace series, every retained coefficient",
        "F_plus_grade_six_occupation_check": f_occupation_check,
        "H_plus_grade_six_occupation_check": h_occupation_check,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, default=6, help="positive parameter (default: 6)")
    arguments = parser.parse_args()
    if arguments.n <= 0:
        parser.error("--n must be positive")
    print(json.dumps(calculate(arguments.n), indent=2))


if __name__ == "__main__":
    main()
