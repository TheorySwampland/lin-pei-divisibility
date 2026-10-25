"""Exact relevant-prime certificates for the rank-six branching relation.

Run with: uv run python research/lin-pei-divisibility-2/work/klein-branching-certificate.py
Only integer arithmetic and the Python standard library are used.
"""

from itertools import product


CERTIFICATE = {
    2: {
        "row": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 14, 15, 19],
        "column": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 15, 16, 18, 22],
        "determinant": -1,
    },
    3: {
        "row": [
            0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15,
            16, 17, 19, 20, 22, 23, 25, 26, 27, 28, 29, 31, 34, 37,
            38, 39, 40, 41, 43, 49, 50, 52, 58, 76,
        ],
        "column": [
            0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15,
            16, 17, 18, 19, 20, 22, 23, 24, 25, 26, 28, 31, 32, 34,
            40, 41, 42, 44, 45, 47, 53, 54, 56, 62,
        ],
        "determinant": 128,
    },
}


def normalize(vector, prime):
    leading = next(value for value in vector if value)
    inverse = pow(leading, -1, prime)
    return tuple(value * inverse % prime for value in vector)


def geometry(prime):
    points = sorted({
        normalize(vector, prime)
        for vector in product(range(prime), repeat=4)
        if any(vector)
    })
    index = {point: number for number, point in enumerate(points)}
    lines = set()
    for number, first in enumerate(points):
        for second in points[number + 1:]:
            line = {
                index[normalize(tuple(
                    (a * x + b * y) % prime
                    for x, y in zip(first, second)
                ), prime)]
                for a, b in product(range(prime), repeat=2)
                if a or b
            }
            assert len(line) == prime + 1
            lines.add(tuple(sorted(line)))
    return points, sorted(lines)


def bareiss_determinant(matrix):
    matrix = [row[:] for row in matrix]
    size = len(matrix)
    previous = 1
    sign = 1
    for column in range(size - 1):
        pivot_row = next(
            (row for row in range(column, size) if matrix[row][column]), None
        )
        if pivot_row is None:
            return 0
        if pivot_row != column:
            matrix[column], matrix[pivot_row] = matrix[pivot_row], matrix[column]
            sign = -sign
        pivot = matrix[column][column]
        for row in range(column + 1, size):
            for target in range(column + 1, size):
                numerator = (
                    pivot * matrix[row][target]
                    - matrix[row][column] * matrix[column][target]
                )
                quotient, remainder = divmod(numerator, previous)
                assert remainder == 0
                matrix[row][target] = quotient
            matrix[row][column] = 0
        previous = pivot
    return sign * matrix[-1][-1]


def certify(prime):
    points, lines = geometry(prime)
    count = len(points)
    assert count == prime**3 + prime**2 + prime + 1
    assert len(lines) == (prime**2 + 1) * (prime**2 + prime + 1)
    incidence = []
    relation = []
    for line in lines:
        point_row = [int(number in line) for number in range(count)]
        plane_row = [int(all(
            sum(x * y for x, y in zip(points[number], normal)) % prime == 0
            for number in line
        )) for normal in points]
        incidence.append(point_row + plane_row)
        relation.append(point_row + [-entry for entry in plane_row])
    assert all(sum(row) == 0 for row in relation)
    assert all(
        sum(x * y for x, y in zip(first, second)) == 0
        for first in incidence for second in relation
    )
    certificate = CERTIFICATE[prime]
    assert len(certificate["row"]) == len(certificate["column"]) == count
    minor = [
        [relation[row][column] for column in certificate["column"]]
        for row in certificate["row"]
    ]
    determinant = bareiss_determinant(minor)
    assert determinant == certificate["determinant"]
    assert determinant % prime != 0
    print(
        f"p={prime}: {count} points, {len(lines)} lines, "
        f"A R^T=0, {count}-minor determinant={determinant}; certificate passes"
    )


if __name__ == "__main__":
    for relevant_prime in (2, 3):
        certify(relevant_prime)
