"""Exact full ground count for the reviewed balanced c72 example.

Run with uv run .../structured_ground_count.py.
"""
from collections import defaultdict
from itertools import combinations
from balanced_ground_example import build_example, q16
from ground_count_exact import B_LABELS, BLOCK_MASK, linear_solver


def count_pattern(basis, m, nblocks, b_positions, s_positions, vacuum_positions, b8_positions):
    mask = 0
    for block in range(m):
        if block not in b8_positions:
            mask |= 1023 << (10 * block)
    for block in b_positions + vacuum_positions:
        mask |= BLOCK_MASK << (10 * m + 18 * block)
    solve, kernel = linear_solver(basis, mask)
    lists = [[solve(label << (10 * m + 18 * block)) for label in B_LABELS]
             for block in b_positions]

    def eligible(value):
        for block in b8_positions:
            local = (value >> (10 * block)) & 1023
            if not (((local & 31) & (local >> 5)).bit_count() & 1):
                return False
        for block in s_positions:
            local = (value >> (10 * m + 18 * block)) & BLOCK_MASK
            if not (local >> 16) or q16(local):
                return False
        return True

    count = 0
    if len(lists) == 3:
        buckets = defaultdict(list)
        for syndrome, value in lists[0]:
            for other_syndrome, other_value in lists[1]:
                buckets[syndrome ^ other_syndrome].append(value ^ other_value)
        for syndrome, value in lists[2]:
            for pair in buckets[syndrome]:
                count += sum(eligible(value ^ pair ^ offset) for offset in kernel)
    elif len(lists) == 2:
        for syndrome, value in lists[0]:
            for other_syndrome, other_value in lists[1]:
                if syndrome == other_syndrome:
                    count += sum(eligible(value ^ other_value ^ offset) for offset in kernel)
    elif len(lists) == 1:
        for syndrome, value in lists[0]:
            if not syndrome:
                count += sum(eligible(value ^ offset) for offset in kernel)
    elif len(lists) == 0:
        count = sum(eligible(offset) for offset in kernel)
    else:
        raise ValueError('This exact implementation handles at most three B16 positions.')
    return count


def ground_count(basis, m, nblocks, n):
    totals = {}
    for a in range(nblocks + 1):
        for b in range(nblocks - a + 1):
            c = 2 * n - 2 * a - b
            if not 0 <= c <= m:
                continue
            total = 0
            for b8_positions in combinations(range(m), c):
                for s_positions in combinations(range(nblocks), a):
                    remaining = [i for i in range(nblocks) if i not in s_positions]
                    for b_positions in combinations(remaining, b):
                        vacuum = tuple(i for i in remaining if i not in b_positions)
                        total += count_pattern(basis, m, nblocks, b_positions, s_positions, vacuum, b8_positions)
            totals[a, b, c] = total
            print(f'pattern={(a,b,c)}, count={total}, residue4={total % 4}', flush=True)
    print(f'total={sum(totals.values())}, residue4={sum(totals.values()) % 4}', flush=True)
    return totals


if __name__ == '__main__':
    basis, _ = build_example()
    ground_count(basis, 3, 3, 3)
