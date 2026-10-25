# /// script
# dependencies = ["sympy"]
# ///
"""Exact trace-moment obstruction and a finite intrinsic stress correction.

Run with uv run <path-to-this-file> [--show-vectors].
This is a symbolic calculation in c and trace moments, not a VOA-family scan.
"""

import argparse
from pathlib import Path
import runpy

import sympy as sp


pbw = runpy.run_path(
    str(Path(__file__).with_name("stress-block-norm-obstruction.py")),
    run_name="virasoro_pbw",
)
c = pbw["central_charge"]
partition = pbw["partition"]
pairing = pbw["pairing"]
action = pbw["action"]
highest = pbw["highest_weight_value"]


def data(weight):
    basis = partition(weight)
    gram = sp.Matrix([[pairing(left, right) for right in basis] for left in basis])
    primary_one = sp.Matrix([highest(word, 1) for word in basis])
    primary_two = sp.Matrix([highest(word, 2) for word in basis])
    vacuum_two = sp.Matrix(
        [(-1) ** weight * action(weight - 2, word).get((2,), 0) for word in basis]
    )
    lowered_primary = sp.Matrix(
        [
            sum(value * highest(output, 1) for output, value in action(1, word).items())
            for word in basis
        ]
    )
    descendant = primary_one + sp.Rational(weight - 1, 2) * (
        weight * primary_one + lowered_primary
    )
    return basis, gram, primary_one, primary_two, vacuum_two, descendant


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--show-vectors", action="store_true")
    args = parser.parse_args()

    basis, gram, p_one, p_two, vacuum_two, descendant = data(8)
    assert list(p_one) == [7, 7, 14, 21, 21, 28, 105]
    assert list(p_two) == [14, 24, 44, 60, 80, 108, 384]
    assert list(descendant - p_two) == [0, 32, 26, 24, 88, 116, 456]
    assert list((vacuum_two - p_two) / c) == [0, sp.Rational(35, 2), 0, 0, 10, 18, 96]

    first_moment, dimension_two, second_moment = sp.symbols("R D S")
    functional = (
        vacuum_two
        - p_two
        + dimension_two * p_two
        + first_moment * (descendant - p_two)
        - second_moment * p_one
    )
    inverse = gram.inv()
    norm = sp.factor((functional.T * inverse * functional)[0])

    parameter, a, b, k = sp.symbols("n a b k")
    denominator = (
        (36 * parameter + 23)
        * (40 * parameter + 1)
        * (42 * parameter + 17)
        * (48 * parameter - 1)
        * (60 * parameter + 11)
    )
    specialized = norm.subs(
        {c: 24 * parameter, first_moment: 9 * a, dimension_two: 3 * b, second_moment: 3 * k}
    )
    polynomial = sp.cancel(4 * parameter * denominator * specialized / 3)
    polynomial = sp.Poly(polynomial, parameter, a, b, k, domain=sp.ZZ).as_expr()
    reduction = sp.Poly(polynomial, parameter, a, b, k, modulus=3).as_expr()
    expected = b * k * parameter + b * k + b * parameter**2 + b * parameter + k**2 - k * parameter - parameter**3
    assert sp.Poly(reduction - expected, parameter, a, b, k, modulus=3).is_zero
    branch = sp.Poly(polynomial.subs(parameter, -1), a, b, k, modulus=3).as_expr()
    assert sp.Poly(branch - (k - 1) ** 2, a, b, k, modulus=3).is_zero
    individual_branch = sp.Poly(
        polynomial.subs({parameter: -1, k: 27 * a**2}), a, b, modulus=3
    ).as_expr()
    assert individual_branch == 1

    singular_charge = -sp.Rational(3, 5)
    singular = gram.subs(c, singular_charge).nullspace()[0]
    null_value = sp.factor((singular.T * functional)[0].subs(c, singular_charge))
    assert sp.factor(
        null_value
        - sp.Rational(3, 200)
        * (615 * dimension_two - 209 * first_moment - 14 * second_moment - 615)
    ) == 0

    weights = [2 - sp.Rational(615, 28), sp.Rational(615, 14), -sp.Rational(615, 28), -1]
    grades_one = [0, 1, 2, 0]
    grades_two = [1, 2, 3, 2]
    assert sum(weights) == 1
    assert sum(x * y for x, y in zip(weights, grades_one)) == 0
    assert sum(x * y for x, y in zip(weights, grades_two)) == 0
    assert sum(x * y**2 for x, y in zip(weights, grades_one)) == -sp.Rational(615, 14)

    print("The moment polynomial is integral and has the asserted reduction modulo three.")
    print("On n=-1 mod3 it reduces to (S/3-1)^2; for one trace with r=9a it reduces to 1.")
    print("The exact grade-eight cancellation condition is 615(D-1)-209R-14S=0.")
    print("The four separately normalized trace blocks realize R=D=0, S=-615/14.")

    for weight in range(2, 9):
        basis, gram, p_one, p_two, vacuum_two, _ = data(weight)
        functional = vacuum_two - p_two + sp.Rational(615, 14) * p_one
        vector = (gram.inv() * functional).applyfunc(sp.factor)
        assert (gram * vector - functional).applyfunc(sp.factor) == sp.zeros(len(basis), 1)
        for word, coefficient in zip(basis, vector):
            # At weight eight replace L_-2^4 by 24 w_4, an actual coordinate state.
            scalar = 24 if word == (2, 2, 2, 2) else 1
            rewritten = sp.factor(scalar * coefficient.subs(c, 24 * parameter))
            _, coefficient_denominator = rewritten.as_numer_denom()
            reduced_denominator = sp.Poly(coefficient_denominator, parameter, modulus=3)
            assert reduced_denominator.eval(1) % 3 != 0
            assert reduced_denominator.eval(-1) % 3 != 0
            if args.show_vectors:
                label = "w_4" if scalar == 24 else word
                print(weight, label, rewritten)
        print(f"Weight {weight}: actual integral stress-word expression verified.")
    print("All exact symbolic certificates passed.")


if __name__ == "__main__":
    main()
