# /// script
# dependencies = ["sympy"]
# ///
"""Exact next-pole certificate for the finite ternary stress repair.

Run with: uv run research/lin-pei-divisibility-2/work/stress-pole-certificate.py

This computes one universal vacuum Gram singularity. It does not enumerate
VOAs or test Lin--Pei divisibility on a family.
"""

from pathlib import Path
import runpy

import sympy as sp


def valuation_three(value):
    numerator, denominator = sp.Rational(value).as_numer_denom()
    result = 0
    while numerator % 3 == 0:
        numerator //= 3
        result += 1
    while denominator % 3 == 0:
        denominator //= 3
        result -= 1
    return result


def main():
    recurrence = runpy.run_path(
        str(Path(__file__).with_name("stress-block-norm-obstruction.py")),
        run_name="virasoro_recurrence",
    )
    central_charge = recurrence["central_charge"]
    center = sp.Rational(-21, 4)
    basis = recurrence["partition"](14)
    gram = sp.Matrix(
        [
            [recurrence["pairing"](left, right) for right in basis]
            for left in basis
        ]
    )
    kernel = gram.subs(central_charge, center).nullspace()
    assert len(kernel) == 1
    singular = kernel[0] / kernel[0][-1]
    highest_weight = sp.symbols("h")
    highest_row = sp.Matrix(
        [
            recurrence["highest_weight_value"](word, highest_weight)
            for word in basis
        ]
    )
    zhu = sp.factor((singular.T * highest_row)[0])
    expected_zhu = sp.prod(
        highest_weight - sp.Rational((t - 1) * (3 * (t + 1) - 16), 32)
        for t in range(1, 8)
    )
    assert sp.factor(zhu - expected_zhu) == 0
    vacuum_row = sp.Matrix(
        [recurrence["action"](12, word).get((2,), 0) for word in basis]
    )
    assert (singular.T * vacuum_row.subs(central_charge, center))[0] == 0
    slope = sp.factor(
        (singular.T * gram.diff(central_charge).subs(central_charge, center)
         * singular)[0]
    )
    null_value = sp.factor(
        sp.Rational(615, 14) * zhu.subs(highest_weight, 1)
        - zhu.subs(highest_weight, 2)
    )
    residue = sp.factor(null_value**2 / slope)
    assert slope == sp.Rational(-18654785129897098875, 549755813888)
    assert null_value == sp.Rational(-59343921, 2097152)
    assert residue == sp.Rational(-887301829089, 37600977838039000)
    assert valuation_three(residue) == 4

    print("Vacuum grade-fourteen dimension:", len(basis))
    print("Normalized singular Zhu polynomial:", zhu)
    print("P(2)/P(1):", sp.factor(
        zhu.subs(highest_weight, 2) / zhu.subs(highest_weight, 1)
    ))
    print("Gram derivative on the singular vector:", slope)
    print("Selected null-vector functional:", null_value)
    print("Norm residue:", residue)
    print("Its exact 3-valuation:", valuation_three(residue))
    print("The exact next-pole certificate passed.")


if __name__ == "__main__":
    main()
