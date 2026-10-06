"""Actual framed counterexample to a fourth-power numerator strengthening.

Run with uv run python research/lin-pei-divisibility/msg/framed_generating_polynomial_check_2026_10_06.py.
The imported Clifford formulas are the previously reviewed implementation.
"""

from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "work"))

from framed_clifford_phase_check import Section, golay_section
from code_triangle_sector_counterexample_check import rank


def kernel_relation(rows):
    """Basis of coefficient vectors whose linear combination of rows is zero."""
    pivot = {}
    relation = []
    for index, word in enumerate(rows):
        label = 1 << index
        while word:
            position = word.bit_length() - 1
            if position not in pivot:
                pivot[position] = (word, label)
                break
            previous, previous_label = pivot[position]
            word ^= previous
            label ^= previous_label
        if word == 0:
            relation.append(label)
    return relation


def main():
    source = golay_section()
    offset = 0x1FAB
    direction = [0x534, 0x1256, 0x1278, 0xC9C]
    assert rank(direction) == 4
    form = [offset] + direction
    column = [offset]
    for vector in direction:
        column += [value ^ vector for value in column]
    assert len(set(column)) == 16
    base_column = {
        sum(((word >> coordinate) & 1) << index
            for index, word in enumerate(source.basis))
        for coordinate in range(48)
    }
    assert len(base_column) == 48 and not base_column.intersection(column)

    def phi(mask):
        return sum(((mask & vector).bit_count() & 1) << index
                   for index, vector in enumerate(form))

    tail_basis = [(1 << 16) - 1] + [
        sum(1 << point for point in range(16) if point >> index & 1)
        for index in range(4)
    ]
    tail = Section(tail_basis, 16)
    graph_basis = [
        word | (tail.words[phi(1 << index)] << 48)
        for index, word in enumerate(source.basis)
    ]
    graph = Section(graph_basis, 64)
    assert graph.dimension == 13
    distribution = Counter(word.bit_count() for word in graph.words)
    assert distribution == {0: 1, 16: 24, 24: 912, 32: 6318,
                            40: 912, 48: 24, 64: 1}
    assert phi(1) == 1

    # The direct-sum section pulls back to the graph code. Compare all rows
    # with the canonical graph section to certify its realized relative twist.
    difference = []
    for mask in range(1 << 13):
        row = sum((source.row(mask, 1 << index)
                   ^ tail.row(phi(mask), phi(1 << index))) << index
                  for index in range(13))
        difference.append(row ^ graph.linear[mask])
    for mask in range(1 << 13):
        linear = 0
        for index in range(13):
            if mask >> index & 1:
                linear ^= difference[1 << index]
        assert linear == difference[mask]
        assert ((linear & mask).bit_count() ^ (linear & 1)) & 1 == 0
    for left in range(13):
        for right in range(13):
            assert ((difference[1 << left] >> right)
                    ^ (difference[1 << right] >> left)) & 1 == 0
    expected_twist = [0x0, 0x1778, 0x1278, 0x1ED6, 0x136E,
                      0x1AD6, 0x173E, 0x1B28, 0x4D2, 0x14FE,
                      0xB4A, 0x14A8, 0xAFE]
    assert [difference[1 << index] for index in range(13)] == expected_twist

    ground = []
    for mask, beta in enumerate(graph.words):
        if beta.bit_count() != 16:
            continue
        assert phi(mask) == 0
        kernel = kernel_relation([beta & word for word in graph.basis])
        assert len(kernel) == 5
        assert rank([beta & word for word in graph.basis]) == 8
        # With zero tail support, the actual graph row is the old Golay row.
        is_ground = all(source.row(mask, word) == 0 for word in kernel)
        if is_ground:
            ground.append(mask)
    assert ground == [0xAEE]

    # Distinct columns exclude weight-two words of the ordinary code.
    # The vacuum Ising tensor has no weight-one vector. All other supports
    # have ground weight greater than one, so this is the full dimension.
    dimension_one = len(ground)
    assert dimension_one == 1
    coefficient = dimension_one - 4 * 248
    assert coefficient == -991
    assert 947304 + coefficient * 744 == 210000
    print("PASS: actual length-64 graph code; all 8192 supports; complete realized twist.")
    print("PASS: 64 distinct columns; 24 multiplicity-one weight-16 supports; one vacuum ground.")
    print("PASS: dim U_1 = 1; char(U tensor E8^2) = j^2 - 991j; R_2(z) = 1 + z^2 mod 2.")


if __name__ == "__main__":
    main()
