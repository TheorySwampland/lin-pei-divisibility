"""Exact checks for the uniform mixed range 1 <= N <= n+1."""

from fractions import Fraction
from itertools import product
from math import comb, prod

from module_orbit_fourier_check import F8, F16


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
    assert transform(F16, [1] * 8, 512) == [512 * x for x in delta]
    assert transform(F16, delta, 512) == [Fraction(1, 512)] * 8
    assert transform(F16, b, 512) == [Fraction(x, 16) for x in h]
    assert transform(F16, v, 512) == [-x for x in v]
    assert transform(F16, j, 512) == [Fraction(512 * x + s, 2)
                                     for x, s in zip(delta, signs)]
    assert all((x - y - z) % 4 == 0 for x, y, z in zip(sout, j, v))
    assert all((v[i] + j[i]) % 4 == 0 for i in range(6))
    assert all(value % 8 == 0 for value, sign in zip(v, signs) if sign == -1)
    assert transform(F8, [1, 0, 0], 32) == [Fraction(1, 32)] * 3
    assert transform(F8, [0, 0, 1], 32) == [Fraction(x, 2) for x in (31, -1, 1)]
    for local_values in (
        [32 * int(r in (1, 2, 13, 14)) for r in range(15)],
        [2 * (((r + 1) // 2) ** 2 - 8 * ((r + 1) // 2) + 15)
         for r in range(15)],
        [2 * (-1) ** ((r + 1) // 2)
         * (((r + 1) // 2) ** 2 - 8 * ((r + 1) // 2) + 15)
         for r in range(15)],
    ):
        coefficients = [sum((-1) ** (degree - r) * comb(degree, r) * local_values[r]
                            for r in range(degree + 1)) for degree in range(15)]
        assert all(valuation(value) >= (degree + 1) // 2
                   for degree, value in enumerate(coefficients))
    print("PASS: exact local Fourier identities and complete 32B, 2h, 2v filtration certificates")

    profiles = 0
    # The B8 and B16 factors have even combined quadratic charge.
    for v_count in range(6):
        for j_count in range(1, 6):
            for charge in product((0, 1), repeat=v_count + j_count):
                if sum(charge) % 2:
                    continue
                v_weight = prod(-1 if q == 0 else -8 for q in charge[:v_count])
                j_weight = prod(1 - q for q in charge[v_count:])
                reduced_j_weight = prod(1 - q for q in charge[v_count + 1:])
                assert v_weight * (j_weight - reduced_j_weight) % 4 == 0
                profiles += 1
    for v_count in range(1, 12):
        for charge in product((0, 1), repeat=v_count):
            if sum(charge) % 2:
                continue
            original = prod(-1 if q == 0 else -8 for q in charge)
            reduced = -prod(-1 if q == 0 else -8 for q in charge[1:])
            assert (original - reduced) % 4 == 0
            profiles += 1
    print(f"PASS: pointwise J and v removal on {profiles} even quadratic-charge profiles")

    patterns = 0
    h_terms = 0
    boundary_patterns = 0
    for n in range(1, 25):
        for block_count in range(1, min(n + 1, 3 * n // 2) + 1):
            charge_eight_count = 3 * n - 2 * block_count
            sigma = (n - block_count + 1) // 2
            for a in range(block_count + 1):
                for b_count in range(block_count - a + 1):
                    c = 2 * n - 2 * a - b_count
                    if not 0 <= c <= charge_eight_count:
                        continue
                    p = block_count - a - b_count
                    patterns += 1
                    boundary_patterns += block_count >= n
                    assert charge_eight_count - c == n - block_count + a - p
                    for k in range(1, a + 1):
                        exponent = 5 * (charge_eight_count - c) + c + 9 * p + 4 * b_count + k - 10
                        assert exponent == 7 * n - 2 * block_count + p + k - 10
                        support = 15 * n - block_count - 18 - 2 * (block_count - p - k)
                        loss = block_count - p - k
                        bound = (support + 1) // 2 - loss - exponent
                        assert bound == sigma + p + k + 1 >= 2
                        h_terms += 1
                    if p:
                        support = (15 * n - block_count - 18 * p
                                   - 2 * (block_count - p)
                                   - 10 * (charge_eight_count - c))
                        assert support == 5 * n + 7 * block_count - 10 * a - 6 * p
                        loss = 5 * b_count + c + max(0, a - 1)
                        bound = (support + 1) // 2 - loss
                        if a:
                            assert loss == 2 * n + 4 * block_count - 5 * a - 4 * p - 1
                            assert bound == sigma + p + 1 >= 2
                        else:
                            assert n - block_count >= p >= 1
                            assert bound == sigma + p >= 2
    print(f"PASS: {patterns} feasible patterns, {h_terms} nonempty J terms, and {boundary_patterns} boundary patterns through n=24")

    for block_count in (*range(1, 7), 8):
        for n in range(1, 101, 2):
            if 3 * n >= 2 * block_count:
                assert block_count <= n + 1
    assert 7 > 5 + 1 and 3 * 5 - 2 * 7 == 1
    print("PASS: all-charge target coverage for N<=6 and N=8; first open odd presentation (5,1,7)")


if __name__ == "__main__":
    main()
