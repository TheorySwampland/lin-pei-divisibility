# /// script
# dependencies = ["sympy"]
# ///
"""Universal low-weight secondary trace calculation.

The state-mode recursion is Borcherds' iterate identity. All parameters remain
symbolic; no VOA family is sampled.
"""

from functools import cache
from pathlib import Path
import runpy

import sympy as sp


vacuum = runpy.run_path(Path(__file__).with_name("stress-block-norm-obstruction.py"))
c = vacuum["central_charge"]
x = sp.Symbol("x")


def add(target, source, scalar=1):
    for word, coefficient in source.items():
        target[word] = sp.expand(target.get(word, 0) + scalar * coefficient)
        if target[word] == 0:
            del target[word]
    return target


@cache
def reorder(word):
    for i in range(len(word) - 1):
        a, b = word[i : i + 2]
        if a < b:
            result = dict(reorder(word[:i] + (b, a) + word[i + 2 :]))
            add(result, reorder(word[:i] + (a + b,) + word[i + 2 :]), b - a)
            return result
    return {word: sp.Integer(1)}


def prepend(a, vector):
    result = {}
    for word, coefficient in vector.items():
        add(result, reorder((a,) + word), coefficient)
    return result


@cache
def virasoro(mode, word):
    if mode < 0:
        return reorder((-mode,) + word)
    if mode == 0:
        return {word: x + sum(word)}
    if not word:
        return {}
    a, tail = word[0], word[1:]
    result = prepend(a, virasoro(mode, tail))
    add(result, virasoro(mode - a, tail), mode + a)
    if mode == a:
        add(result, {tail: sp.Integer(1)}, c * (mode**3 - mode) / 12)
    return result


def apply_virasoro(mode, vector):
    result = {}
    for word, coefficient in vector.items():
        add(result, virasoro(mode, word), coefficient)
    return result


@cache
def state_mode(state, mode, word):
    if not state:
        return {word: sp.Integer(1)} if mode == -1 else {}
    if sum(word) + sum(state) - mode - 1 < 0:
        return {}
    r, tail = state[0], state[1:]
    result = {}
    first_bound = sum(word) + sum(tail) - mode - 1
    for j in range(first_bound + 1):
        factor = sp.binomial(r + j - 2, j)
        add(result, apply_virasoro(-r - j, state_mode(tail, mode + j, word)), factor)
    for j in range(sum(word) + 2):
        factor = (-1) ** r * sp.binomial(r + j - 2, j)
        for intermediate, coefficient in virasoro(j - 1, word).items():
            add(
                result,
                state_mode(tail, mode + 1 - r - j, intermediate),
                factor * coefficient,
            )
    return result


def trace(state, level):
    module_basis = {0: ((),), 1: ((1,),), 2: ((2,), (1, 1))}[level]
    return sp.expand(
        sum(state_mode(state, sum(state) - 1, word).get(word, 0) for word in module_basis)
    )


def invariants(state):
    p, t1, t2 = (trace(state, level) for level in range(3))
    d = sp.expand(t1 - p)
    d -= d.subs(x, 0)
    g = sp.expand(t2 - t1 - p)
    g -= g.subs(x, 0)
    e = (-1) ** sum(state) * vacuum["action"](sum(state) - 2, state).get((2,), 0)
    return tuple(sp.factor(a) for a in (p, d, g, e))


def data(bound=8):
    states = [word for weight in range(2, bound + 1) for word in vacuum["partition"](weight)]
    values = [invariants(word) for word in states]
    return states, values


if __name__ == "__main__":
    states, values = data()
    for state, value in zip(states, values):
        assert sp.expand(value[0] - vacuum["highest_weight_value"](state, x)) == 0
        vacuum_e = state_mode(state, sum(state) - 1, (2,)).get((2,), 0)
        assert sp.expand(vacuum_e.subs(x, 0) - value[3]) == 0
    assert invariants((2,)) == (x, 0, 0, 2)
    assert sp.expand(invariants((2, 2))[2] - 18 * x) == 0
    print("Universal P, D, G and actual vacuum E identities passed through weight eight.")
    for state, value in zip(states, values):
        print(state, value)
