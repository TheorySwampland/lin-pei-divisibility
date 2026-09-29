"""Exact finite checks for the transverse singular-plane character identity.

Run with uv run .../transverse_plane_check.py.
"""
from itertools import combinations


def plane(u, v):
    return {0, u, v, u ^ v}


def q4(value):
    return ((value & 3) & (value >> 2)).bit_count() & 1


def shear4(value):
    x = value >> 2
    return value ^ ((x & 1) << 1) ^ ((x >> 1) & 1)


def q16(value):
    z = value & 16383
    p = (value >> 14) & 3
    x = value >> 16
    return (((z.bit_count() + 1) // 2) & 1) ^ ((p & x).bit_count() & 1)


def shear16(value):
    x = value >> 16
    return value ^ ((((x & 1) << 1) ^ ((x >> 1) & 1)) << 14)


def module_orbit(value):
    if value >> 16:
        return 'outside-nonsingular' if q16(value) else 'S16'
    z = value & 16383
    if not z:
        return 'vacuum' if not value else 'P-nonzero'
    word_weight = z.bit_count() + (z.bit_count() & 1)
    return f'integer-{min(word_weight, 16 - word_weight)}'


def main():
    p = plane(1, 2)
    x = plane(4, 8)
    x_prime = {shear4(value) for value in x}
    y = [plane(1, 8), plane(2, 4), plane(3, 12)]
    all_planes = [p, x, x_prime] + y
    assert len({tuple(sorted(values)) for values in all_planes}) == 6
    assert all(not q4(value) for values in all_planes for value in values)
    assert all(left & right == {0} for left, right in combinations([p, x, x_prime], 2))
    for value in range(16):
        assert sum(value in values for values in [p, x, x_prime]) == sum(value in values for values in y)
    assert all(len(values & p) == len(values & x) == 2 for values in y)

    for value in range(1 << 18):
        transformed = shear16(value)
        assert shear16(transformed) == value
        assert q16(transformed) == q16(value)
        assert module_orbit(transformed) == module_orbit(value)
        if not value >> 16:
            assert transformed == value
    print('PASS: six singular planes and pointwise integer incidence identity')
    print('PASS: shear fixes E and preserves quadratic form and module orbit on all 262144 labels')


if __name__ == '__main__':
    main()
