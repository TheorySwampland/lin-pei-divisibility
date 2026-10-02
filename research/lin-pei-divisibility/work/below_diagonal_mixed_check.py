"""Exact local and parameter checks for mixed extensions with 1 <= N < n."""

from fractions import Fraction
from math import comb

from module_orbit_fourier_check import F8, F16, ORDER16
from transverse_plane_check import module_orbit


def transform(matrix, values, normalization):
    return [sum(Fraction(x, normalization) * y for x, y in zip(row, values))
            for row in matrix]


def valuation(value):
    return (abs(value) & -abs(value)).bit_length() - 1 if value else 100


def main():
    signs = [1, 1, -1, 1, -1, 1, 1, -1]
    delta = [1] + [0] * 7
    b = [0, 0, 1, 0, 0, 0, 0, 0]
    h = [15, 15, 8, 3, 0, -1, 0, 0]
    v = [s * x for s, x in zip(signs, h)]
    j = [(1 + s) // 2 for s in signs]
    sout = [0, 0, 0, 0, 0, 0, 1, 0]
    assert v == [x - 16 * y for x, y in zip(h, b)]
    assert transform(F16, b, 512) == [Fraction(x, 16) for x in h]
    assert transform(F16, h, 512) == [16 * x for x in b]
    assert transform(F16, v, 512) == [-x for x in v]
    assert transform(F16, j, 512) == [Fraction(512 * x + s, 2)
                                                 for x, s in zip(delta, signs)]
    assert all((s - x - y) % 4 == 0 for s, x, y in zip(sout, j, v))
    assert transform(F8, [1, 0, 0], 32) == [Fraction(1, 32)] * 3
    assert transform(F8, [0, 0, 1], 32) == [Fraction(x, 2) for x in (31, -1, 1)]
    print("PASS: exact normalized Fourier eigenfunction and singular-indicator congruence")

    values = []
    for r in range(15):
        half_weight = (r + 1) // 2
        h_value = half_weight ** 2 - 8 * half_weight + 15
        values.append(2 * (-1) ** half_weight * h_value)
    coefficients = [sum((-1) ** (degree - r) * comb(degree, r) * values[r]
                        for r in range(degree + 1)) for degree in range(15)]
    assert all(valuation(value) >= (degree + 1) // 2
               for degree, value in enumerate(coefficients))
    assert all(values[r] == sum(comb(r, degree) * coefficients[degree]
                               for degree in range(r + 1)) for r in range(15))
    by_orbit = {name: (b[i], v[i]) for i, name in enumerate(ORDER16)}
    for label in range(1 << 18):
        weights = by_orbit[module_orbit(label)]
        assert label >> 16 == 0 or weights == (0, 0)
        for plane in (1 << 14, 1 << 15):
            assert by_orbit[module_orbit(label ^ plane)] == weights
    print("PASS: filtration certificate and plane invariance on all 262144 actual local labels")

    checked = 0
    for n in range(2, 25):
        for block_count in range(1, n):
            charge_eight_count = 3 * n - 2 * block_count
            for a in range(block_count + 1):
                for b_count in range(block_count - a + 1):
                    c = 2 * n - 2 * a - b_count
                    if not 0 <= c <= charge_eight_count:
                        continue
                    checked += 1
                    vacuum_count = block_count - a - b_count
                    pattern_bound = (n + block_count - 2 * a - 2 * b_count + 1) // 2
                    if vacuum_count:
                        assert pattern_bound >= 2
                        continue
                    for k in range(1, a + 1):
                        denominator = 5 * (charge_eight_count - c) + c + 4 * b_count + k
                        assert denominator == 7 * n - 2 * block_count + k
                        for u in range(k + 1):
                            support_bound = 15 * n - 3 * block_count + 2 * k - 18 * u
                            lower = 9 * u + (support_bound + 1) // 2 - (block_count - k) - denominator
                            assert lower == (n - block_count + 1) // 2 + k
                            assert lower >= 2
    residual = {(a, 5 - a, 14 - 2 * a - (5 - a))
                for a in range(6) if (5 - a) in (2, 4)}
    assert residual == {(1, 4, 8), (3, 2, 6)}
    print(f"PASS: {checked} feasible pattern indices through n=24; exact denominator and valuation identities")


if __name__ == "__main__":
    main()
