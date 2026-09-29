"""A fixed actual empty-pair example requiring additional ground families.

Run with uv run .../ground_cancellation_test.py.
This tests a specific proposed simplification, not universal divisibility.
"""

from itertools import combinations
import signal

from circulant_ground_count import build_example, total_q
from ground_count_exact import q_residual, residual_witt_basis
from pair_replacement_check import rank
from structured_ground_count import ground_count


def replacement_basis():
    original = build_example()
    e, f = residual_witt_basis()[0]
    offset = 30 + 18  # Second U16 block, numbered from zero.

    def swap_pairs(value):
        local = (value >> offset) & ((1 << 18) - 1)
        z = local & 16383
        a = q_residual(z ^ f) ^ q_residual(z)
        b = q_residual(z ^ e) ^ q_residual(z)
        p, x = (local >> 14) & 1, (local >> 16) & 1
        correction = ((e | (1 << 14)) if a ^ p else 0)
        correction ^= ((f | (1 << 16)) if b ^ x else 0)
        return value ^ (correction << offset)

    basis = [swap_pairs(value) for value in original]
    assert all(swap_pairs(new) == old for old, new in zip(original, basis))
    assert rank(basis) == 42
    assert all(total_q(value) == 0 for value in basis)
    assert all(total_q(u ^ v) == 0 for u, v in combinations(basis, 2))
    masks = [1023 << (10 * block) for block in range(3)]
    masks += [((1 << 18) - 1) << (30 + 18 * block) for block in range(3)]
    full = (1 << 84) - 1
    for count in (1, 2):
        for indices in combinations(range(6), count):
            support = sum(masks[index] for index in indices)
            assert rank([value & (full ^ support) for value in basis]) == 42
    return basis


def main():
    signal.alarm(30)
    totals = ground_count(replacement_basis(), 3, 3, 3)
    assert totals == {(0, 3, 3): 6070, (1, 1, 3): 15332,
                      (1, 2, 2): 23074, (2, 0, 2): 9868,
                      (2, 1, 1): 9462, (3, 0, 0): 446}
    assert sum(totals.values()) == 64252
    signal.alarm(0)
    print("PASS: actual empty-pair example has C033 and C211 both 2 modulo four")
    print("PASS: total surviving ground count 64252 is 0 modulo four")


if __name__ == "__main__":
    main()
