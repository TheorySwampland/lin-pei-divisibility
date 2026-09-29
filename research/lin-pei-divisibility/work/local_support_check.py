"""Exact checks for the local-support divisibility theorem.

Run with uv run research/lin-pei-divisibility/work/local_support_check.py.
"""
from itertools import combinations

from transverse_plane_check import module_orbit, plane, q16, q4, shear4


def eichler4(value):
    # e = x1 and p0 = p2, with coordinates (p1,p2,x1,x2).
    return value ^ ((value & 1) << 1) ^ (((value >> 3) & 1) << 2)


def eichler16(value):
    # e = x1 and p0 = p2, after the fourteen residual coordinates.
    return value ^ (((value >> 14) & 1) << 15) ^ (((value >> 17) & 1) << 16)


def check_shear():
    p = plane(1, 2)
    x = plane(4, 8)
    tx = {shear4(value) for value in x}
    y0, y1, y2 = plane(2, 4), plane(1, 8), plane(3, 12)
    assert {eichler4(value) for value in p} == p
    assert {eichler4(value) for value in x} == x
    assert {eichler4(value) for value in tx} == tx
    assert {eichler4(value) for value in y0} == y0
    assert {eichler4(value) for value in y1} == y2
    assert {eichler4(value) for value in y2} == y1
    for value in range(16):
        assert q4(eichler4(value)) == q4(value)
    for value in range(1 << 18):
        transformed = eichler16(value)
        assert eichler16(transformed) == value
        assert q16(transformed) == q16(value)
        assert module_orbit(transformed) == module_orbit(value)
        if not value >> 16:
            assert (transformed & 16383) == (value & 16383)
            # E intersect e-perp: x=0 and p1=0.
            if not ((value >> 14) & 1):
                assert transformed == value
    print('PASS: S-line shear preserves all 262144 module orbits and exchanges exactly two neighbors')


def check_lattice_pair():
    checked = 0
    for weight in (4, 8):
        for support in combinations(range(16), weight):
            support = set(support)
            inside = next(i for i in support if i != 0)
            outside = next(j for j in range(1, 16) if j not in support)
            for delta in (0, 1):
                # lambda = sum(d_i alpha_i)/2 and (alpha_i,alpha_j)=2 delta_ij.
                doubled = [int(i in support) - 2 * delta * int(i == 0) for i in range(16)]
                assert sum(doubled) % 2 == 0  # 2 lambda belongs to L0.
                assert sum(a * a for a in doubled) % 4 == 0  # lambda has even norm.
                assert doubled[inside] + doubled[outside] == 1
                # Pairing with the half-all-one generator of L0 is integral.
                assert sum(doubled) % 2 == 0
                checked += 1
    print(f'PASS: even overlattice and current pairing one for all {checked} weight-four/eight offset representatives')


if __name__ == '__main__':
    check_shear()
    check_lattice_pair()
