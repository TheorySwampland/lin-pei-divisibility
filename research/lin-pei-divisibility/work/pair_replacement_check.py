"""Exact checks for actual mixed-pair replacement and empty support."""

from itertools import combinations_with_replacement, product

from transverse_plane_check import module_orbit


def rank(values):
    basis = {}
    for value in values:
        while value:
            pivot = value.bit_length() - 1
            if pivot in basis:
                value ^= basis[pivot]
            else:
                basis[pivot] = value
                break
    return len(basis)


def components(vertices, canonical=lambda value: value):
    vertices = set(vertices)
    unseen = set(vertices)
    sizes = []
    while unseen:
        todo = [unseen.pop()]
        size = 0
        while todo:
            value = todo.pop()
            size += 1
            fresh = {other for other in unseen
                     if canonical(value ^ other) in vertices}
            unseen -= fresh
            todo.extend(fresh)
        sizes.append(size)
    return sorted(sizes)


def q8(value):
    return ((value & 31) & (value >> 5)).bit_count() & 1


def main():
    half8 = {value for value in range(1024) if q8(value)}
    half16 = {value for value in range(1 << 16)
              if module_orbit(value) == "integer-2"}
    original = half8 | {value << 10 for value in half16}
    assert components(original) == [480, 496]

    # Double lowest weights and ground dimensions for vacuum/singular/nonsingular.
    types = ((0, 1), (2, 8), (1, 1))
    patterns = []
    for pattern in product(range(3), repeat=3):
        weight = sum(types[index][0] for index in pattern)
        ground = 1
        for index in pattern:
            ground *= types[index][1]
        if weight == 4 and ground == 64:
            patterns.append(pattern)
    assert sorted(patterns) == [(0, 1, 1), (1, 0, 1), (1, 1, 0)]
    assert (36 + 120) + (136 + 240) - 3 * (36 + 120) == 64

    singular = 1
    orthogonal_half = {value for value in half8
                       if q8(value ^ singular) == q8(value)}
    assert len(orthogonal_half) == 240
    generator = singular | (singular << 10)
    canonical = lambda value: min(value, value ^ generator)
    replacement = ({canonical(value) for value in orthogonal_half}
                   | {canonical(value << 10) for value in orthogonal_half}
                   | {canonical(value << 20) for value in half8})
    assert len(replacement) == 976
    assert components(replacement, canonical) == [240, 240, 496]
    print("PASS: minimum-weight fusion graphs have components 480/496 and 240/240/496")
    print("PASS: weight-two difference 64 forces precisely the singular/singular/vacuum patterns")

    size = 42
    steps = {1, 2, 3, 5, 7, 8, 11, 12, 13, 14, 15, 19, 20}
    steps |= {size - step for step in steps}
    rows = [sum(1 << ((index + step) % size) for step in steps)
            for index in range(size)]
    assert all(not (rows[index] >> index) & 1 for index in range(size))
    assert all(((rows[i] >> j) & 1) == ((rows[j] >> i) & 1)
               for i in range(size) for j in range(size))

    block_sizes = (5, 5, 5, 9, 9, 9)
    block_masks = []
    start = 0
    for block_size in block_sizes:
        block_masks.append(((1 << block_size) - 1) << start)
        start += block_size
    full = (1 << size) - 1
    audited = []
    for i, j in combinations_with_replacement(range(6), 2):
        support = block_masks[i] | block_masks[j]
        columns = [rows[k] & (full ^ support) for k in range(size)
                   if (support >> k) & 1]
        assert rank(columns) == support.bit_count()
        audited.append((i, j, rank(columns)))
    assert len(audited) == 21
    graph_basis = [(1 << i) | (rows[i] << size) for i in range(size)]
    assert rank(graph_basis) == size
    print("PASS: explicit rank-42 singular graph has zero support on all 6 single blocks and 15 block pairs")


if __name__ == "__main__":
    main()
