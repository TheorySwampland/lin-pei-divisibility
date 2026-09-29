"""Exact surviving ground count for the empty-pair c72 circulant example.

The output is congruent to dim V_3 modulo four; it is not dim V_3 itself.
Run with uv run .../circulant_ground_count.py. The process budget is 60 seconds.
"""

from itertools import combinations
import signal
import time

from ground_count_exact import q_residual, residual_witt_basis
from pair_replacement_check import rank
from structured_ground_count import ground_count


def total_q(value):
    result = 0
    for block in range(3):
        local = (value >> (10 * block)) & 1023
        result ^= ((local & 31) & (local >> 5)).bit_count() & 1
    for block in range(3):
        local = (value >> (30 + 18 * block)) & ((1 << 18) - 1)
        result ^= q_residual(local & 16383)
        result ^= (((local >> 14) & 3) & (local >> 16)).bit_count() & 1
    return result


def build_example():
    pairs = [(1 << (10 * block + coordinate),
              1 << (10 * block + coordinate + 5))
             for block in range(3) for coordinate in range(5)]
    residual = residual_witt_basis()
    for block in range(3):
        offset = 30 + 18 * block
        pairs += [(u << offset, v << offset) for u, v in residual]
        pairs += [(1 << (offset + 14), 1 << (offset + 16)),
                  (1 << (offset + 15), 1 << (offset + 17))]
    assert len(pairs) == 42

    steps = {1, 2, 3, 5, 7, 8, 11, 12, 13, 14, 15, 19, 20}
    steps |= {42 - step for step in steps}
    basis = []
    for index, (u, _) in enumerate(pairs):
        for step in steps:
            u ^= pairs[(index + step) % 42][1]
        basis.append(u)
    assert rank(basis) == 42
    assert all(total_q(value) == 0 for value in basis)
    assert all(total_q(u ^ v) == 0 for u, v in combinations(basis, 2))

    # The local Witt identifications retain the proved empty-pair geometry.
    masks = [1023 << (10 * block) for block in range(3)]
    masks += [((1 << 18) - 1) << (30 + 18 * block) for block in range(3)]
    full = (1 << 84) - 1
    for count in (1, 2):
        for indices in combinations(range(6), count):
            mask = sum(masks[index] for index in indices)
            assert rank([value & (full ^ mask) for value in basis]) == 42
    return basis


def main():
    signal.alarm(60)
    started = time.monotonic()
    basis = build_example()
    totals = ground_count(basis, 3, 3, 3)
    assert totals == {(0, 3, 3): 6172, (1, 1, 3): 15460,
                      (1, 2, 2): 23158, (2, 0, 2): 9852,
                      (2, 1, 1): 9420, (3, 0, 0): 450}
    assert sum(totals.values()) == 64512
    signal.alarm(0)
    print(f"PASS: surviving ground count 64512; dim V_3 is 0 modulo four")
    print(f"elapsed={time.monotonic() - started:.3f}s")


if __name__ == "__main__":
    main()
