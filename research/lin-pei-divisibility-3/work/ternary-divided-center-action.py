"""Exact finite coefficient certificate for the ternary divided central action.

Run with: uv run --with sympy python <this-file>
"""

from functools import lru_cache

import sympy as sp


n = sp.symbols("n")
central = 24 * n


def add(out, vector, scale=1):
    for word, coefficient in vector.items():
        out[word] = sp.expand(out.get(word, 0) + scale * coefficient)
        if out[word] == 0:
            del out[word]
    return out


@lru_cache(None)
def create(index, word):
    if index == 1 and not word:
        return {}
    if not word or index >= word[0]:
        return {(index,) + word: sp.Integer(1)}
    first, rest = word[0], word[1:]
    out = {}
    for new_word, coefficient in create(index, rest).items():
        add(out, create(first, new_word), coefficient)
    add(out, create(index + first, rest), first - index)
    return out


@lru_cache(None)
def act(index, word):
    if index < 0:
        return create(-index, word)
    if index == 0:
        return {word: sp.Integer(sum(word))}
    if not word:
        return {}
    first, rest = word[0], word[1:]
    out = {}
    for new_word, coefficient in act(index, rest).items():
        add(out, create(first, new_word), coefficient)
    add(out, act(index - first, rest), index + first)
    if index == first:
        add(
            out,
            {rest: sp.Integer(1)},
            central * sp.Rational(index**3 - index, 12),
        )
    return out


def apply_mode(index, vector):
    out = {}
    for word, coefficient in vector.items():
        add(out, act(index, word), coefficient)
    return out


def square_mode(index, vector):
    out = {}
    for word, coefficient in vector.items():
        level = sum(word)
        if level + 3 - index < 0:
            continue
        for j in range(max(-1, level - index + 1) + 1):
            add(
                out,
                apply_mode(-2 - j, act(index + j - 1, word)),
                coefficient,
            )
        for j in range(level + 2):
            add(
                out,
                apply_mode(index - j - 2, act(j - 1, word)),
                coefficient,
            )
    return out


def cube_mode(index, vector):
    out = {}
    for word, coefficient in vector.items():
        level = sum(word)
        if level + 5 - index < 0:
            continue
        for j in range(max(-1, level + 3 - index) + 1):
            add(
                out,
                apply_mode(
                    -2 - j,
                    square_mode(index + j, {word: sp.Integer(1)}),
                ),
                coefficient,
            )
        for j in range(level + 2):
            add(
                out,
                square_mode(index - j - 1, act(j - 1, word)),
                coefficient,
            )
    return out


def mod_three(expression, *variables):
    return sp.Poly(sp.expand(expression), *variables, modulus=3).as_expr()


def divided_vector_mod_three(vector):
    result = {
        word: mod_three(coefficient / 3, n)
        for word, coefficient in vector.items()
    }
    return {word: coefficient for word, coefficient in result.items() if coefficient}


poisson_expected = {
    2: {(9,): sp.Integer(1), (3, 3, 3): sp.Integer(-1)},
    5: {(2, 2, 2): sp.Integer(1)},
}
for j in range(12):
    actual = divided_vector_mod_three(cube_mode(j, {(2, 2, 2): sp.Integer(1)}))
    assert actual == poisson_expected.get(j, {}), (j, actual)

selected = [
    {
        (7,): 5 * (24 * n + 1),
        (5, 2): 12 * (2 * n + 1),
        (4, 3): 24 * n + 7,
        (3, 2, 2): sp.Integer(5),
    },
    {
        (6,): 4 * (24 * n + 1),
        (4, 2): 2 * (12 * n + 5),
        (3, 3): 12 * n + 5,
        (2, 2, 2): sp.Integer(2),
    },
    {(5,): 7 * (12 * n + 1), (3, 2): 24 * n + 13},
    {(4,): 6 * (12 * n + 1), (2, 2): 4 * (3 * n + 2)},
    {(3,): 72 * n + 11},
    {(2,): 8 * (9 * n + 2)},
    {},
    {(): 192 * n},
]
for j, expected in enumerate(selected):
    actual = cube_mode(j, {(2,): sp.Integer(1)})
    assert all(sp.expand(actual.get(word, 0) / 3 - coefficient) == 0
               for word, coefficient in expected.items()), (j, actual)
    assert set(actual) == set(expected), (j, actual)

# Compute the universal positive-coordinate coaction through weight six.
b = sp.symbols("b1:7")
alpha = sp.symbols("a2:8")
t = sp.symbols("t")
vector_field = sum(b[j - 1] * t ** (j + 1) for j in range(1, 7))


def truncate(poly):
    return sp.Add(
        *(coefficient * t ** power[0]
          for power, coefficient in sp.Poly(sp.expand(poly), t).terms()
          if power[0] <= 7)
    )


current = t
flow = t
for order in range(1, 7):
    current = truncate(vector_field * sp.diff(current, t))
    flow = sp.expand(flow + current / sp.factorial(order))

log_coordinate = {}
for j in range(1, 7):
    log_coordinate[b[j - 1]] = sp.expand(
        alpha[j - 1]
        - (flow.coeff(t, j + 1).subs(log_coordinate) - b[j - 1])
    )

current = {(2, 2, 2): sp.Integer(1)}
coaction = dict(current)
for order in range(1, 7):
    next_vector = {}
    for j in range(1, 7):
        add(next_vector, apply_mode(j, current), b[j - 1])
    current = next_vector
    add(coaction, current, sp.Rational(1, sp.factorial(order)))

u, v, w, x, _, _ = alpha
coordinate_expected = {
    (5,): -u,
    (3, 2): sp.Integer(0),
    (4,): sp.Integer(0),
    (2, 2): u**2 - v,
    (3,): -u * v - w,
    (2,): x - u**4 - u**2 * v - v**2,
    (): n * (u**6 - v**3),
}
for word, coefficient in coaction.items():
    if word == (2, 2, 2):
        assert coefficient == 1
        continue
    divided = sp.expand(coefficient.subs(log_coordinate) / 3)
    assert all(value.q == 1 for value in sp.Poly(divided, n, *alpha).coeffs())
    expected = coordinate_expected[word]
    assert mod_three(divided - expected, n, *alpha) == 0, (word, divided)

print("Verified: 12 Poisson rows, 8 selected singular rows, and full coordinate jet.")
