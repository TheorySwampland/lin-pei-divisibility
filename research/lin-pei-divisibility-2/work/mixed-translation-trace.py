# /// script
# dependencies = ["sympy"]
# ///
"""Integral vacuum-trace tests for the fixed mixed-completion candidate."""

from functools import lru_cache
from pathlib import Path
import runpy

import sympy as sp


mixed = runpy.run_path(
    str(Path(__file__).with_name("mixed-stress-completion.py")),
    run_name="mixed_completion",
)
pbw = mixed["pbw"]
c = mixed["c"]
add = mixed["add"]
action = pbw["action"]
partition = pbw["partition"]


@lru_cache(None)
def state_mode(label, index, vector):
    """Normal-order a vacuum PBW field on one finite vacuum-module state."""
    output_weight = sum(vector) + sum(label) - index - 1
    if output_weight < 0:
        return {}
    if not label:
        return {vector: sp.Integer(1)} if index == -1 else {}
    first, tail = label[0], label[1:]
    result = {}
    for j in range(sum(vector) + sum(tail) - index):
        coefficient = sp.binomial(first - 2 + j, j)
        for intermediate, value in state_mode(tail, index + j, vector).items():
            result = add(result, action(-first - j, intermediate), coefficient * value)
    for j in range(sum(vector) + 2):
        coefficient = (-1) ** first * sp.binomial(first - 2 + j, j)
        for intermediate, value in action(j - 1, vector).items():
            result = add(
                result,
                state_mode(tail, index - first + 1 - j, intermediate),
                coefficient * value,
            )
    return result


def trace(state, weight):
    result = 0
    for label, value in state.items():
        for vector in partition(weight):
            result += value * state_mode(label, sum(label) - 1, vector).get(vector, 0)
    return sp.factor(result)


def candidate():
    divided = {(2, 2, 2): sp.Rational(1, 6)}
    moved = mixed["transform"](divided)
    target = mixed["positive"](moved)
    lift = mixed["right_inverse_l1"](target)
    q = mixed["positive"](
        mixed["scale"](mixed["transform"](lift, inverse=True), sp.Rational(1, 4))
    )
    return mixed["b_operator"](q), sp.factor(moved.get((), 0)), q


def main():
    state, vacuum, q = candidate()
    parameter = sp.symbols("n")
    for value in q.values():
        denominator = sp.cancel(3 * value).as_numer_denom()[1]
        assert denominator.is_Integer and denominator % 3 != 0
    assert sp.factor(trace(state, 2) - vacuum) == 0
    for weight in range(3, 8):
        value = sp.factor(trace(state, weight).subs(c, 24 * parameter))
        print(f"Vacuum grade {weight} trace:", value)
        if weight == 7:
            polynomial = (
                13205160 * parameter**3
                - 12470850 * parameter**2
                + 88561461 * parameter
                + 2267212
            )
            assert sp.factor(value + polynomial / 240) == 0
            assert sp.Poly(polynomial, parameter, modulus=3).as_expr() == 1
            assert 240 % 3 == 0 and 240 % 9 != 0
    print("The grade-seven trace has exact 3-valuation -1.")
    print("All coefficients of 3q are integral at three.")


if __name__ == "__main__":
    main()
