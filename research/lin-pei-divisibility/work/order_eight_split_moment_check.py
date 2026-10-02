"""Check the positive local shell in order-eight-split-moment-limit.md.

The carrier has odd determinant, not determinant one. This checks a formal
critical moment model, not a theta series or an orbifold construction.
"""

from collections import Counter
from itertools import combinations


AMBIENT_DIMENSION = 66
TRIANGLE = ((1, -1, 0), (0, 1, -1), (-1, 0, 1))


def embed(vector, start):
    return (
        (0,) * start
        + tuple(vector)
        + (0,) * (AMBIENT_DIMENSION - start - len(vector))
    )


def negative_cycle(vector):
    return tuple(-value for value in vector[-3:]) + tuple(vector[:-3])


def nu(vector):
    image = []
    for start in (0, 9):
        image.extend(
            vector[start + 7 : start + 8]
            + vector[start : start + 7]
            + vector[start + 8 : start + 9]
        )
    start = 18
    for m in (2, 2, 4):
        image.extend(negative_cycle(vector[start : start + 3 * m]))
        image.extend(negative_cycle(vector[start + 3 * m : start + 6 * m]))
        start += 6 * m
    return tuple(image)


def main():
    shell = Counter()
    for start in (0, 9):
        for plus in combinations(range(9), 2):
            remaining = [j for j in range(9) if j not in plus]
            for minus in combinations(remaining, 2):
                vector = [0] * 9
                for j in plus:
                    vector[j] = 1
                for j in minus:
                    vector[j] = -1
                shell[embed(vector, start)] += 1

    start = 18
    for m in (2, 2, 4):
        packet = set()
        for first in TRIANGLE:
            for second in TRIANGLE:
                x = first + (0,) * (3 * (m - 1))
                y = second + (0,) * (3 * (m - 1))
                for _ in range(2 * m):
                    packet.add(embed(x + y, start))
                    x, y = negative_cycle(x), negative_cycle(y)
        assert len(packet) == 18 * m
        for vector in packet:
            shell[vector] += 21
        start += 6 * m
    assert start == AMBIENT_DIMENSION
    assert len(shell) == 1656
    mass = sum(shell.values())
    assert mass == 4536 and mass % 48 == 24

    tensor = [[0] * AMBIENT_DIMENSION for _ in range(AMBIENT_DIMENSION)]
    for vector, weight in shell.items():
        assert sum(value * value for value in vector) == 4
        assert shell[tuple(-value for value in vector)] == weight
        assert shell[nu(vector)] == weight
        nonzero = [(i, value) for i, value in enumerate(vector) if value]
        for i, x in nonzero:
            for j, y in nonzero:
                tensor[i][j] += weight * x * y

    # 378 times the orthogonal projector onto A8^2 and the sixteen A2 factors.
    expected = [[0] * AMBIENT_DIMENSION for _ in range(AMBIENT_DIMENSION)]
    blocks = [(0, 9), (9, 9)] + [(18 + 3 * j, 3) for j in range(16)]
    for start, dimension in blocks:
        for i in range(start, start + dimension):
            for j in range(start, start + dimension):
                expected[i][j] = (378 if i == j else 0) - 378 // dimension
    assert tensor == expected

    # Tr(nu^k) on the rank-48 sum-zero subspace, using its exact projector.
    traces = [0] * 8
    for i in range(AMBIENT_DIMENSION):
        vector = tuple(int(j == i) for j in range(AMBIENT_DIMENSION))
        for k in range(8):
            vector = nu(vector)
            traces[k] += sum(expected[i][j] * vector[j] for j in range(AMBIENT_DIMENSION))
    assert all(value % 378 == 0 for value in traces)
    traces = [value // 378 for value in traces]
    assert traces == [0, -16, 0, 0, 0, -16, 0, 48]
    r = sum(traces) // 8
    t = sum((-1) ** (k + 1) * value for k, value in enumerate(traces)) // 8
    s = (r + t - traces[1]) // 2
    u = (48 - r - t - 2 * s) // 4
    assert (r, t, s, u) == (2, 2, 10, 6)
    assert r + 4 * t + 6 * s + 11 * u == 136

    assert 1224 - 24 * 48 - 24 * 3 == 0
    assert mass // 12 == 378
    print("PASS: support 1656, weighted mass 4536, norm four, nu/negation invariance")
    print("PASS: full moment tensor 378 times the rank-48 orthogonal projector")
    print("PASS: multiplicities (2, 2, 10, 6), numerical type 136, vacuum constant zero")
    print("Scope: positive local weighted shell; no global theta or VOA realization")


if __name__ == "__main__":
    main()
