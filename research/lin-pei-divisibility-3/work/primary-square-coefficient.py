# /// script
# requires-python = ">=3.10"
# dependencies = ["sympy==1.14.0"]
# ///

"""Reproduce the primary-square descendant coefficient table.

From the repository root, run:
    uv run research/lin-pei-divisibility-3/work/primary-square-coefficient.py

The result is written beside this script as primary-square-coefficient.json.
"""

from functools import lru_cache
from pathlib import Path
import json
import sympy as s

c = s.symbols("c")


def partitions(total, maximum=None, minimum=1):
    if total == 0:
        yield ()
        return
    if maximum is None:
        maximum = total
    for a in range(min(total, maximum), minimum - 1, -1):
        for rest in partitions(total - a, a, minimum):
            yield (a,) + rest


@lru_cache(None)
def act(m, word, h):
    if not word:
        return {}
    a, rest = word[0], word[1:]
    out = {}

    def add(w, value):
        out[w] = s.expand(out.get(w, 0) + value)

    for w, value in act(m, rest, h).items():
        add((a,) + w, value)
    if m > a:
        for w, value in act(m - a, rest, h).items():
            add(w, (m + a) * value)
    elif m == a:
        add(rest, 2 * m * (h + sum(rest)) + c * (m**3 - m) / 12)
    else:
        add((a - m,) + rest, m + a)
    return {w: value for w, value in out.items() if value != 0}


def inner(lam, mu, h):
    state = {mu: s.Integer(1)}
    for m in lam:
        out = {}
        for word, value in state.items():
            for w, coeff in act(m, word, h).items():
                out[w] = s.expand(out.get(w, 0) + value * coeff)
        state = out
    return s.factor(state.get((), 0))


def gamma(lam, N, H):
    value = s.Integer(1)
    for m in lam:
        value *= N + (m - 1) * H - m
        N -= m
    return value


records = []
for h, d in [(6, 2), (4, 2), (4, 4), (2, 2), (2, 4), (2, 6), (0, 2), (0, 4), (0, 6), (0, 8)]:
    basis = list(partitions(d, minimum=2 if h == 0 else 1))
    gram = s.Matrix([[inner(lam, mu, h) for mu in basis] for lam in basis])
    assert gram == gram.T
    rhs = s.Matrix([gamma(lam, h + d, 4) for lam in basis])
    coeff = gram.inv().multiply(rhs)
    coeff = [s.factor(x) for x in coeff]
    residual = gram * s.Matrix(coeff) - rhs
    assert all(s.cancel(x) == 0 for x in residual)
    record = {"h": h, "d": d, "basis": basis, "coeff": [str(x) for x in coeff]}
    records.append(record)
    print(json.dumps(record), flush=True)

Path(__file__).with_suffix(".json").write_text(json.dumps(records, indent=2) + "\n")
