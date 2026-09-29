"""Exact binary-code checks for the rigid framed-VOA example.

Run with ``uv run python frame_rigidity_check.py``. No external package is used.
"""

from collections import Counter
from itertools import combinations


def span(rows):
    words = {0}
    for row in rows:
        words |= {word ^ row for word in list(words)}
    return words


def doubled(word, length):
    return sum(3 << (2 * j) for j in range(length) if word >> j & 1)


def second_copy(word, length):
    return sum(2 << (2 * j) for j in range(length) if word >> j & 1)


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            top = row.bit_length() - 1
            if top in pivots:
                row ^= pivots[top]
            else:
                pivots[top] = row
                break
    return len(pivots)


def main():
    # Extend the binary cyclic [23,12,7] construction by its parity coordinate.
    polynomial = sum(1 << j for j in (0, 1, 5, 6, 7, 9, 11))
    rows = [polynomial << j for j in range(12)]
    rows = [word | ((word.bit_count() & 1) << 23) for word in rows]
    golay = span(rows)
    assert rank(rows) == 12
    assert all((x & y).bit_count() % 2 == 0 for x in rows for y in rows)
    weights = Counter(word.bit_count() for word in golay)
    assert weights == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}

    alternate = sum(1 << (2 * j) for j in range(24))
    support_rows = [doubled(row, 24) for row in rows] + [alternate]
    support_code = span(support_rows)
    assert len(support_code) == 8192
    assert all(word.bit_count() % 8 == 0 for word in support_code)
    assert min(word.bit_count() for word in support_code if word) == 16
    assert (1 << 48) - 1 in support_code
    code_rows = [doubled(1 | (1 << j), 24) for j in range(1, 24)]
    code_rows += [second_copy(row, 24) for row in rows]
    assert rank(code_rows) == 35
    assert all((x & y).bit_count() % 2 == 0 for x in code_rows for y in support_rows)

    octad = next(word for word in golay if word.bit_count() == 8)
    sites = [j for j in range(24) if octad >> j & 1]
    assert {word for word in golay if word & ~octad == 0} == {0, octad}
    restricted_golay = {
        sum(((word >> j) & 1) << k for k, j in enumerate(sites))
        for word in golay
    }
    assert restricted_golay == {word for word in range(256) if word.bit_count() % 2 == 0}
    local_code = span(
        [doubled(1 | (1 << j), 8) for j in range(1, 8)]
        + [sum(1 << (2 * j) for j in range(8))]
    )
    assert len(local_code) == 256
    assert all(word.bit_count() % 4 == 0 for word in local_code)
    tetrads = [word for word in local_code if word.bit_count() == 4]
    assert len(tetrads) == 28
    max_local_tetrads = max(
        sum(word & ~support == 0 for word in tetrads)
        for support in (sum(1 << j for j in sites8) for sites8 in combinations(range(16), 8))
    )
    assert max_local_tetrads == 6
    local_projection = {
        sum(((word >> (2 * j + offset)) & 1) << (2 * k + offset)
            for k, j in enumerate(sites) for offset in (0, 1))
        for word in support_code
    }
    assert local_projection == local_code
    print(f"Golay verified: {dict(sorted(weights.items()))}")
    print("Actual-realization input verified: length48, dimD13, dimC35, minimum support weight16.")
    print("Doubled octad restriction verified: d16+, rank8, multiplicity1; no octad contains14 tetrads.")


if __name__ == "__main__":
    main()
