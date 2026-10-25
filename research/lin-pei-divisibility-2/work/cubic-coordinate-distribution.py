# /// script
# dependencies = ["sympy"]
# ///
"""Universal cubic distribution and weight-nine coordinate Gram certificate.

Run with: uv run research/lin-pei-divisibility-2/work/cubic-coordinate-distribution.py

All calculations keep the negative-mode parameter or central charge symbolic.
No VOA family or numerical character congruence is enumerated.
"""

from functools import lru_cache
from pathlib import Path
import runpy

import sympy as sp


base = runpy.run_path(
    Path(__file__).with_name("stress-block-norm-obstruction.py")
)
mode, kappa, parameter = sp.symbols("m kappa n")
second = (mode - 1) / 2
third = (mode - 1) * (5 * mode - 4) / 12


def add_term(output, key, coefficient):
    output[key] = sp.expand(output.get(key, 0) + coefficient)


def vector_field_action(vector):
    """Act on s^r z^(1-j*m) using the proposed substitution logarithm."""
    output = {}
    for (order, degree), coefficient in vector.items():
        for shift, value in ((1, 1), (2, second), (3, third)):
            if order + shift <= 3:
                add_term(
                    output,
                    (order + shift, degree + shift),
                    coefficient * value * (1 - degree * mode),
                )
    return output


flow = {}
iterate = {(0, 0): sp.Integer(1)}
for power in range(4):
    for key, coefficient in iterate.items():
        add_term(flow, key, coefficient / sp.factorial(power))
    iterate = vector_field_action(iterate)
flow = {key: sp.factor(value) for key, value in flow.items() if value != 0}
assert flow == {(0, 0): 1, (1, 1): 1}


@lru_cache(None)
def ordered_word(word):
    """Order modes L_(-j*m), retaining their symbolic commutator factor m."""
    for index in range(len(word) - 1):
        left, right = word[index : index + 2]
        if left < right:
            output = dict(
                ordered_word(word[:index] + (right, left) + word[index + 2 :])
            )
            for target, coefficient in ordered_word(
                word[:index] + (left + right,) + word[index + 2 :]
            ).items():
                add_term(output, target, mode * (right - left) * coefficient)
            return output
    return {word: sp.Integer(1)}


operator_log = {
    (1, (1,)): -sp.Integer(1),
    (2, (2,)): -second,
    (3, (3,)): -third,
}


def operator_multiply(left, right):
    output = {}
    for (left_order, left_word), left_coefficient in left.items():
        for (right_order, right_word), right_coefficient in right.items():
            order = left_order + right_order
            if order > 3:
                continue
            for word, coefficient in ordered_word(left_word + right_word).items():
                add_term(
                    output,
                    (order, word),
                    left_coefficient * right_coefficient * coefficient,
                )
    return output


operator_exp = {}
iterate = {(0, ()): sp.Integer(1)}
for power in range(4):
    for key, coefficient in iterate.items():
        add_term(operator_exp, key, coefficient / sp.factorial(power))
    iterate = operator_multiply(iterate, operator_log)
operator_exp = {
    key: sp.factor(value) for key, value in operator_exp.items() if value != 0
}
expected_exp = {
    (0, ()): 1,
    (1, (1,)): -1,
    (2, (1, 1)): sp.Rational(1, 2),
    (2, (2,)): -(mode - 1) / 2,
    (3, (1, 1, 1)): -sp.Rational(1, 6),
    (3, (2, 1)): (mode - 1) / 2,
    (3, (3,)): -(mode - 1) * (mode - 2) / 6,
}
assert operator_exp.keys() == expected_exp.keys()
assert all(
    sp.factor(operator_exp[key] - expected_exp[key]) == 0
    for key in expected_exp
)

