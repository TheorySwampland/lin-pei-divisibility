"""Verify the finite code data for an actual odd triangle-sector difference.

Run with ``uv run python code_triangle_sector_counterexample_check.py``.
The actual VOA extension and tensor argument are proved in the companion note.
"""

from collections import Counter


def span(rows):
    words = {0}
    for row in rows:
        words |= {word ^ row for word in tuple(words)}
    return words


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


def double(word):
    return sum(3 << (2 * index) for index in range(24) if word >> index & 1)


def main():
    generator = sum(1 << index for index in (0, 1, 5, 6, 7, 9, 11))
    rows = [generator << index for index in range(12)]
    rows = [word | ((word.bit_count() & 1) << 23) for word in rows]
    golay = span(rows)
    assert rank(rows) == 12
    assert all((x & y).bit_count() % 2 == 0 for x in rows for y in rows)
    assert Counter(word.bit_count() for word in golay) == {
        0: 1, 8: 759, 12: 2576, 16: 759, 24: 1
    }
    print("PASS: self-dual doubly even Golay code and complete weight distribution.")

    alternate = sum(1 << (2 * index) for index in range(24))
    support_rows = [double(word) for word in rows] + [alternate]
    support_code = span(support_rows)
    all_one = (1 << 48) - 1
    assert rank(support_rows) == 13
    assert all_one in support_code
    assert all(word.bit_count() % 8 == 0 for word in support_code)
    octad = rows[0]
    assert octad == 0x800AE3 and octad.bit_count() == 8
    beta = double(octad)
    assert beta == 0xC00000CCFC0F and beta.bit_count() == 16
    restricted = span([word & beta for word in support_rows])
    assert len(restricted) == 256
    assert all(word.bit_count() % 4 == 0 for word in restricted)
    assert all((x & y).bit_count() % 2 == 0
               for x in [word & beta for word in support_rows]
               for y in [word & beta for word in support_rows])
    assert 2 ** (beta.bit_count() // 2 - rank(restricted)) == 1
    print("PASS: doubled-octad restriction has rank eight and sector multiplicity one.")

    kernel = {word for word in support_code if word & beta == 0}
    assert len(kernel) == 32
    assert all_one ^ beta in kernel
    assert Counter(word.bit_count() for word in kernel) == {0: 1, 16: 30, 32: 1}
    triangle = (0, 4, 6)
    inside, first, second = triangle
    assert beta >> inside & 1
    assert not (beta >> first & 1 or beta >> second & 1)
    shift = (1 << first) | (1 << second)
    witnesses = [word for word in kernel if (word & shift).bit_count() % 2]
    assert witnesses
    columns = [sum(((word >> index) & 1) << position
                   for position, word in enumerate(support_rows))
               for index in triangle]
    assert columns == [4097, 4102, 4108] and rank(columns) == 3
    # R=kernel-perp is even because the outside all-one word lies in kernel.
    # The shift is not in R, but itself has weight two; its coset has minimum two.
    assert shift.bit_count() == 2
    assert all_one ^ beta in kernel
    print("PASS: triangle (0, 4, 6) is independent; its outside shift has coset minimum two.")
    print("Ground weights: original sector 1, shifted sector 2; critical difference 1.")


if __name__ == "__main__":
    main()
