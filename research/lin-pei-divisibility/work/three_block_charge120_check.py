"""Exact local and arithmetic certificates for the three-U16 charge-120 proof."""

from fractions import Fraction as F
from itertools import product
from math import comb

from module_orbit_fourier_check import F8, F16, ORDER16
from transverse_plane_check import module_orbit, q16


def transform(matrix, vector, denominator):
    return [sum(F(x * y, denominator) for x, y in zip(row, vector))
            for row in matrix]


def valuation(x):
    return (abs(x) & -abs(x)).bit_length() - 1


def main():
    delta8, b8, q8 = [1, 0, 0], [0, 0, 1], [1, 1, -1]
    delta16, b16 = [1] + [0] * 7, [0, 0, 1, 0, 0, 0, 0, 0]
    h = [15, 15, 8, 3, 0, -1, 0, 0]
    H = [32 * x - y for x, y in zip(delta8, q8)]
    sd8 = transform(F8, delta8, 32)
    sb8 = transform(F8, b8, 32)
    sd16 = transform(F16, delta16, 512)
    sb16 = transform(F16, b16, 512)
    su16 = transform(F16, [1] * 8, 512)
    assert sd8 == [F(1, 32)] * 3
    assert sb8 == [F(x, 2) for x in H]
    assert sd16 == [F(1, 512)] * 8
    assert sb16 == [F(x, 16) for x in h]
    assert su16 == [512 * x for x in delta16]

    values = [2 * (((r + 1) // 2) ** 2 - 8 * ((r + 1) // 2) + 15)
              for r in range(15)]
    diffs = [sum((-1) ** (d-r) * comb(d, r) * values[r]
                 for r in range(d+1)) for d in range(15)]
    assert diffs == [30, -14, 14, -24, 44, -80, 144, -256,
                     448, -768, 1280, -2048, 3072, -4096, 4096]
    assert all(valuation(x) >= (d+1)//2 for d, x in enumerate(diffs))
    assert all(5 >= (d+1)//2 for d in range(11))
    print("PASS: exact Fourier transforms and full local filtration certificates")

    cases = 0
    for n in range(1, 33):
        for N in range(3*n//2 + 1):
            M = 3*n - 2*N
            for b in range(N+1):
                c = 2*n-b
                if not 0 <= c <= M:
                    continue
                denominator = 5*(M-c) + c + 9*(N-b) + 4*b
                assert denominator == 7*n-N-b
                dimension = 15*n-N-2*b
                result = (dimension+1)//2 - b - denominator
                assert result == (n+N-2*b+1)//2
                cases += 1
    assert (5+3-4+1)//2 == 2
    print(f"PASS: Fourier normalization and general exponent identity in {cases} feasible parameter cases")

    patterns = [(a, b, 10-2*a-b) for a in range(4) for b in range(4-a)
                if 0 <= 10-2*a-b <= 9]
    assert patterns == [(0, 1, 9), (0, 2, 8), (0, 3, 7),
                        (1, 0, 8), (1, 1, 7), (1, 2, 6),
                        (2, 0, 6), (2, 1, 5), (3, 0, 4)]
    checked = 0
    for residues in product((0, 2), repeat=len(patterns)):
        if any(value and (b == 0 or (a, b, c) == (0, 2, 8))
               for (a, b, c), value in zip(patterns, residues)):
            continue
        if sum((b+2*a)*value for (a, b, c), value in zip(patterns, residues)) % 4:
            continue
        assert sum(value for (_, b, _), value in zip(patterns, residues)
                   if b % 2) % 4 == 0
        assert sum(residues) % 4 == residues[patterns.index((1, 2, 6))]
        checked += 1
    assert checked
    print("PASS: complete charge-120 pattern list and all admissible residue reductions")

    tested = 0
    for count0 in range(7):
        for count1 in range(7-count0):
            counts = [count0, count1, 6-count0-count1]
            b_transform = F(1)
            H_product = 1
            for i, power in enumerate(counts):
                b_transform *= sb8[i] ** power
                H_product *= H[i] ** power
            for j, k, ell in product(range(8), repeat=3):
                direct = 2**20 * sd8[0]**3 * b_transform * sb16[j] * su16[k] * sb16[ell]
                expected = H_product * h[j] * delta16[k] * h[ell]
                assert direct == expected
                tested += 1
    assert 72-18-2-2 == 50
    assert 50//2-2-20 == 3
    print(f"PASS: unrestricted marginal Fourier identity in {tested} orbit combinations and its eight-divisibility")

    b_by_orbit = dict(zip(ORDER16, b16))
    for x in range(1 << 18):
        es = int(x >> 16 == 0 and not q16(x))
        outside_singular = int(x >> 16 != 0 and not q16(x))
        assert es + outside_singular == int(not q16(x))
        if b_by_orbit[module_orbit(x)]:
            assert x >> 16 == 0
        for p in (1 << 14, 1 << 15):
            shifted_es = int((x ^ p) >> 16 == 0 and not q16(x ^ p))
            assert shifted_es == es
            assert b_by_orbit[module_orbit(x ^ p)] == b_by_orbit[module_orbit(x)]
    assert 9*10 + 3*18 == 144
    assert 9*10 + 3*14 == 132
    assert 72-6 == 132//2 == 66
    print("PASS: exact singular partition and P-invariant predicates on all 262144 local labels")


if __name__ == "__main__":
    main()
