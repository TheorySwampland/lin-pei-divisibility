"""Exact extension-incidence test with no complementary positive supports.

Use ``uv run python isotropic_cutoff_check.py <s> [--proper-power 1|2]``.
Each tested allowed support set contains zero and exactly one member of every
other complementary pair, so these tests cover all smaller allowed sets too.
Only a spanning set of actual frame columns is assumed by default.
"""

from __future__ import annotations

import argparse
import sys

sys.dont_write_bytecode = True
from isotropic_incidence_check import generators, quadratic, solve_mod_power


def verify_closed(s: int, parity: bool = False) -> None:
    """Verify the displayed witnesses directly, independently of solving."""
    if s < (3 if parity else 4):
        raise ValueError("Dimension below the stated witness range.")
    if parity and s > 4:
        raise ValueError("The parity witness is only asserted here for s=3,4.")
    mask = (1 << s) - 1
    columns = [1] + [1 | (1 << j) for j in range(1, s)] if parity else list(range(1, 1 << s, 2))

    def coefficient(x):
        support, label = x & mask, x >> s
        if parity:
            if support == 2:
                return 1 if label & 4 else 7
            if support in (4, 7):
                return 1 if label & 2 else 7
            return 0
        if support == 0:
            return 4 if label & 2 else 0
        if support == 3:
            return 6
        return 2 if support % 2 == 0 and support != 2 else 0

    positive = {
        x & mask for x in range(1 << (2 * s))
        if not quadratic(x, s) and coefficient(x)
    }
    assert not any(support ^ 1 in positive for support in positive)
    count = 0
    for space in generators(s):
        support = {x & mask for x in space}
        total = sum(coefficient(x) for x in space)
        if len(support) == 1 << s:
            assert total % (2 if parity else 4) == (1 if parity else 2)
        else:
            assert total % (2 if parity else 4) == 0
        if len(support) == 2:
            assert total % 8 == 0
        if not parity:
            factor = (1 << s) // len(support)
            assert total == (1 << s) + 2 * factor * (2 in support)
        for column in columns:
            negative = sum(coefficient(x) for x in space if ((x & mask) & column).bit_count() & 1)
            assert (total - 3 * negative) % 8 == 0
        count += 1
    for x in range(1 << (2 * s)):
        if quadratic(x, s):
            continue
        for column in columns:
            if ((x & mask) & column).bit_count() & 1:
                assert coefficient(x) == coefficient(x ^ (column << s))
    print(f"Direct {'parity' if parity else 'modulus-four'} witness passed all {count} extensions, coordinate traces, complementary cutoff, and fusion equalities.")


def run(s: int, proper_power: int, all_columns: bool, fusion: bool) -> None:
    mask = (1 << s) - 1
    spaces = generators(s)
    columns = list(range(1, 1 << s, 2)) if all_columns else [1] + [1 | (1 << j) for j in range(1, s)]
    pair_representatives = list(range(2, 1 << s, 2))
    count = 1 << len(pair_representatives)
    print(f"s={s}; generators={len(spaces)}; columns={columns}; orientations={count}; proper modulus={1 << proper_power}; fusion={fusion}", flush=True)
    for orientation in range(count):
        allowed = {0} | {
            representative | ((orientation >> j) & 1)
            for j, representative in enumerate(pair_representatives)
        }
        points = [x for x in range(1 << (2 * s)) if (x & mask) in allowed and not quadratic(x, s)]
        index = {x: j for j, x in enumerate(points)}
        constraints = set()
        for space in spaces:
            support = {x & mask for x in space}
            for column in columns:
                row = [0] * len(points)
                for x in space:
                    if x in index:
                        row[index[x]] = (1 - 3 * (((x & mask) & column).bit_count() & 1)) % 8
                constraints.add(tuple(row))
            if len(support) < 1 << s:
                multiplier = 1 if len(support) == 2 else 8 // (1 << proper_power)
                row = tuple(multiplier if x in space else 0 for x in points)
                constraints.add(row)
        if fusion:
            for x in points:
                for column in columns:
                    if ((x & mask) & column).bit_count() & 1:
                        y = x ^ (column << s)
                        assert y in index
                        row = [0] * len(points)
                        row[index[x]], row[index[y]] = 1, 7
                        constraints.add(tuple(row))
        target_multiplier = 4 if proper_power == 1 else 2
        target = [target_multiplier * int(x < 1 << s) for x in points]
        rows = [list(row) for row in sorted(constraints)]
        solution = solve_mod_power(rows + [target], [0] * len(rows) + [4], 8)
        if solution is not None:
            print(f"WITNESS orientation={orientation}; allowed={sorted(allowed)}; rows={len(rows)}", flush=True)
            print([(x & mask, x >> s, value) for x, value in zip(points, solution) if value], flush=True)
            print(f"original graph sum={sum(value for x, value in zip(points, solution) if x < 1 << s)}", flush=True)
            return
        if orientation % 16 == 15:
            print(f"excluded {orientation + 1}/{count}", flush=True)
    print(f"EXCLUDED all {count} orientations", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", type=int)
    parser.add_argument("--proper-power", type=int, choices=[1, 2], default=2)
    parser.add_argument("--all-columns", action="store_true")
    parser.add_argument("--fusion", action="store_true")
    parser.add_argument("--closed", action="store_true")
    parser.add_argument("--parity-witness", action="store_true")
    args = parser.parse_args()
    if args.closed or args.parity_witness:
        verify_closed(args.s, args.parity_witness)
    else:
        run(args.s, args.proper_power, args.all_columns, args.fusion)
