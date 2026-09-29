"""Finite exact incidence checks for the split framed module space."""

from __future__ import annotations

import argparse


def quadratic(x: int, s: int) -> int:
    return (((x >> s) & ((x & ((1 << s) - 1)) ^ 1)).bit_count()) & 1


def polar(x: int, y: int, s: int) -> int:
    return quadratic(x ^ y, s) ^ quadratic(x, s) ^ quadratic(y, s)


def generators(s: int) -> list[tuple[int, ...]]:
    singular = [x for x in range(1 << (2 * s)) if not quadratic(x, s)]
    level = {(0,)}
    for _ in range(s):
        following = set()
        for space in level:
            for x in singular:
                if x in space or any(polar(x, y, s) for y in space):
                    continue
                following.add(tuple(sorted(space + tuple(y ^ x for y in space))))
        level = following
    return sorted(level)


def solve_mod_power(matrix: list[list[int]], rhs: list[int], modulus: int):
    """Solve over Z/(2^k), using unit pivots and division of even residuals."""
    if not matrix:
        return []
    rows, cols = len(matrix), len(matrix[0])
    if cols == 0:
        return [] if all(b % modulus == 0 for b in rhs) else None
    a = [[v % modulus for v in row] + [b % modulus] for row, b in zip(matrix, rhs)]
    order = list(range(cols))
    rank = 0
    while rank < min(rows, cols):
        pivot = next(
            ((i, j) for i in range(rank, rows) for j in range(rank, cols) if a[i][j] & 1),
            None,
        )
        if pivot is None:
            break
        i, j = pivot
        a[rank], a[i] = a[i], a[rank]
        if j != rank:
            for row in a:
                row[rank], row[j] = row[j], row[rank]
            order[rank], order[j] = order[j], order[rank]
        inv = pow(a[rank][rank], -1, modulus)
        a[rank] = [(v * inv) % modulus for v in a[rank]]
        for i in range(rank + 1, rows):
            factor = a[i][rank]
            if factor:
                a[i] = [(x - factor * y) % modulus for x, y in zip(a[i], a[rank])]
        rank += 1
    if rank < rows and any(a[i][-1] & 1 for i in range(rank, rows)):
        return None
    remaining = cols - rank
    if remaining and rank < rows and modulus > 2:
        tail = solve_mod_power(
            [[a[i][j] // 2 for j in range(rank, cols)] for i in range(rank, rows)],
            [a[i][-1] // 2 for i in range(rank, rows)],
            modulus // 2,
        )
        if tail is None:
            return None
    else:
        if any(a[i][-1] % modulus for i in range(rank, rows)):
            return None
        tail = [0] * remaining
    solution = [0] * rank + tail
    for i in range(rank - 1, -1, -1):
        solution[i] = (a[i][-1] - sum(a[i][j] * solution[j] for j in range(i + 1, cols))) % modulus
    restored = [0] * cols
    for j, original in enumerate(order):
        restored[original] = solution[j]
    assert all((sum(x * y for x, y in zip(row, restored)) - b) % modulus == 0 for row, b in zip(matrix, rhs))
    return restored


def main(s: int) -> None:
    mask = (1 << s) - 1
    points = [x for x in range(1 << (2 * s)) if not quadratic(x, s) and x & mask != 1]
    index = {x: i for i, x in enumerate(points)}
    spaces = generators(s)
    print(f"s={s}, generators={len(spaces)}, retained coefficient variables={len(points)}", flush=True)
    constraints = []
    for space in spaces:
        support = {x & mask for x in space}
        assert 1 in support
        for coordinate in range(1, 1 << s, 2):
            row = [0] * len(points)
            for x in space:
                if x in index:
                    row[index[x]] = 1 - 3 * (((x & mask) & coordinate).bit_count() & 1)
            constraints.append(row)
        if len(support) < 1 << s:
            multiplier = 1 if len(support) == 2 else 2
            row = [0] * len(points)
            for x in space:
                if x in index:
                    row[index[x]] = multiplier
            constraints.append(row)
    target = [int(x < 1 << s) for x in points]
    for residue in [1, 2, 3, 4, 5, 6, 7]:
        solution = solve_mod_power(constraints + [target], [0] * len(constraints) + [residue], 8)
        print(f"original sum residue {residue} mod8: {'possible' if solution is not None else 'excluded'}", flush=True)
        if solution is not None and residue % 4:
            print("witness", [(x & mask, x >> s, v) for x, v in zip(points, solution) if v], flush=True)
            break


def uniform_fiber_check(s: int, proper_power: int) -> None:
    """Impose constancy along entire singular fibers, stronger than frame shifts."""
    supports = [i for i in range(1 << s) if i != 1]
    annihilators = range(2, 1 << s, 2)
    spaces = {tuple(range(1 << s))}
    for a in annihilators:
        spaces.add(tuple(i for i in range(1 << s) if (i & a).bit_count() % 2 == 0))
        for b in annihilators:
            if b > a:
                spaces.add(tuple(i for i in range(1 << s) if (i & a).bit_count() % 2 == 0 and (i & b).bit_count() % 2 == 0))
    constraints = []
    for space in spaces:
        factor = (1 << s) // len(space)
        for coordinate in range(1, 1 << s, 2):
            constraints.append([
                factor * (1 - 3 * ((i & coordinate).bit_count() & 1)) if i in space else 0
                for i in supports
            ])
        if len(space) < 1 << s:
            multiplier = 1 if len(space) == 2 else 8 // (1 << proper_power)
            constraints.append([factor * multiplier if i in space else 0 for i in supports])
    print(f"uniform s={s}, support subspaces={len(spaces)}, variables={len(supports)}", flush=True)
    for residue in [1, 2, 3, 4, 5, 6, 7]:
        solution = solve_mod_power(constraints + [[1] * len(supports)], [0] * len(constraints) + [residue], 8)
        print(f"original sum residue {residue} mod8: {'possible' if solution is not None else 'excluded'}", flush=True)
        if solution is not None and residue % 4:
            print("support witness", [(i, v) for i, v in zip(supports, solution) if v], flush=True)
            break


def verify_barrier(s: int) -> None:
    if s < 3:
        raise ValueError("The closed barrier uses a three-dimensional subspace.")
    mask = (1 << s) - 1
    spaces = generators(s)

    def coefficient(x):
        support = x & mask
        return 18 if support == 0 else 6 if 2 <= support < 8 else 0

    full_count = 0
    for space in spaces:
        support = {x & mask for x in space}
        total = sum(coefficient(x) for x in space)
        if len(support) == 1 << s:
            assert total == 54
            full_count += 1
        else:
            assert total % 12 == 0
        if len(support) == 2:
            assert total % 24 == 0
        for coordinate in range(1, 1 << s, 2):
            negative = sum(coefficient(x) for x in space if ((x & mask) & coordinate).bit_count() & 1)
            assert (total - 3 * negative) % 24 == 0
    print(f"Closed barrier verified on {len(spaces)} maximal isotropic extensions; {full_count} full-support graphs all have constant54.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", type=int)
    parser.add_argument("--uniform", action="store_true")
    parser.add_argument("--proper-power", type=int, choices=[1, 2], default=2)
    parser.add_argument("--barrier", action="store_true")
    args = parser.parse_args()
    if args.barrier:
        verify_barrier(args.s)
    elif args.uniform:
        uniform_fiber_check(args.s, args.proper_power)
    else:
        main(args.s)
