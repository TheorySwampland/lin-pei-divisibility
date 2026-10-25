# /// script
# dependencies = ["sympy"]
# ///
"""One exact mixed-weight completion candidate, with its actual-row test."""

from pathlib import Path
import runpy

import sympy as sp


pbw = runpy.run_path(
    str(Path(__file__).with_name("stress-block-norm-obstruction.py")),
    run_name="virasoro_pbw",
)
c = pbw["central_charge"]
action = pbw["action"]
add = pbw["add"]


def simplify(state):
    return {word: sp.factor(value) for word, value in state.items() if value != 0}


def mode(index, state):
    result = {}
    for word, value in state.items():
        result = add(result, action(index, word), value)
    return simplify(result)


def scale(state, scalar):
    return simplify({word: scalar * value for word, value in state.items()})


def exponential(index, scalar, state):
    result = state.copy()
    term = state
    count = 0
    while term:
        count += 1
        term = scale(mode(index, term), scalar / count)
        result = add(result, term)
    return simplify(result)


coordinate = [
    (1, sp.Rational(1, 2)),
    (2, -sp.Rational(1, 4)),
    (3, sp.Rational(1, 8)),
    (4, -sp.Rational(3, 32)),
    (5, sp.Rational(1, 16)),
    (6, -sp.Rational(3, 64)),
]


def transform(state, inverse=False):
    steps = coordinate if inverse else reversed(coordinate)
    for index, value in steps:
        state = exponential(index, -value if inverse else value, state)
    return state


def positive(state):
    return {word: value for word, value in state.items() if word}


def right_inverse_l1(state):
    result = {}
    for word, value in state.items():
        weight = sum(word)
        lowered = {word: value}
        denominator = 1
        for index in range(weight - 1):
            denominator *= (index + 1) * (2 * weight - index)
            raised = lowered
            for _ in range(index + 1):
                raised = mode(-1, raised)
            result = add(result, raised, sp.Rational((-1) ** index, denominator))
            lowered = mode(1, lowered)
    return simplify(result)


def p_two(state):
    result = scale(mode(1, state), 4)
    top = max((sum(word) for word in state), default=0)
    for index in range(3, top + 1):
        result = add(result, mode(index, state), (-1) ** (index + 1))
    return simplify(result)


def b_operator(state):
    result = {}
    for index, value in [(-5, 1), (-4, 3), (-3, 3), (-2, 1)]:
        result = add(result, mode(index, state), value)
    return simplify(result)


def grade(state, weight):
    return {word: value for word, value in state.items() if sum(word) == weight}


def r_value(state, weight):
    return sp.factor((-1) ** weight * mode(weight, state).get((), 0))


def e_value(state, weight):
    return sp.factor((-1) ** weight * mode(weight - 2, state).get((2,), 0))


def main():
    divided = {(2, 2, 2): sp.Rational(1, 6)}
    moved = transform(divided)
    vacuum = sp.factor(moved.get((), 0))
    kappa = c / 2
    expected = -kappa * (kappa**2 - 15 * kappa + 74) / 384
    assert sp.factor(vacuum - expected) == 0

    target = positive(moved)
    lift = right_inverse_l1(target)
    assert simplify(add(mode(1, lift), target, -1)) == {}
    candidate = positive(scale(transform(lift, inverse=True), sp.Rational(1, 4)))
    expected_output = add(divided, {(): -vacuum})
    assert simplify(add(p_two(candidate), expected_output, -1)) == {}
    assert max(map(sum, candidate)) == 7

    b_output = b_operator(candidate)
    total_trace = sum(e_value(grade(b_output, weight), weight) for weight in range(2, 13))
    assert sp.factor(total_trace - vacuum) == 0

    print("Coordinate vacuum scalar:", vacuum)
    print("Finite rational preimage z (vacuum removed):")
    for word in sorted(candidate, key=lambda w: (sum(w), w), reverse=True):
        print(word, sp.factor(candidate[word]))
    parameter = sp.symbols("n")
    component = grade(b_output, 4)
    polynomial = 2520 * parameter**2 + 882 * parameter + 215
    expected_trace = (3 * parameter + 1) * polynomial / 1680
    trace = sp.factor(e_value(component, 4).subs(c, 24 * parameter))
    assert sp.factor(trace - expected_trace) == 0
    assert sp.Poly(polynomial, parameter, modulus=3).as_expr() == -1
    assert 1680 % 3 == 0 and 1680 % 9 != 0
    print("Grade-four B-output trace:", trace)
    print("Its exact 3-valuation is -1; Bz is not in the actual projected lattice.")


if __name__ == "__main__":
    main()
