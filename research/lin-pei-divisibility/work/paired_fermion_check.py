# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact finite checks for paired-fermion.md; no random sampling."""

from itertools import combinations

from sympy import I, Matrix, eye, zeros


def fermion_check() -> None:
    """Check CAR, zero-mode brackets, and vacuum contractions independently."""
    creation = []
    for mode in range(3):
        op = zeros(8)
        for state in range(8):
            if not (state >> mode) & 1:
                sign = (-1) ** (state & ((1 << mode) - 1)).bit_count()
                op[state | (1 << mode), state] = sign
        creation.append(op)
    annihilation = [op.T for op in creation]
    for i in range(3):
        for j in range(3):
            assert creation[i] * creation[j] + creation[j] * creation[i] == zeros(8)
            assert annihilation[i] * annihilation[j] + annihilation[j] * annihilation[i] == zeros(8)
            assert annihilation[i] * creation[j] + creation[j] * annihilation[i] == (eye(8) if i == j else zeros(8))

    pairs = [(0, 1), (1, 2), (0, 2)]
    current_zero = [creation[i] * annihilation[j] - creation[j] * annihilation[i] for i, j in pairs]
    vacuum = Matrix([1] + [0] * 7)
    current_state = [creation[i] * creation[j] * vacuum for i, j in pairs]
    current_one = [annihilation[i] * annihilation[j] for i, j in pairs]
    pairing = zeros(3)
    for i in range(3):
        for j in range(3):
            contraction = current_one[i] * current_state[j]
            pairing[i, j] = contraction[0]
            assert contraction == pairing[i, j] * vacuum
    assert pairing == -eye(3)

    def bracket(a: Matrix, b: Matrix) -> Matrix:
        return a * b - b * a

    a, b, c = current_zero
    assert bracket(a, b) == c
    assert bracket(a, c) == -b
    assert bracket(b, c) == a
    h, e, f = 2 * I * a, b + I * c, -b + I * c
    assert bracket(h, e) == 2 * e
    assert bracket(h, f) == -2 * f
    assert bracket(e, f) == h
    change = Matrix([[2 * I, 0, 0], [0, 1, I], [0, -1, I]])
    assert change * pairing * change.T == Matrix([[4, 0, 0], [0, 0, 2], [0, 2, 0]])
    print("PASS: exact three-mode CAR, current brackets, and affine A1 level 2")


def rank(rows: list[int]) -> int:
    pivots: dict[int, int] = {}
    for row in rows:
        while row:
            bit = row.bit_length() - 1
            if bit in pivots:
                row ^= pivots[bit]
            else:
                pivots[bit] = row
                break
    return len(pivots)


def mixed_geometry_check() -> None:
    """Construct actual module geometry for one U8 and four U16 blocks."""
    plane_counts = [5, 9, 9, 9, 9]
    offsets = []
    total = 0
    for count in plane_counts:
        offsets.append(total)
        total += 2 * count

    def e(block: int, plane: int) -> int:
        return 1 << (offsets[block] + 2 * plane)

    def f(block: int, plane: int) -> int:
        return e(block, plane) << 1

    def y(block: int, plane: int) -> int:
        return e(block, plane) ^ f(block, plane)

    first_coordinate_mask = sum(e(block, plane) for block, count in enumerate(plane_counts) for plane in range(count))

    def q(vector: int) -> int:
        return (vector & (vector >> 1) & first_coordinate_mask).bit_count() % 2

    def polar(left: int, right: int) -> int:
        return q(left ^ right) ^ q(left) ^ q(right)

    rows = []
    for plane in range(5):
        rows.extend([
            y(0, plane) ^ y(1, plane),
            y(0, plane) ^ y(2, plane),
            e(0, plane) ^ e(1, plane) ^ e(2, plane),
        ])
    for plane in range(5, 9):
        rows.extend([e(1, plane) ^ e(2, plane), f(1, plane) ^ f(2, plane)])
    for plane in range(9):
        rows.extend([e(3, plane) ^ e(4, plane), f(3, plane) ^ f(4, plane)])

    assert total == 82
    assert len(rows) == rank(rows) == total // 2 == 41
    assert all(q(row) == 0 for row in rows)
    assert all(polar(left, right) == 0 for left, right in combinations(rows, 2))
    ambient_mask = (1 << total) - 1
    for block, count in enumerate(plane_counts):
        mask = ((1 << (2 * count)) - 1) << offsets[block]
        assert rank([row & mask for row in rows]) == 2 * count
        # Kernel of the projection onto all other blocks is L intersect A_i.
        assert rank([row & (ambient_mask ^ mask) for row in rows]) == len(rows)

    triangle = [y(0, 0) ^ y(1, 0), y(0, 0) ^ y(2, 0), y(1, 0) ^ y(2, 0)]
    assert rank(rows + triangle) == rank(rows)
    assert all(q(y(block, 0)) == 1 for block in range(3))
    # In the actual local spaces, choose y(block,0) in the half-weight orbit.
    # This is possible by extending any such nonsingular vector to a hyperbolic plane.
    print("PASS: charge-72 M=1,N=4 maximal singular L, dimension 41; all five projections full; no local vectors; triangle present")


if __name__ == "__main__":
    fermion_check()
    mixed_geometry_check()
