"""Exact Gauss-sum reduction of the all-S16 critical ground contribution."""

from itertools import combinations

from circulant_ground_count import build_example
from ground_count_exact import linear_solver, q_residual
from pair_replacement_check import rank


def independent_basis(vectors):
    pivots = {}
    for value in vectors:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return list(pivots.values())


def local_q(value, block):
    local = (value >> (30 + 18 * block)) & ((1 << 18) - 1)
    return q_residual(local & 16383) ^ (
        (((local >> 14) & 3) & (local >> 16)).bit_count() & 1
    )


def polar_rank(basis, quadratic):
    rows = [sum((quadratic(u ^ v) ^ quadratic(u) ^ quadratic(v)) << j
                for j, v in enumerate(basis)) for u in basis]
    return rank(rows)


def check_gauss_lemma():
    checked = 0
    for dimension in range(5):
        pairs = list(combinations(range(dimension), 2))
        for coefficient in range(1 << (dimension + len(pairs))):
            linear = coefficient & ((1 << dimension) - 1)

            def quadratic(value):
                result = (value & linear).bit_count() & 1
                for j, (a, b) in enumerate(pairs, dimension):
                    result ^= ((coefficient >> j) & (value >> a) & (value >> b)) & 1
                return result

            basis = [1 << j for j in range(dimension)]
            polar_dimension = polar_rank(basis, quadratic)
            gauss = sum(1 - 2 * quadratic(value) for value in range(1 << dimension))
            assert polar_dimension % 2 == 0
            assert gauss == 0 or abs(gauss) == 1 << (dimension - polar_dimension // 2)
            assert gauss % (1 << ((dimension + 1) // 2)) == 0
            if dimension > 0 and dimension % 2 == 0:
                reduced = gauss // (1 << (dimension // 2 - 1))
                assert reduced % 4 == 2 * int(polar_dimension == dimension)
            checked += 1
    assert checked == 1099
    return checked


def check_circulant():
    basis = build_example()
    _, kernel = linear_solver(basis, (1 << 30) - 1)
    assert len(kernel) == 1 << 12
    expected = {
        (): (12, (12, 10, 12), (64, 128, 64), 1088),
        (0,): (10, (8, 8, 10), (64, 64, -32), 280),
        (1,): (10, (8, 10, 10), (0, 32, 32), 272),
        (2,): (10, (8, 8, 8), (64, 64, 64), 304),
        (0, 1): (8, (8, 6, 8), (16, 0, 16), 72),
        (0, 2): (8, (4, 8, 8), (64, 16, 16), 88),
        (1, 2): (8, (8, 6, 6), (16, 32, 32), 84),
        (0, 1, 2): (6, (4, 6, 4), (16, 8, 16), 26),
    }
    inclusion_count = 0
    for size in range(4):
        for indices in combinations(range(3), size):
            mask = sum(3 << (46 + 18 * block) for block in indices)
            space = [value for value in kernel if not value & mask]
            space_basis = independent_basis(space)
            dimension = len(space_basis)
            ranks = tuple(polar_rank(space_basis, lambda v: local_q(v, block))
                          for block in range(3))
            gauss = tuple(sum(1 - 2 * local_q(value, block) for value in space)
                          for block in range(3))
            assert all(local_q(value, 0) ^ local_q(value, 1) ^ local_q(value, 2) == 0
                       for value in space)
            count = sum(all(local_q(value, block) == 0 for block in range(3))
                        for value in space)
            assert (dimension, ranks, gauss, count) == expected[indices]
            assert 4 * count == (1 << dimension) + sum(gauss)
            if size < 3:
                assert count % 4 == 0
            else:
                assert count % 4 == 2 * (sum(r == 6 for r in ranks) % 2)
            inclusion_count += (-1) ** size * count
    direct_count = sum(all(local_q(value, block) == 0
                           and ((value >> (46 + 18 * block)) & 3)
                           for block in range(3)) for value in kernel)
    assert inclusion_count == direct_count == 450
    return inclusion_count


def main():
    checked = check_gauss_lemma()
    count = check_circulant()
    print(f"PASS: {checked} quadratic forms; all eight circulant subspaces")
    print(f"PASS: C300={count}; dim H=6; polar ranks=(4, 6, 4); residue=2 modulo four")


if __name__ == "__main__":
    main()
