"""Explore universal Virasoro one-point contraction identities.

The PBW basis uses square-bracket Virasoro modes.  This is an exploratory
exact-arithmetic program; any mathematical conclusion needs an independent
derivation or review.
"""

from functools import lru_cache
from math import comb

import sympy as sp


def add_scaled(out, value, factor=1):
    if factor:
        for key, coefficient in value.items():
            out[key] = out.get(key, 0) + factor * coefficient
            if not out[key]:
                del out[key]
    return out


@lru_cache(None)
def basis(weight, maximum=None):
    if weight == 0:
        return ((),)
    maximum = weight if maximum is None else min(weight, maximum)
    return tuple(
        (first,) + tail
        for first in range(maximum, 1, -1)
        for tail in basis(weight - first, first)
    )


class Virasoro:
    def __init__(self, charge):
        self.charge = sp.Rational(charge)
        self.x, self.y = sp.symbols("E4 E6")

    @lru_cache(None)
    def act(self, mode, state):
        if mode == 0:
            return {state: sum(state)} if state else {}
        if not state:
            return {(-mode,): sp.S.One} if mode <= -2 else {}
        if mode <= -2 and -mode >= state[0]:
            return {(-mode,) + state: sp.S.One}
        first, tail = state[0], state[1:]
        out = {}
        for term, coefficient in self.act(mode, tail).items():
            add_scaled(out, self.act(-first, term), coefficient)
        add_scaled(out, self.act(mode - first, tail), mode + first)
        if mode == first:
            add_scaled(out, {tail: self.charge * (mode**3 - mode) / 12})
        return out

    @lru_cache(None)
    def vertex(self, state, index, target):
        if sum(state) + sum(target) - index - 1 < 0:
            return {}
        if not state:
            return {target: sp.S.One} if index == -1 else {}
        first, tail = state[0], state[1:]
        out = {}
        for j in range(max(0, sum(tail) + sum(target) - index)):
            factor = comb(first + j - 2, j)
            for term, coefficient in self.vertex(tail, index + j, target).items():
                add_scaled(out, self.act(-first - j, term), factor * coefficient)
        for j in range(sum(target) + 2):
            factor = (-1)**first * comb(first + j - 2, j)
            for term, coefficient in self.act(j - 1, target).items():
                add_scaled(
                    out, self.vertex(tail, index - first + 1 - j, term),
                    factor * coefficient,
                )
        return out

    def product(self, left, index, right):
        out = {}
        for a, ac in left.items():
            for b, bc in right.items():
                add_scaled(out, self.vertex(a, index, b), ac * bc)
        return out

    def derivative(self, expression):
        """Serre derivative of a trace expressed in formal jets f_j."""
        out = {}
        for jet, coefficient in expression.items():
            add_scaled(out, {jet: -self.y * sp.diff(coefficient, self.x) / 3
                            - self.x**2 * sp.diff(coefficient, self.y) / 2})
            add_scaled(out, {jet + 1: coefficient})
        return {jet: sp.expand(coefficient) for jet, coefficient in out.items()}

    @lru_cache(None)
    def eisenstein(self, weight):
        """Dong--Mason normalization, for even weight >= 4."""
        x, y = self.x, self.y
        monomials = [(a, b) for a in range(weight // 4 + 1)
                     for b in range(weight // 6 + 1) if 4*a + 6*b == weight]
        order = len(monomials)
        q = sp.symbols("q")
        e4 = 1 + 240 * sum(sp.divisor_sigma(i, 3) * q**i for i in range(1, order))
        e6 = 1 - 504 * sum(sp.divisor_sigma(i, 5) * q**i for i in range(1, order))
        target = [-sp.bernoulli(weight) / sp.factorial(weight)]
        target += [2 * sp.divisor_sigma(i, weight - 1) / sp.factorial(weight - 1)
                   for i in range(1, order)]
        columns = []
        for a, b in monomials:
            series = sp.Poly(sp.expand(e4**a * e6**b), q)
            columns.append([series.nth(i) for i in range(order)])
        coefficients = sp.Matrix(columns).T.inv() * sp.Matrix(target)
        return sum(coefficient * x**a * y**b
                   for coefficient, (a, b) in zip(coefficients, monomials))

    @lru_cache(None)
    def trace(self, state):
        if not state:
            return {0: sp.S.One}
        first, tail = state[0], state[1:]
        out = self.derivative(self.trace(tail)) if first == 2 else {}
        for weight in range(4, sum(tail) + first + 1, 2):
            if weight - 1 < first - 2:
                continue
            mode = weight - first
            if mode < 0:
                continue
            factor = (-1)**first * comb(weight - 1, first - 2)
            for term, coefficient in self.act(mode, tail).items():
                add_scaled(out, self.trace(term),
                           factor * coefficient * self.eisenstein(weight))
        return {jet: sp.expand(coefficient) for jet, coefficient in out.items()}

    def trace_sum(self, expression):
        out = {}
        for term, coefficient in expression.items():
            add_scaled(out, self.trace(term), coefficient)
        return {jet: sp.expand(coefficient) for jet, coefficient in out.items()}

    def odd_basis(self, weight):
        """Choose a complement to L[-1] V_[weight-1] by exact row reduction."""
        states = basis(weight)
        index = {state: i for i, state in enumerate(states)}
        columns = []
        for state in basis(weight - 1):
            vector = [0] * len(states)
            for term, coefficient in self.act(-1, state).items():
                vector[index[term]] = coefficient
            columns.append(vector)
        matrix = sp.Matrix(columns).T
        if not columns:
            return states
        # Pivot rows of the derivative image; the other coordinate basis
        # vectors complement that image.
        pivots = set(matrix.T.rref()[1])
        return tuple(state for i, state in enumerate(states) if i not in pivots)


def check():
    vir = Virasoro(24)
    for weight in range(10):
        for state in basis(weight):
            for mode in range(-2, 5):
                assert vir.vertex((2,), mode + 1, state) == vir.act(mode, state)
            translated = vir.act(-1, state)
            assert vir.trace_sum(translated) == {}
    x, y = vir.x, vir.y
    assert vir.trace((2,)) == {1: 1}
    assert vir.trace((2, 2)) == {2: 1, 0: x / 60}
    assert vir.trace((3, 3)) == {1: -x / 60, 0: y / 126}
    a9 = vir.product({(2, 2): 1}, 0, {(3, 3): 1})
    assert a9
    assert vir.trace_sum(a9) == {}
    print("Mode, translation, and low Ward identity checks passed.", flush=True)
    for weight in range(9, 20, 2):
        print(weight, "odd quotient dimension", len(vir.odd_basis(weight)), flush=True)
    return vir


def trace_vector(vir, trace, weight):
    slots = trace_slots(weight)
    return sp.Matrix([
        sp.Poly(trace.get(jet, 0), vir.x, vir.y).coeff_monomial(vir.x**a * vir.y**b)
        for jet, a, b in slots
    ])


def trace_slots(weight):
    return [(jet, a, b) for jet in range(weight // 2 + 1)
            for a in range(weight // 4 + 1) for b in range(weight // 6 + 1)
            if 2*jet + 4*a + 6*b == weight]


def probe(charge=24):
    vir = Virasoro(charge)
    a13 = vir.product({(2, 2): 1}, 0, {(5, 5): 1})
    contraction = vir.product(a13, 1, a13)
    print("A13 state terms", len(contraction), flush=True)
    target_trace = vir.derivative(vir.trace_sum(contraction))
    target = trace_vector(vir, target_trace, 26)
    print("Target rows", target.rows, "nonzero", sum(bool(x) for x in target), flush=True)
    columns, labels = [], []
    for p in range(9, 20, 2):
        for q in range(p, 20, 2):
            gap = 28-p-q
            monomials = [(i, j) for i in range(4) for j in range(3)
                         if 4*i+6*j == gap]
            if not monomials:
                continue
            for aa in vir.odd_basis(p):
                for bb in vir.odd_basis(q):
                    if p == q and aa > bb:
                        continue
                    trace = vir.trace_sum(vir.vertex(aa, 1, bb))
                    for i, j in monomials:
                        vector = trace_vector(
                            vir, {k: v*vir.x**i*vir.y**j for k, v in trace.items()}, 26)
                        trial = sp.Matrix.hstack(*columns, vector) if columns else vector
                        if trial.rank() > len(columns):
                            columns.append(vector)
                            labels.append((aa, bb, i, j))
                            print("rank", len(columns), "added", labels[-1], flush=True)
                            if sp.Matrix.hstack(*columns, target).rank() == len(columns):
                                solution = sp.Matrix.hstack(*columns).gauss_jordan_solve(target)[0]
                                print("TARGET IN SPAN", charge, flush=True)
                                for label, coefficient in zip(labels, solution):
                                    if coefficient:
                                        print(label, coefficient, flush=True)
                                return True
            print("completed pair", p, q, "rank", len(columns), flush=True)
    print("TARGET OUTSIDE SPAN", charge, "rank", len(columns),
          "augmented", sp.Matrix.hstack(*columns, target).rank(), flush=True)
    import pickle
    from pathlib import Path
    destination = Path("/tmp") / f"lin-pei-virasoro-contraction-{charge}.pickle"
    destination.write_bytes(pickle.dumps((columns, labels, target, trace_slots(26))))
    for relation in sp.Matrix.hstack(*columns).T.nullspace():
        obstruction = (relation.T * target)[0]
        if obstruction:
            print("OBSTRUCTION", obstruction, flush=True)
            print([(slot, coefficient) for slot, coefficient in
                   zip(trace_slots(26), relation) if coefficient], flush=True)
    return False


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        probe(int(sys.argv[1]))
    else:
        check()
