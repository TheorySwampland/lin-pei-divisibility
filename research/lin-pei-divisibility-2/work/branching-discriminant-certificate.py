"""Exact prime-local discriminant of the split rank-six branching lattice.

Run with: uv run python research/lin-pei-divisibility-2/work/branching-discriminant-certificate.py
The elimination uses rational arithmetic and verifies that every row/column
operation is invertible over the indicated localized integer ring.
"""

from collections import Counter
from fractions import Fraction
from pathlib import Path
from runpy import run_path


geometry = run_path(str(Path(__file__).with_name("klein-branching-certificate.py")))[
    "geometry"
]


def valuation(value, prime):
    value = Fraction(value)
    assert value
    numerator, denominator = abs(value.numerator), value.denominator
    result = 0
    while numerator % prime == 0:
        result += 1
        numerator //= prime
    while denominator % prime == 0:
        result -= 1
        denominator //= prime
    return result


def local_diagonal(matrix, prime):
    work = [[Fraction(entry) for entry in row] for row in matrix]
    size = len(work)
    diagonal = []
    for position in range(size):
        candidate = min(
            (
                (valuation(work[row][column], prime), row, column)
                for row in range(position, size)
                for column in range(position, size)
                if work[row][column]
            ),
            default=None,
        )
        if candidate is None:
            break
        order, row, column = candidate
        assert order >= 0
        work[position], work[row] = work[row], work[position]
        for current in work:
            current[position], current[column] = current[column], current[position]
        pivot = work[position][position]
        for row in range(position + 1, size):
            ratio = work[row][position] / pivot
            if ratio:
                assert valuation(ratio, prime) >= 0
                for column in range(position + 1, size):
                    work[row][column] -= ratio * work[position][column]
            work[row][position] = 0
        for column in range(position + 1, size):
            ratio = work[position][column] / pivot
            if ratio:
                assert valuation(ratio, prime) >= 0
            # Subtract this ratio times the pivot column. Its other entries
            # have already been cleared, so only the pivot row changes.
            work[position][column] = 0
        diagonal.append(order)
    return Counter(diagonal)


def certify(prime):
    points, lines = geometry(prime)
    count = len(points)
    point_plane = [
        [int(sum(x * y for x, y in zip(point, normal)) % prime == 0)
         for normal in points]
        for point in points
    ]
    matrix = []
    for row in range(2 * count):
        values = []
        for column in range(2 * count):
            if (row < count) == (column < count):
                value = (prime**3 - prime) * (row == column) + prime
            else:
                value = (prime**2 - 1) * point_plane[row % count][column % count] + 1
            values.append(value)
        matrix.append(values)
    incidence = []
    for line in lines:
        incidence.append(
            [int(number in line) for number in range(count)]
            + [int(all(point_plane[number][plane] for number in line))
               for plane in range(count)]
        )
    for row in range(2 * count):
        for column in range(2 * count):
            gram_entry = 1 + (prime - 1) * sum(
                entry[row] * entry[column] for entry in incidence
            )
            assert matrix[row][column] == gram_entry
    assert all(
        sum(row[:count]) == prime**2 * (prime + 1)**2 for row in matrix
    )
    multiplicity = local_diagonal(matrix, prime)
    expected = {2: {0: 8, 1: 6, 2: 1}, 3: {0: 20, 1: 19, 2: 1}}[prime]
    assert multiplicity == expected
    assert sum(multiplicity.values()) == count
    print(
        f"p={prime}: full branching Gram verified; "
        f"nonzero diagonal valuation multiplicity={dict(sorted(multiplicity.items()))}; "
        "all elimination operations are prime-local units"
    )


if __name__ == "__main__":
    for relevant_prime in (2, 3):
        certify(relevant_prime)