# All pure flows used in the weight-nine mixed chart are integral at three.
for current_mode in (2, 4, 5, 6, 7, 8, 9):
    for power in range(1, 9 // current_mode + 1):
        value = sp.binomial(sp.Rational(1, current_mode), power) * current_mode**power
        assert int(sp.denom(value)) % 3 != 0
assert sp.binomial(sp.Rational(1, 3), 3) * 3**3 == sp.Rational(5, 3)

basis = base["partition"](9)
assert basis == (
    (9,), (7, 2), (6, 3), (5, 4), (5, 2, 2),
    (4, 3, 2), (3, 3, 3), (3, 2, 2, 2),
)
gram = sp.Matrix(
    [[base["pairing"](left, right) for right in basis] for left in basis]
).subs(base["central_charge"], 2 * kappa)

change = sp.eye(8)
change[:, 6] = sp.zeros(8, 1)
change[0, 6] = sp.Rational(1, 3)
change[6, 6] = sp.Rational(1, 6)
change[7, 7] = sp.Rational(1, 6)
assert change.det() == sp.Rational(1, 36)
v9, u9 = change[:, 6], change[:, 7]
coordinate_gram = change.T * gram * change
polynomial_q = 8 * kappa**2 + 54 * kappa + 127
polynomial_r = 4200 * kappa**2 + 6610 * kappa - 251
norm_v = 4 * kappa * polynomial_q / 3
norm_u = kappa * (
    2 * kappa**3 + 42 * kappa**2 + 280 * kappa + 651
) / 3
cross = 2 * kappa * (10 * kappa + 61)
assert sp.factor(coordinate_gram[6, 6] - norm_v) == 0
assert sp.factor(coordinate_gram[7, 7] - norm_u) == 0
assert sp.factor(coordinate_gram[6, 7] - cross) == 0
assert sp.Poly(sp.expand(norm_v.subs(kappa, 12 * parameter)), parameter, modulus=3).as_expr() == parameter
for vector in (v9, u9):
    for value in gram * vector / kappa:
        assert all(
            int(sp.denom(coefficient)) % 3 != 0
            for coefficient in sp.Poly(sp.cancel(value), kappa).all_coeffs()
        )


def act_on_state(current_mode, state):
    output = {}
    for word, coefficient in state.items():
        for target, value in base["action"](current_mode, word).items():
            add_term(
                output, target,
                coefficient * value.subs(base["central_charge"], 2 * kappa),
            )
    return {word: sp.factor(value) for word, value in output.items() if value != 0}


translate = {(2, 2, 2): sp.Rational(1, 6)}
for _ in range(3):
    translate = act_on_state(-1, translate)
translate = {word: sp.factor(value / 6) for word, value in translate.items()}
expected_translate = {
    (3, 3, 3): sp.Rational(1, 6),
    (4, 3, 2): 1,
    (7, 2): 2,
    (5, 4): sp.Rational(1, 2),
    (6, 3): 1,
    (9,): sp.Rational(29, 6),
    (5, 2, 2): sp.Rational(1, 2),
}
assert translate == expected_translate

# The actual orthogonal line is Tz: all other displayed rows have no w4
# component after L1, while T(w4) has u9 coefficient one.
for index in range(7):
    state = {word: change[row, index] for row, word in enumerate(basis) if change[row, index] != 0}
    assert act_on_state(1, state).get((2, 2, 2, 2), 0) == 0
translated_w4 = act_on_state(-1, {(2, 2, 2, 2): sp.Rational(1, 24)})
translated_column = sp.Matrix([translated_w4.get(word, 0) for word in basis])
assert (change.inv() * translated_column)[7] == 1

remaining = [0, 1, 2, 3, 4, 5, 7]
scaled = (
    coordinate_gram.extract(remaining, remaining)
    - coordinate_gram.extract(remaining, [6])
    * coordinate_gram.extract([6], remaining) / norm_v
) / kappa
expected_det = (
    16384 * (3 * kappa + 23) * (4 * kappa - 1)**3
    * (5 * kappa + 11)**5 * (7 * kappa + 34)**2
    * (10 * kappa + 3) / (3 * polynomial_q)
)
expected_minor = (
    8192 * (4 * kappa - 1)**2 * (5 * kappa + 11)**4
    * (7 * kappa + 34) * polynomial_r / polynomial_q
)
assert sp.factor(scaled.det(method="domain-ge") - expected_det) == 0
assert sp.factor(scaled[:6, :6].det(method="domain-ge") - expected_minor) == 0
minor_numerator, minor_denominator = sp.factor(
    expected_minor.subs(kappa, 0)
).as_numer_denom()
assert int(minor_numerator) % 3 * pow(int(minor_denominator) % 3, -1, 3) % 3 == 2
expected_line = (
    2 * kappa * (10 * kappa + 3) * (3 * kappa + 23)
    * (4 * kappa - 1) * (5 * kappa + 11)
    * (7 * kappa + 34) / (3 * polynomial_r)
)
assert sp.factor(kappa * expected_det / expected_minor - expected_line) == 0

print("The universal cubic distribution identities passed.")
print("The exact weight-nine coordinate state and Gram identities passed.")
print("The unit-line complement has one discriminant factor, 40*n+1.")
