"""Exact finite checks for the ordered R16 Pauli Spin lift.

Run with: uv run python research/lin-pei-divisibility/msg/clifford-extraspecial-sixteen-spin-check-2026-10-06.py
"""


def clifford_product(left, right):
    """Multiply ordered Clifford monomials, with e_u squared equal to -1."""
    inversions = sum(
        1
        for a in range(16)
        if (left >> a) & 1
        for b in range(a)
        if (right >> b) & 1
    )
    sign = (-1) ** (inversions + (left & right).bit_count())
    return sign, left ^ right


def hyperplane_mask(label):
    return sum(1 << u for u in range(16) if (u & label).bit_count() % 2)


def determinant(matrix):
    """Bareiss elimination over integers, including exact row-pivot signs."""
    matrix = [row[:] for row in matrix]
    denominator = 1
    sign = 1
    size = len(matrix)
    for k in range(size - 1):
        if not matrix[k][k]:
            pivot_row = next(
                (j for j in range(k + 1, size) if matrix[j][k]), None
            )
            if pivot_row is None:
                return 0
            matrix[k], matrix[pivot_row] = matrix[pivot_row], matrix[k]
            sign = -sign
        pivot = matrix[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = (
                    matrix[i][j] * pivot - matrix[i][k] * matrix[k][j]
                )
                assert numerator % denominator == 0
                matrix[i][j] = numerator // denominator
        denominator = pivot
        for i in range(k + 1, size):
            matrix[i][k] = 0
    return sign * matrix[-1][-1]


def walsh(rows, columns):
    return [
        [(-1) ** ((u & v).bit_count() % 2) for v in columns]
        for u in rows
    ]


generators = [hyperplane_mask(1 << i) for i in range(4)]
for label in range(16):
    sign = 1
    mask = 0
    for i in range(4):
        if (label >> i) & 1:
            factor, mask = clifford_product(mask, generators[i])
            sign *= factor
    assert sign == 1
    assert mask == hyperplane_mask(label)

assert determinant(walsh(range(8), range(8))) == 4096
assert determinant(walsh(range(16), range(16))) == 16**8

anisotropic_count = 0
singular_pair_count = 0
for x in range(1, 16):
    for z in range(1, 16):
        rows = [u for u in range(16) if (u & z).bit_count() % 2]
        columns = [v for v in range(16) if (v & x).bit_count() % 2]
        minor = determinant(walsh(rows, columns))
        if (x & z).bit_count() % 2:
            assert minor == 4096
            anisotropic_count += 1
        else:
            assert minor == 0
            singular_pair_count += 1

assert anisotropic_count == 120
assert singular_pair_count == 105
print(
    {
        "positive_ordered_diagonal_lifts": 15,
        "positive_anisotropic_walsh_minors": anisotropic_count,
        "zero_singular_walsh_minors": singular_pair_count,
        "anisotropic_spin_scalar_coefficient": "4096 / 4^8 = 1/16",
        "canonical_quarter_branch": "positive for all 120 labels",
    }
)
