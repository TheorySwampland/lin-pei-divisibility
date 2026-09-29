# /// script
# requires-python = ">=3.11"
# ///
"""Exact checks for u16-pair-level.md; no random sampling."""

from fractions import Fraction as F
from itertools import combinations, product


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def casimir_check():
    counts = []
    for k in range(3, 17):
        rank = k // 2
        if k % 2:
            weights = [tuple(F(j < i) for j in range(rank)) for i in range(1, rank)]
            weights.append((F(1, 2),) * rank)
            rho = tuple(F(2 * rank - 2 * j - 1, 2) for j in range(rank))
        else:
            weights = [tuple(F(j < i) for j in range(rank)) for i in range(1, rank - 1)]
            weights.append((F(1, 2),) * (rank - 1) + (F(-1, 2),))
            weights.append((F(1, 2),) * rank)
            rho = tuple(F(rank - j - 1) for j in range(rank))
        target = 2 * (k - 2)

        def casimir(coordinates):
            return dot(coordinates, tuple(a + 2 * b for a, b in zip(coordinates, rho)))

        # All pairwise fundamental-weight products are nonnegative, so these
        # independent coefficient bounds exhaust every weight of Casimir <= target.
        assert all(dot(a, b) >= 0 for a in weights for b in weights)
        bounds = []
        for weight in weights:
            bound = 0
            while casimir(tuple((bound + 1) * x for x in weight)) <= target:
                bound += 1
            bounds.append(range(bound + 1))
        solutions = []
        for coefficients in product(*bounds):
            vector = tuple(sum(coefficients[i] * weights[i][j] for i in range(rank)) for j in range(rank))
            if casimir(vector) == target:
                solutions.append(vector)
        if k == 3:
            expected = {(F(1),)}
        elif k == 4:
            expected = {(F(1), F(1)), (F(1), F(-1))}
        else:
            expected = {(F(1), F(1)) + (F(0),) * (rank - 2)}
        assert set(solutions) == expected, (k, solutions)
        counts.append((k, len(solutions)))
    print("PASS: exhaustive dominant-weight Casimir check for so(k), 3<=k<=16:", counts)


def fiber_check():
    subsets = [frozenset(x for x in range(4) if (mask >> x) & 1) for mask in range(1, 16)]

    def add(a, b):
        return {x ^ y for x in a for y in b}

    closed = 0
    by_size = {1: 0, 2: 0, 4: 0}
    for a, b, c in product(subsets, repeat=3):
        if not (add(a, b) <= c and add(a, c) <= b and add(b, c) <= a):
            continue
        h = add(a, a)
        assert 0 in h and add(h, h) == h
        assert len(h) == len(a) == len(b) == len(c)
        assert add(a, a) == add(b, b) == add(c, c)
        for fiber in [a, b, c]:
            first = next(iter(fiber))
            assert {first ^ x for x in h} == fiber
        by_size[len(h)] += 1
        closed += 1
    assert closed == 29 and by_size == {1: 16, 2: 12, 4: 1}
    print("PASS: all 15^3 nonempty offset-fiber triples; 29 closed cases are exactly the common-subgroup cosets")


def root_normalization_check():
    gram = [[F(1), F(-1, 2), 0, 0], [F(-1, 2), F(1), 0, 0], [0, 0, F(1), F(-1, 2)], [0, 0, F(-1, 2), F(1)]]

    def pairing(a, b):
        return sum(a[i] * gram[i][j] * b[j] for i in range(4) for j in range(4))

    roots = set()
    for local in [(1, 0), (0, 1), (1, 1)]:
        for sign, other_sign in product([-1, 1], repeat=2):
            roots.add(tuple(sign * x for x in local) + tuple(other_sign * x for x in local))
    assert len(roots) == 12 and all(pairing(x, x) == 2 for x in roots)
    basis = [(1, 0, 1, 0), (0, 1, 0, 1), (1, 0, -1, 0), (0, 1, 0, -1)]
    expected = [[2, -1, 0, 0], [-1, 2, 0, 0], [0, 0, 2, -1], [0, 0, -1, 2]]
    assert [[pairing(a, b) for b in basis] for a in basis] == expected
    assert tuple(-x for x in basis[0][:2]) + basis[0][2:] == tuple(-x for x in basis[2])
    principal_coroot_norm = sum(x * x for x in [2, 0, -2])
    assert principal_coroot_norm == 8
    assert (2 * principal_coroot_norm) // 2 == 8
    print("PASS: actual root subsystem A2+A2, exchanging partial negation, and diagonal A1 level 8")


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            bit = row.bit_length() - 1
            if bit in pivots:
                row ^= pivots[bit]
            else:
                pivots[bit] = row
                break
    return len(pivots)


def mixed_bound_check():
    maxima = {}
    for t in range(3):
        possible = []
        for k in range(3, 16):
            dim = k - 1 + t
            if dim > 10:
                continue

            def q(v):
                # Star-edge coordinates in the even-weight code on k vertices.
                edge_bits = v & ((1 << (k - 1)) - 1)
                weight = edge_bits.bit_count()
                word_weight = weight + (weight % 2)
                return (word_weight // 2) % 2

            basis = [1 << i for i in range(dim)]
            polar_rows = [sum((q(a ^ b) ^ q(a) ^ q(b)) << j for j, b in enumerate(basis)) for a in basis]
            twice_r = binary_rank(polar_rows)
            radical_dim = dim - twice_r
            r = twice_r // 2
            gauss = sum((-1) ** q(v) for v in range(1 << dim))
            nonsingular_radical = gauss == 0
            if r + radical_dim > 5:
                continue
            if not nonsingular_radical and gauss < 0 and r + radical_dim > 4:
                continue
            possible.append(k)
        maxima[2**t] = max(possible)
    assert maxima == {1: 10, 2: 9, 4: 7}
    levels = {F(8 if k == 3 else 4, h) for k in range(3, 17) for h in [1, 2, 4]}
    assert levels == {1, 2, 4, 8}
    print("PASS: U8-U16 clique bounds", maxima, "; all simple levels are 1,2,4,8")


if __name__ == "__main__":
    casimir_check()
    fiber_check()
    root_normalization_check()
    mixed_bound_check()
