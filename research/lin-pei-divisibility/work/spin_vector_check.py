"""Exact checks for the single-spin-vector obstruction and Moonshine count.

Run with ``uv run python spin_vector_check.py``. No external package is used.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import isqrt


def span(rows):
    words = {0}
    for row in rows:
        words |= {word ^ row for word in list(words)}
    return words


def main():
    # Equation (6): its right-hand ratio never reaches (8 + k)^2 >= 64.
    ratios = [Fraction(343 * j * j, 512 - j * j) for j in range(1, 9)]
    assert max(ratios) == 49 < 64

    # Equation (7) has only the two displayed nonnegative integral solutions.
    solutions = []
    for j in range(13):
        value = Fraction(218 * j * j - 16928, 128 - j * j)
        if value < 0 or value.denominator != 1:
            continue
        discriminant = 23**2 + 4 * value.numerator
        root = isqrt(discriminant)
        if root * root == discriminant and root >= 23 and (root - 23) % 2 == 0:
            solutions.append((j, (root - 23) // 2))
    assert solutions == [(10, 6), (11, 27)]

    polynomial = sum(1 << j for j in (0, 1, 5, 6, 7, 9, 11))
    rows = [polynomial << j for j in range(12)]
    rows = [word | ((word.bit_count() & 1) << 23) for word in rows]
    golay = span(rows)
    assert Counter(word.bit_count() for word in golay) == {
        0: 1, 8: 759, 12: 2576, 16: 759, 24: 1
    }
    octad = next(word for word in golay if word.bit_count() == 8)
    outside = [j for j in range(24) if not (octad >> j & 1)]
    projected = {
        sum(((word >> j) & 1) << k for k, j in enumerate(outside))
        for word in golay
    }
    assert len(projected) == 2**11
    assert all(word.bit_count() % 2 == 0 for word in projected)
    assert min(word.bit_count() for word in projected if word) == 4

    # The 120 outside pairs represent all 15 nonzero even cosets, eight each.
    pair_cosets = Counter(
        min(((1 << i) | (1 << j)) ^ word for word in projected)
        for i, j in combinations(range(16), 2)
    )
    assert len(pair_cosets) == 15
    assert 0 not in pair_cosets
    assert set(pair_cosets.values()) == {8}
    assert all(count * 4 == 32 for count in pair_cosets.values())
    print("16-spin equation has no complex solution to the necessary conditions.")
    print(f"24-spin algebraic candidates: {solutions}; their Ising spectra are excluded analytically.")
    print("Golay puncturing: 15 nonzero even cosets, 8 pairs each, 32 outside labels each.")


if __name__ == "__main__":
    main()
