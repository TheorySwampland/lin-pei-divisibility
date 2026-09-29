"""Actual maximal singular c72 extension with an exceptional pattern count of 594.

Run with uv run .../balanced_ground_example.py.
"""
from itertools import combinations
from ground_count_exact import residual_witt_basis, q_residual, span


def multiply(u, v):
    result = 0
    while v:
        if v & 1:
            result ^= u
        v >>= 1
        u <<= 1
        if u & 8:
            u ^= 11  # x^3+x+1
    return result


def trace(v):
    square = multiply(v, v)
    result = v ^ square ^ multiply(square, square)
    assert result in (0, 1)
    return result


def q16(v):
    z, p, xy = v & 16383, (v >> 14) & 3, (v >> 16) & 3
    return q_residual(z) ^ ((p & xy).bit_count() & 1)


def q_b(v):
    return q16(v) ^ q16(v >> 18) ^ q16(v >> 36)


def b_b(u, v):
    return q_b(u ^ v) ^ q_b(u) ^ q_b(v)


def independent(vectors):
    pivots = {}
    for value in vectors:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return list(pivots.values())


def hyperbolic_split(ambient, prescribed):
    prescribed = list(prescribed)
    pairs = []
    while prescribed:
        u = prescribed.pop(0)
        v = next(v for v in ambient if b_b(u, v))
        if q_b(v):
            v ^= u
        pairs.append((u, v))
        prescribed = [w ^ (u if b_b(w, v) else 0) for w in prescribed]
        ambient = independent(w ^ (u if b_b(w, v) else 0) ^ (v if b_b(w, u) else 0)
                              for w in ambient)
    return pairs, ambient


def residual_pairs(ambient):
    result = []
    while ambient:
        u = next((w for w in ambient if not q_b(w)), None)
        if u is None:
            u = next((x ^ y for x, y in combinations(ambient, 2) if not q_b(x ^ y)), None)
        if u is None:
            u = next(x ^ y ^ z for x, y, z in combinations(ambient, 3) if not q_b(x ^ y ^ z))
        pair, ambient = hyperbolic_split(ambient, [u])
        result += pair
    return result


def build_example():
    pairs = residual_witt_basis()[:3]

    def embed(u, v, a):
        result = 0
        for i, (e, f) in enumerate(pairs):
            if (u >> i) & 1:
                result ^= e
            if trace(multiply(multiply(a, 1 << i), v)):
                result ^= f
        assert q_residual(result) == trace(multiply(a, multiply(u, v)))
        return result

    def diagonal(u, v):
        return sum(embed(u, v, a) << (18 * i) for i, a in enumerate((1, 2, 3)))

    w = [diagonal(1 << i, 0) for i in range(3)]
    w += [diagonal(0, 1 << i) for i in range(3)]
    w += [1 << (18 * block + coordinate) for block in range(3) for coordinate in (16, 17)]
    assert len(independent(w)) == 12
    assert all(q_b(value) == 0 for value in span(w))

    _, residual = hyperbolic_split([1 << i for i in range(54)], w)
    quotient = residual_pairs(residual)
    assert len(quotient) == 15
    l_basis = [value << 30 for value in w]
    for i, (u, v) in enumerate(quotient):
        block, coordinate = divmod(i, 5)
        l_basis += [(1 << (10 * block + coordinate)) ^ (u << 30),
                    (1 << (10 * block + coordinate + 5)) ^ (v << 30)]

    def total_q(value):
        result = q_b(value >> 30)
        for block in range(3):
            local = (value >> (10 * block)) & 1023
            result ^= ((local & 31) & (local >> 5)).bit_count() & 1
        return result

    assert len(independent(l_basis)) == 42
    assert all(total_q(value) == 0 for value in l_basis)
    assert all(total_q(u ^ v) == 0 for u, v in combinations(l_basis, 2))
    assert len(independent(value & ((1 << 30) - 1) for value in l_basis)) == 30

    solutions = [(u, v) for u in range(8) for v in range(8)
                 if trace(multiply(u, v)) == trace(multiply(2, multiply(u, v))) == 0]
    count = sum(all(((value >> (18 * block + 16)) & 3) and q16(value >> (18 * block)) == 0
                    for block in range(3)) for value in span(w))
    assert len(solutions) == 22
    assert count == 27 * len(solutions) == 594
    return l_basis, count


if __name__ == '__main__':
    basis, count = build_example()
    print(f'PASS: explicit maximal singular L has rank {len(basis)} in dimension 84')
    print('PASS: L intersection with the three U16 factors has dimension 12')
    print(f'PASS: all-S16/all-vacuum-U8 pattern has exact count {count}, residue4={count % 4}')
