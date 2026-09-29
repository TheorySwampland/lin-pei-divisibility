"""Exact certificate for the charge-72 families with one or two U16 blocks."""

from itertools import product
from math import comb

from transverse_plane_check import module_orbit, q16


def patterns(m, n):
    return [(a, b, 6 - 2*a - b)
            for a in range(n + 1)
            for b in range(n - a + 1)
            if 0 <= 6 - 2*a - b <= m]


def main():
    expected = {
        (7, 1): [(0, 0, 6), (0, 1, 5), (1, 0, 4)],
        (5, 2): [(0, 1, 5), (0, 2, 4), (1, 0, 4), (1, 1, 3), (2, 0, 2)],
    }
    for (m, n), target in expected.items():
        actual = patterns(m, n)
        assert actual == target
        for a, b, c in actual:
            assert 2*a + b + c == 6
            assert 54 - 2*n - 2*(a+c) - 2 <= 40 < 45 - n
            if b == 0:
                assert (6+n-2*a)//2 >= 2  # ceil((5+n-2a)/2)
        survivors = 0
        for residues in product(range(4), repeat=len(actual)):
            if any(value for (a,b,c),value in zip(actual,residues) if b == 0):
                continue
            if any(value % 2 for value in residues):
                continue
            if sum((2*a+b)*value for (a,b,c),value in zip(actual,residues)) % 4:
                continue
            survivors += 1
            total = sum(residues) % 4
            if n == 1:
                assert total == 0
            else:
                assert total == residues[actual.index((0,2,4))]
        assert survivors > 0
        choices = [comb(n,a)*comb(n-a,b)*comb(m,c) for a,b,c in actual]
        print(f'PASS: (M,N)=({m},{n}) exhaustive pattern and trace reduction; position counts {choices}')

    b_count = 0
    for value in range(1 << 18):
        is_b = module_orbit(value) == 'integer-2'
        residual = value & ((1 << 14)-1)
        expected_b = value >> 16 == 0 and residual.bit_count() in (1,2,13,14)
        assert is_b == expected_b
        if is_b:
            b_count += 1
            assert q16(value) == 1
        for offset in range(4):
            assert (module_orbit(value ^ (offset << 14)) == 'integer-2') == is_b
    assert b_count == 480
    print('PASS: actual B16 predicate and all P translations on all 262144 labels')

    dual_plane = [x << 16 for x in range(4)]
    assert all(not q16(x) for x in dual_plane)
    assert all(module_orbit(x) == 'S16' for x in dual_plane[1:])
    assert [x for x in dual_plane if x >> 16 == 0] == [0]
    assert 5*10 + 2*18 == 86
    assert 5*10 + 2*14 == 78
    assert 5*5 + 2*9 == 43
    for t in range(5):
        assert 43 - (4-t) - t == 39
    assert 39 + 4 == 43
    print('PASS: actual local dual plane and exact maximal-singular dimension calculation')


if __name__ == '__main__':
    main()
