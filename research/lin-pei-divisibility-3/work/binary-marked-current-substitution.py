"""Exact bounded Virasoro substitution for the binary marked current row."""

from functools import cache
import json
from pathlib import Path

import sympy as sp

b, n, f, g = sp.symbols("b n F G")


def add(*states):
    result = {}
    for state in states:
        for word, coefficient in state.items():
            result[word] = result.get(word, 0) + coefficient
    return {word: sp.expand(value) for word, value in result.items() if sp.expand(value) != 0}


def scale(coefficient, state):
    return {word: sp.expand(coefficient * value) for word, value in state.items() if value != 0}


@cache
def prepend(index, word):
    if not word:
        return {(index,): sp.Integer(1)} if index >= 2 else {}
    first, tail = word[0], word[1:]
    if index >= first:
        return {(index,) + word: sp.Integer(1)}
    swapped = {}
    for subword, coefficient in prepend(index, tail).items():
        swapped = add(swapped, scale(coefficient, prepend(first, subword)))
    return add(swapped, scale(first - index, prepend(first + index, tail)))


@cache
def act_word(mode, word):
    if mode <= -1:
        return prepend(-mode, word)
    if mode == 0:
        return {word: sp.Integer(sum(word))} if word else {}
    if not word:
        return {}
    first, tail = word[0], word[1:]
    result = scale(mode + first, act_word(mode - first, tail))
    if mode == first:
        result = add(result, {tail: 2 * n * (mode**3 - mode)})
    for subword, coefficient in act_word(mode, tail).items():
        result = add(result, scale(coefficient, prepend(first, subword)))
    return result


def act(mode, state):
    result = {}
    for word, coefficient in state.items():
        result = add(result, scale(coefficient, act_word(mode, word)))
    return result


vacuum = {(): sp.Integer(1)}
omega = {(2,): sp.Integer(1)}
e = scale(sp.Rational(1, 12), omega)
d = scale(sp.Rational(1, 4), add({(2, 2): 1}, {(4,): -1}))


def hasse_t(order, state):
    result = state
    for _ in range(order):
        result = act(-1, result)
    return scale(1 / sp.factorial(order), result)


q = add(scale(81, d), scale(243, hasse_t(2, e)), scale(-405 * b, act(-1, e)), scale(f, e), scale(g, vacuum))


def invariant_current(state):
    # Input weights are at most five in this calculation; w=q^3+bq^4+b^2q^5+(b^3+1)q^6+...
    return add(act(-1, state), scale(-b, act(0, state)), scale(-2, act(2, state)), scale(-2 * b, act(3, state)), scale(-2 * b**2, act(4, state)), scale(-2 * (b**3 + 1), act(5, state)))


p = invariant_current(q)
h = scale(sp.Rational(1, 2), add(invariant_current(p), scale(b, p)))
p_display = add(act(-1, q), scale(-324 * b, d), scale(-972 * b, hasse_t(2, e)), scale(1215 * b**2, act(-1, e)), scale(-2 * b * f - 3888 * (3 * n + 1), e), scale(324 * n * b**2 - 2 * n * f, vacuum))
h_display = add(hasse_t(2, q), scale(-324 * b, act(-1, d)), scale(-2916 * b, hasse_t(3, e)), scale(486 * b**2, d), scale(3888 * b**2, hasse_t(2, e)), scale(-2 * b * f - 1215 * b**3 - 11664 * n - 6075, act(-1, e)), scale(b**2 * f + (5832 * n + 6804) * b, e), scale(486 * n * b**3 - 3 * n * b * f + 11664 * n**2 - 4860 * n, vacuum))
assert not add(p, scale(-1, p_display))
assert not add(h, scale(-1, h_display))

delta = b**3 - 27
f_actual = b**2 * (351 - 648 * n - 54 / delta)
g_actual = -243 * n * b + (36 * n**2 - 3 * n) * b**4 + 6 * n * b**4 / delta
q_actual = {word: coefficient.subs({f: f_actual, g: g_actual}) for word, coefficient in q.items()}
ward = add(scale(-9, act(-2, q_actual)), scale(15 * b, act(-1, q_actual)), scale(-5 * b**2, act(0, q_actual)), scale(9, act(1, q_actual)), scale(3 * b, act(2, q_actual)), scale(3 * b**2, act(3, q_actual)), scale(3 * b**3 + 9, act(4, q_actual)), scale(12 * n * b**2, q_actual), {word: delta * sp.diff(coefficient, b) for word, coefficient in q_actual.items()})
p_actual = {word: coefficient.subs({f: f_actual, g: g_actual}) for word, coefficient in p.items()}
h_actual = {word: coefficient.subs({f: f_actual, g: g_actual}) for word, coefficient in h.items()}
first = add(act(-1, q_actual), scale(-1, p_actual), scale(4 * b, q_actual))
second = add(scale(-1, act(-2, q_actual)), scale(-3, hasse_t(2, q_actual)), scale(-b, p_actual), scale(-3, h_actual), scale(3, invariant_current(act(-1, q_actual))), scale(-1, ward), scale(-12 * b, add(act(-1, q_actual), scale(-1, p_actual))), scale((2 + 4 * n) * b**2, q_actual))
second_display = {
    (2, 2, 2): 162,
    (3, 2): -sp.Rational(2079, 2) * b,
    (5,): -sp.Rational(2619, 4) * b,
    (4,): sp.Rational(2565, 2) * b**2,
    (2, 2): 2 * f_actual / 3 - 162 * (n + 5) * b**2,
    (3,): -19 * b * f_actual / 12 + (270 * n + sp.Rational(1755, 2)) * b**3 - sp.Rational(8019, 4),
    (2,): 8 * g_actual - (8 * n + 13) * b**2 * f_actual / 12 - (25272 * n + 5994) * b - delta * sp.diff(f_actual, b) / 12,
    (): (2 - 8 * n) * b**2 * g_actual - delta * sp.diff(g_actual, b) - 40 * n * b * f_actual - 1296 * n * b**3 - 34992 * n**2 - 51030 * n,
}
assert all(sp.cancel(value) == 0 for value in add(second, scale(-1, second_display)).values())


def serialize(state):
    return [{"word": list(word), "coefficient": str(sp.factor(value))} for word, value in sorted(state.items(), reverse=True)]


output = {
    "status": "Exact bounded universal Virasoro calculation; no current primitive or scalar vanishing inferred.",
    "central_charge": "24*n",
    "q": serialize(q),
    "D_q": serialize(p),
    "H_q": serialize(h),
    "Delta_nabla_q": serialize(ward),
    "ordered_boundary_left_first": serialize(first),
    "ordered_boundary_left_second": serialize(second),
    "checked": ["D_q displayed formula", "H_q displayed formula", "ordered boundary-left second row"],
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({"checked": output["checked"], "artifact": str(destination), "ward_word_count": len(ward)}))
