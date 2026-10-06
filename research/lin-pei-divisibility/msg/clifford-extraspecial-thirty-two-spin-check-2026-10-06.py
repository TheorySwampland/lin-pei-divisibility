"""Exact ordered-Clifford and Walsh sign checks for the real Pauli 32-space.

Run with: uv run python research/lin-pei-divisibility/msg/clifford-extraspecial-thirty-two-spin-check-2026-10-06.py
"""


def clifford_product(left, right):
    inversions = sum(
        1
        for a in range(32)
        if (left >> a) & 1
        for b in range(a)
        if (right >> b) & 1
    )
    return (-1) ** (inversions + (left & right).bit_count()), left ^ right


def hyperplane(label):
    return [u for u in range(32) if (u & label).bit_count() % 2]


def mask(indices):
    return sum(1 << u for u in indices)


def determinant(matrix):
    """Fraction-free Bareiss elimination with exact row-pivot signs."""
    matrix = [row[:] for row in matrix]
    denominator = 1
    sign = 1
    size = len(matrix)
    for k in range(size - 1):
        if not matrix[k][k]:
            row = next((j for j in range(k + 1, size) if matrix[j][k]), None)
            if row is None:
                return 0
            matrix[k], matrix[row] = matrix[row], matrix[k]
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


generators = [mask(hyperplane(1 << i)) for i in range(5)]
for label in range(32):
    sign = 1
    word = 0
    for i in range(5):
        if (label >> i) & 1:
            factor, word = clifford_product(word, generators[i])
            sign *= factor
    assert sign == 1
    assert word == mask(hyperplane(label))

pair_inversions = []
for i in range(5):
    order = [
        v
        for u in range(32)
        if not ((u >> i) & 1)
        for v in (u, u + (1 << i))
    ]
    pair_inversions.append(
        sum(order[a] > order[b] for a in range(32) for b in range(a + 1, 32))
    )
assert pair_inversions == [0, 8, 24, 56, 120]
first, second = hyperplane(1), hyperplane(2)
assert sum(a > b for a in first for b in second) == 120
assert len(set(first) & set(second)) == 8
assert determinant(walsh(range(16), range(16))) == 16**8
assert determinant(walsh(range(32), range(32))) == 32**16

anisotropic = 0
singular = 0
for x in range(1, 32):
    for z in range(1, 32):
        minor = determinant(walsh(hyperplane(z), hyperplane(x)))
        if (x & z).bit_count() % 2:
            assert minor == 2**32
            anisotropic += 1
        else:
            assert minor == 0
            singular += 1
assert anisotropic == 496
assert singular == 465
print(
    {
        "positive_diagonal_words": 31,
        "pair_order_inversions": pair_inversions,
        "positive_anisotropic_minors": anisotropic,
        "anisotropic_integer_determinant": 2**32,
        "zero_singular_minors": singular,
        "canonical_spin_scalar": "2^32 / 32^8 = 1/256",
    }
)
