"""Exact ground counts for U8 x U16^4 at c72, using genuine maximal singular L.

Run with uv run .../ground_count_exact.py [seed ...].
No random-sample inference is made; each reported count is exhaustive for its L.
"""
from collections import defaultdict
from itertools import combinations
import random
import sys


def q_residual(v):
    return ((v.bit_count() + 1) // 2) & 1


def polar(u, v):
    return q_residual(u ^ v) ^ q_residual(u) ^ q_residual(v)


def residual_witt_basis():
    space = [1 << i for i in range(14)]
    pairs = []
    while space:
        u = next((v for v in space if not q_residual(v)), None)
        if u is None:
            u = next((x ^ y for x, y in combinations(space, 2) if not q_residual(x ^ y)), None)
        if u is None:
            u = next(x ^ y ^ z for x, y, z in combinations(space, 3)
                     if not q_residual(x ^ y ^ z))
        v = next(v for v in space if polar(u, v))
        if q_residual(v):
            v ^= u
        pairs.append((u, v))
        projected = [w ^ (u if polar(w, v) else 0) ^ (v if polar(w, u) else 0)
                     for w in space]
        echelon = {}
        for w in projected:
            while w:
                p = w.bit_length() - 1
                if p not in echelon:
                    echelon[p] = w
                    break
                w ^= echelon[p]
        space = list(echelon.values())
    assert len(pairs) == 7
    assert all(not q_residual(u) and not q_residual(v) and polar(u, v) for u, v in pairs)
    assert all(not polar(x, y) for i, pair in enumerate(pairs)
               for x in pair for other in pairs[i+1:] for y in other)
    return pairs


def ambient_q(v):
    first = v & 1023
    value = ((first & 31) & (first >> 5)).bit_count() & 1
    for block in range(4):
        local = (v >> (10 + 18 * block)) & ((1 << 18) - 1)
        z, p, xy = local & 16383, (local >> 14) & 3, local >> 16
        value ^= q_residual(z) ^ ((p & xy).bit_count() & 1)
    return value


def make_l(seed, transvections=20):
    pairs = [(1 << i, 1 << (5 + i)) for i in range(5)]
    residual = residual_witt_basis()
    for block in range(4):
        offset = 10 + 18 * block
        pairs += [(u << offset, v << offset) for u, v in residual]
        pairs += [(1 << (offset + 14), 1 << (offset + 16)),
                  (1 << (offset + 15), 1 << (offset + 17))]
    rng = random.Random(seed)
    matrix = [0] * 41
    for i in range(41):
        for j in range(i):
            if rng.getrandbits(1):
                matrix[i] |= 1 << j
                matrix[j] |= 1 << i
    basis = []
    for i, (u, _) in enumerate(pairs):
        for j in range(41):
            if (matrix[i] >> j) & 1:
                u ^= pairs[j][1]
        basis.append(u)
    # Leave the initial graph chart; q(v)=1 makes this an orthogonal transvection.
    for _ in range(transvections):
        vector = rng.getrandbits(82)
        while not ambient_q(vector):
            vector = rng.getrandbits(82)
        basis = [old ^ (vector if ambient_q(old ^ vector) ^ 1 else 0) for old in basis]
    assert len(basis) == 41
    assert all(ambient_q(v) == 0 for v in basis)
    assert all(ambient_q(u ^ v) == 0 for u, v in combinations(basis, 2))
    return basis


def bits_to_vector(mask, basis):
    value = 0
    while mask:
        bit = mask & -mask
        value ^= basis[bit.bit_length() - 1]
        mask ^= bit
    return value


def span(basis):
    result = [0]
    for value in basis:
        result += [old ^ value for old in result]
    return result


def linear_solver(basis, mask):
    pivots = {}
    kernel = []
    for i, vector in enumerate(basis):
        value, coefficients = vector & mask, 1 << i
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = (value, coefficients)
                break
            old, combination = pivots[pivot]
            value ^= old
            coefficients ^= combination
        if not value:
            kernel.append(bits_to_vector(coefficients, basis))
    ordered = sorted(pivots, reverse=True)

    def solve(value):
        coefficients = 0
        for pivot in ordered:
            if (value >> pivot) & 1:
                old, combination = pivots[pivot]
                value ^= old
                coefficients ^= combination
        return value, bits_to_vector(coefficients, basis)

    return solve, span(kernel)


B_LABELS = [z | (p << 14) for z in range(1 << 14)
            if z.bit_count() in (1, 2, 13, 14) for p in range(4)]
BLOCK_MASK = (1 << 18) - 1


def s_type(v, block):
    local = (v >> (10 + 18 * block)) & BLOCK_MASK
    z, p, xy = local & 16383, (local >> 14) & 3, local >> 16
    return bool(xy) and (q_residual(z) ^ ((p & xy).bit_count() & 1)) == 0


def b8_type(v):
    return bool(((v & 31) & ((v >> 5) & 31)).bit_count() & 1)


def count_pattern(basis, b_positions, s_positions, vacuum_positions, b8):
    mask = 0 if b8 else 1023
    for block in b_positions + vacuum_positions:
        mask |= BLOCK_MASK << (10 + 18 * block)
    solve, kernel = linear_solver(basis, mask)
    lists = [[solve(label << (10 + 18 * block)) for label in B_LABELS]
             for block in b_positions]

    def eligible(value):
        return (not b8 or b8_type(value)) and all(s_type(value, block) for block in s_positions)

    count = 0
    if len(lists) == 3:
        buckets = defaultdict(list)
        for syndrome, value in lists[0]:
            for other_syndrome, other_value in lists[1]:
                buckets[syndrome ^ other_syndrome].append(value ^ other_value)
        for syndrome, value in lists[2]:
            for pair in buckets[syndrome]:
                for offset in kernel:
                    count += eligible(value ^ pair ^ offset)
    elif len(lists) == 2:
        for syndrome, value in lists[0]:
            for other_syndrome, other_value in lists[1]:
                if syndrome != other_syndrome:
                    continue
                for offset in kernel:
                    count += eligible(value ^ other_value ^ offset)
    elif len(lists) == 1:
        for syndrome, value in lists[0]:
            if not syndrome:
                for offset in kernel:
                    count += eligible(value ^ offset)
    else:
        count = sum(eligible(offset) for offset in kernel)
    return count


def count_ground_basis(basis):
    counts = defaultdict(int)
    for b8 in (False, True):
        for a in range(5):
            b = 6 - 2 * a - int(b8)
            if not (0 <= b <= 4 - a):
                continue
            for s_positions in combinations(range(4), a):
                remaining = [i for i in range(4) if i not in s_positions]
                for b_positions in combinations(remaining, b):
                    vacuum = tuple(i for i in remaining if i not in b_positions)
                    counts[(a, b, int(b8))] += count_pattern(
                        basis, b_positions, s_positions, vacuum, b8)
    return dict(counts)


def ground_count(seed):
    basis = make_l(seed)
    counts = count_ground_basis(basis)
    total = sum(counts.values())
    print(f"seed={seed}, counts={dict(counts)}, total={total}, residue4={total % 4}", flush=True)
    return basis, total


def self_check():
    # A smaller totally singular test space has exactly 90 admissible vectors.
    # It deliberately fails four-divisibility, so this also checks that the
    # program does not build the desired answer into its counting procedure.
    basis = [(1 << (10 + i)) | (1 << (28 + i)) for i in range(4)]
    basis += [1 << (10 + 18 * block + coordinate)
              for block in (2, 3) for coordinate in (16, 17)]
    basis += [1 << i for i in range(3)]
    assert all(ambient_q(v) == 0 for v in span(basis))
    b_set = set(B_LABELS)
    brute = 0
    for vector in span(basis):
        first = vector & 1023
        if first and not b8_type(vector):
            continue
        twice_weight = int(bool(first))
        good = True
        for block in range(4):
            local = (vector >> (10 + 18 * block)) & BLOCK_MASK
            if not local:
                continue
            if local in b_set:
                twice_weight += 1
            elif s_type(vector, block):
                twice_weight += 2
            else:
                good = False
                break
        brute += good and twice_weight == 6
    exact = sum(count_ground_basis(basis).values())
    assert brute == exact == 90

    # Exercise the affine quadratic zero-count lemma at its first relevant size.
    rng = random.Random(20260929)
    for _ in range(100):
        quadratics = []
        for _ in range(2):
            quadratics.append((rng.getrandbits(7),
                               [rng.getrandbits(7) & ((1 << i) - 1) for i in range(7)],
                               rng.getrandbits(1)))
        zero_count = 0
        for value in range(128):
            evaluations = []
            for linear, rows, constant in quadratics:
                result = ((linear & value).bit_count() & 1) ^ constant
                for i, row in enumerate(rows):
                    if (value >> i) & 1:
                        result ^= (row & value).bit_count() & 1
                evaluations.append(result)
            zero_count += not any(evaluations)
        assert zero_count % 4 == 0
    print("PASS: exact solver equals full enumeration (90 on a smaller singular space)")
    print("PASS: 100 affine quadratic zero-count checks in dimension seven")


if __name__ == '__main__':
    self_check()
    for seed in map(int, sys.argv[1:] or ['0']):
        ground_count(seed)
