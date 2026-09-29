"""Finite checks supporting the full-character orthogonal stabilizer proof."""

from itertools import combinations, product

from transverse_plane_check import module_orbit, q16


def rank(values):
    basis = {}
    for value in values:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = value
                break
            value ^= basis[pivot]
    return len(basis)


def connected(values):
    values = set(values)
    seen = {next(iter(values))}
    todo = list(seen)
    while todo:
        value = todo.pop()
        fresh = {other for other in values - seen if value ^ other in values}
        seen |= fresh
        todo.extend(fresh)
    return seen == values


def qr(z):
    return ((z.bit_count() + 1) // 2) & 1


def br(z, w):
    return qr(z ^ w) ^ qr(z) ^ qr(w)


def radical(value, r, s, k):
    z = value & 16383
    p1, p2 = (value >> 14) & 1, (value >> 15) & 1
    x1, x2 = (value >> 16) & 1, (value >> 17) & 1
    p1 ^= br(z, r) ^ (qr(r) & x1) ^ (k & x2)
    p2 ^= br(z, s) ^ ((k ^ br(r, s)) & x1) ^ (qr(s) & x2)
    z ^= (r if x1 else 0) ^ (s if x2 else 0)
    return z | (p1 << 14) | (p2 << 15) | (x1 << 16) | (x2 << 17)


def transposition(value):
    return value ^ (3 if br(value & 16383, 3) else 0)


def span(basis):
    values = {0}
    for value in basis:
        values |= {other ^ value for other in list(values)}
    return frozenset(values)


def q6(value):
    return (((value & 3) & (value >> 2)).bit_count() ^
            (((value >> 4) & 1) * ((value >> 5) & 1))) & 1


def quotient_map(value, r, s, t, e):
    x, y = (value >> 2) & 1, (value >> 3) & 1
    u = ((value >> 4) ^ (value >> 5)) & 1
    return (value ^ (r*x ^ s*y ^ r*u) ^ ((s*x ^ t*y ^ t*u) << 1)
            ^ ((r*x ^ t*y ^ e*u) * 48))


def main():
    q8 = lambda v: ((v & 31) & (v >> 5)).bit_count() & 1
    b8 = {v for v in range(1024) if q8(v)}
    b16 = {v for v in range(1 << 16) if module_orbit(v) == 'integer-2'}
    assert (len(b8), rank(b8), connected(b8)) == (496, 10, True)
    assert (len(b16), rank(b16), connected(b16)) == (480, 16, True)
    print('PASS: the two minimal-weight addition graphs have sizes 496/480, are connected, and span dimensions 10/16')

    singular8 = [v for v in range(1, 1024) if not q8(v)]
    for value in range(1024):
        orthogonal = [v for v in singular8 if q8(v ^ value) == q8(value)]
        assert len(orthogonal) == (527 if value == 0 else 255 if q8(value) else 271)
        coefficient = [0, 0, 0]
        for neighbor in orthogonal:
            for label in [value, value ^ neighbor]:
                coefficient[0 if label == 0 else 2 if q8(label) else 1] += 1
        expected = [527, 527, 0] if value == 0 else [0, 0, 510] if q8(value) else [1, 541, 0]
        assert coefficient == expected
    print('PASS: all 1024 labels satisfy the exact U8 line-neighbor identity with coefficient 510')

    maps = [transposition,
            lambda v: radical(v, 1, 2, 0),
            lambda v: radical(v, 3, 5, 1),
            lambda v: radical(v, 0, 0, 1)]
    for transform in maps:
        for value in range(1 << 18):
            image = transform(value)
            assert q16(image) == q16(value)
            assert module_orbit(image) == module_orbit(value)
    assert rank(transposition(1 << i) ^ (1 << i) for i in range(18)) == 1
    print('PASS: residual transposition and three radical elements preserve q and actual module orbits on every local label')

    singular = [v for v in range(64) if not q6(v)]
    planes = {span(basis) for basis in combinations(singular[1:], 3)
              if len(span(basis)) == 8 and all(not q6(v) for v in span(basis))}
    p = span([1, 2])
    disjoint = [plane for plane in planes if plane & p == {0}]
    parameters = list(product(range(2), repeat=4))
    assert (len(planes), len(disjoint)) == (30, 16)
    for parameter in parameters:
        assert all(q6(quotient_map(v, *parameter)) == q6(v) for v in range(64))
        assert all(quotient_map(quotient_map(v, *parameter), *parameter) == v for v in range(64))
    assert len({frozenset(quotient_map(v, *parameter) for v in disjoint[0])
                for parameter in parameters}) == 16
    witness = lambda v: int(v & 12 == 0 and v not in p and q6(v) == 0)
    assert all(witness(quotient_map(v, *parameter)) == witness(v)
               for v in range(64) for parameter in parameters)
    assert all(sum(witness(v) for v in plane) == len(plane & p) for plane in planes)
    print('PASS: the order-16 quotient group is regular on the 16 P-disjoint planes; the invariant witness sums are 1, 2, 4')


if __name__ == '__main__':
    main()
