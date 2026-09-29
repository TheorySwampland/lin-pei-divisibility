# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact checks for pair-level.md; all constructions are deterministic."""

from itertools import combinations

from sympy import I, Matrix, eye, zeros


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


def q8(a: int) -> int:
    return ((a & 31) & (a >> 5)).bit_count() % 2


def polar8(a: int, b: int) -> int:
    return q8(a ^ b) ^ q8(a) ^ q8(b)


def pauli_matrix(a: int) -> Matrix:
    x, y = a & 31, a >> 5
    result = zeros(32)
    for u in range(32):
        result[u ^ x, u] = (-1) ** (y & u).bit_count()
    return result


def grading_check() -> None:
    nonsingular = [a for a in range(1024) if q8(a)]
    assert len(nonsingular) == 496
    for a in range(1, 1024):
        fixed = sum(polar8(a, b) == 0 for b in nonsingular)
        assert fixed == (256 if q8(a) else 240)
    assert rank([((1 << 31) - 1) ^ (1 << i) for i in range(31)]) == 30

    # Signed-permutation formula: P(x,y)e_u=(-1)^(y.u)e_(u+x).
    # Its square and transpose signs are q(x,y), and the commutator is polar q.
    for a in range(1024):
        xa, ya = a & 31, a >> 5
        assert ((xa & ya).bit_count() % 2) == q8(a)
        for b in range(1024):
            xb, yb = b & 31, b >> 5
            assert (((ya & xb).bit_count() + (yb & xa).bit_count()) % 2) == polar8(a, b)

    # This anisotropic plane uses two nonsingular vectors with polar pairing one.
    a_label = 1 | (1 << 5)
    b_label = 3 | (2 << 5)
    assert all(q8(a) for a in [a_label, b_label, a_label ^ b_label])
    a, b = pauli_matrix(a_label), pauli_matrix(b_label)
    c = (a * b - b * a) / 2
    assert a.T == -a and b.T == -b and c.T == -c
    assert a * a == b * b == c * c == -eye(32)
    assert a * c - c * a == -2 * b
    assert b * c - c * b == 2 * a
    h, e, f = I * a, (b + I * c) / 2, (-b + I * c) / 2
    assert h * e - e * h == 2 * e
    assert h * f - f * h == -2 * f
    assert e * f - f * e == h
    assert (h * h).trace() / 2 == 16
    assert (e * f).trace() / 2 == 8
    print("PASS: all 1023 fixed-space counts; polar Gram obstruction; 1024² Pauli commutators; actual A1 normalization k=8")


def radical_check() -> None:
    cases = 0
    simple_levels = set()
    for kind in ["plus", "minus", "nonsingular_radical"]:
        for r in range(6):
            for t in range(6 - r):
                if kind == "minus" and (r == 0 or r + t > 4):
                    continue
                if kind == "nonsingular_radical" and t == 0:
                    continue
                d, m = 2**r, 2 ** (5 - r - t)

                def local_q(v: int) -> int:
                    x, y = v & (d - 1), (v >> r) & (d - 1)
                    value = (x & y).bit_count()
                    if kind == "minus":
                        value += (x & 1) + (y & 1)
                    if kind == "nonsingular_radical":
                        value += (v >> (2 * r)) & 1
                    return value % 2

                actual_dim = sum(local_q(v) for v in range(2 ** (2 * r + t)))
                if kind == "plus":
                    expected_dim = 2**t * d * (d - 1) // 2
                    if r >= 2:
                        simple_levels.add(m)
                elif kind == "minus":
                    expected_dim = 2**t * d * (d + 1) // 2
                    assert m % 2 == 0
                    simple_levels.add(m // 2)
                else:
                    expected_dim = 2 ** (t - 1) * d * d
                    if r >= 1:
                        simple_levels.add(m)
                assert actual_dim == expected_dim
                cases += 1
    assert simple_levels == {1, 2, 4, 8}
    print(f"PASS: {cases} allowed radical/type cases; dimensions and levels {{1,2,4,8}}")


def kernel_vectors(rows: list[int], allowed: int, ambient: int) -> list[int]:
    """Return a basis for span(rows) intersect the allowed coordinate mask."""
    outside = ambient ^ allowed
    pivots: dict[int, tuple[int, int]] = {}
    kernel = []
    for full in rows:
        image = full & outside
        while image:
            bit = image.bit_length() - 1
            if bit in pivots:
                image ^= pivots[bit][0]
                full ^= pivots[bit][1]
            else:
                pivots[bit] = image, full
                break
        if image == 0:
            assert full & outside == 0
            if full:
                kernel.append(full)
    assert len(kernel) == rank(kernel)
    return kernel


def span(rows: list[int]) -> list[int]:
    result = [0]
    for row in rows:
        result += [old ^ row for old in result]
    return result


def extension_check() -> None:
    blocks = 9
    local_width = 10
    ambient = (1 << (blocks * local_width)) - 1
    masks = [1023 << (10 * block) for block in range(blocks)]
    matching = {(0, 1), (2, 3), (4, 5)}
    edges = list(combinations(range(6), 2))
    local_slot = [{} for _ in range(6)]
    for i, j in edges:
        local_slot[i][j] = len(local_slot[i])
        local_slot[j][i] = len(local_slot[j])

    # For the first six blocks, use interleaved hyperbolic coordinates;
    # four anisotropic plane terms alter q by both linear coordinate terms.
    first_mask = sum(1 << (10 * b + 2 * s) for b in range(6) for s in range(5))
    linear_mask = 0
    for i, j in edges:
        if (i, j) not in matching:
            linear_mask |= 3 << (10 * i + 2 * local_slot[i][j])
            linear_mask |= 3 << (10 * j + 2 * local_slot[j][i])

    def total_q(v: int) -> int:
        value = (v & (v >> 1) & first_mask).bit_count() + (v & linear_mask).bit_count()
        for block in range(6, 9):
            value += q8((v >> (10 * block)) & 1023)
        return value % 2

    rows = []
    for i, j in edges:
        for bit in range(2):
            rows.append((1 << (10 * i + 2 * local_slot[i][j] + bit)) ^ (1 << (10 * j + 2 * local_slot[j][i] + bit)))
    assert rank(rows) == 30

    # Add the current-free three-block extension of equation (12).
    for bit in range(5):
        rows.extend([
            (1 << (60 + bit)) ^ (1 << (80 + bit)),
            (1 << (70 + bit)) ^ (1 << (80 + bit)),
            (1 << (65 + bit)) ^ (1 << (75 + bit)) ^ (1 << (85 + bit)),
        ])
    assert rank(rows) == len(rows) == 45
    assert all(total_q(row) == 0 for row in rows)
    assert all(total_q(a ^ b) == 0 for a, b in combinations(rows, 2))
    for block, mask in enumerate(masks):
        assert rank([row & mask for row in rows]) == 10
        assert kernel_vectors(rows, mask, ambient) == []
        # Each local form is plus type, as required for an actual U8 module space.
        assert sum(total_q(v << (10 * block)) == 0 for v in range(1024)) == 528

    used_labels = set()
    pair_counts = []
    current_count = 0
    for i, j in combinations(range(blocks), 2):
        pair_basis = kernel_vectors(rows, masks[i] | masks[j], ambient)
        expected_rank = 2 if i < 6 and j < 6 else (5 if i >= 6 else 0)
        assert len(pair_basis) == expected_rank
        count = 0
        for v in span(pair_basis):
            left, right = v & masks[i], v & masks[j]
            if left and right and total_q(left) == total_q(right) == 1:
                count += 1
                for block, label in [(i, left), (j, right)]:
                    assert (block, label) not in used_labels
                    used_labels.add((block, label))
        expected_count = (1 if (i, j) in matching else 3) if i < 6 and j < 6 else 0
        assert count == expected_count
        current_count += count
        if count:
            pair_counts.append(count)
    assert pair_counts.count(3) == 12 and pair_counts.count(1) == 3
    assert current_count == 39
    print("PASS: charge-48 and charge-72 actual module constructions; full projections, no locals, no label triangles; V1=A1,8^12 + C^3")


if __name__ == "__main__":
    grading_check()
    radical_check()
    extension_check()
