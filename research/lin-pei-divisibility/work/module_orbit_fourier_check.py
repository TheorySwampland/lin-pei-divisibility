"""Exact actual-orbit Fourier matrices and Boolean weight refinement."""

from itertools import combinations
from math import comb
from fractions import Fraction

from transverse_plane_check import module_orbit, q16


ORDER16 = ("vacuum", "P-nonzero", "integer-2", "integer-4",
           "integer-6", "integer-8", "S16", "outside-nonsingular")
REP16 = (0, 1 << 14, 1, 7, 31, 127, 1 << 16, (1 << 16) | (1 << 14))
F16 = (
    (1, 3, 480, 7280, 32032, 25740, 98304, 98304),
    (1, 3, 480, 7280, 32032, 25740, -32768, -32768),
    (1, 3, 256, 1456, 0, -1716, 0, 0),
    (1, 3, 96, -144, -352, 396, 0, 0),
    (1, 3, 0, -80, 256, -180, 0, 0),
    (1, 3, -32, 112, -224, 140, 0, 0),
    (1, -1, 0, 0, 0, 0, 256, -256),
    (1, -1, 0, 0, 0, 0, -256, 256),
)
F8 = ((1, 527, 496), (1, 15, -16), (1, -17, 16))


def multiply(left, right):
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*right)]
            for row in left]


def check_relation(matrix, signs, normalization):
    size = len(matrix)
    square = multiply(matrix, matrix)
    st = [[value * signs[j] for j, value in enumerate(row)] for row in matrix]
    cube = multiply(multiply(st, st), st)
    assert all(square[i][j] == normalization ** 2 * (i == j)
               for i in range(size) for j in range(size))
    assert all(cube[i][j] == normalization ** 3 * (i == j)
               for i in range(size) for j in range(size))


def krawtchouk(degree, weight):
    return sum((-1) ** a * comb(weight, a) * comb(16 - weight, degree - a)
               for a in range(degree + 1)
               if a <= weight and 0 <= degree - a <= 16 - weight)


def symmetric_cube_trace(matrix, normalization):
    square = multiply(matrix, matrix)
    cube = multiply(square, matrix)
    trace = lambda value: sum(value[i][i] for i in range(len(value)))
    p1 = Fraction(trace(matrix), normalization)
    p2 = Fraction(trace(square), normalization ** 2)
    p3 = Fraction(trace(cube), normalization ** 3)
    return (p1 ** 3 + 3 * p1 * p2 + 2 * p3) / 6


def main():
    orbit = [ORDER16.index(module_orbit(value)) for value in range(1 << 18)]
    qvalues = [q16(value) for value in range(1 << 18)]
    for index, representative in enumerate(REP16):
        counts = [0] * 8
        for value, label in enumerate(orbit):
            polar = qvalues[value ^ representative] ^ qvalues[value] ^ qvalues[representative]
            counts[label] += 1 - 2 * polar
        assert tuple(counts) == F16[index]
    for row, weight in enumerate((0, 0, 2, 4, 6, 8)):
        assert list(F16[row][2:6]) == [4 * krawtchouk(2, weight),
                                     4 * krawtchouk(4, weight),
                                     4 * krawtchouk(6, weight),
                                     2 * krawtchouk(8, weight)]
        assert F16[row][2] == 8 * (weight - 8) ** 2 - 32
    q8 = lambda value: ((value & 31) & (value >> 5)).bit_count() & 1
    for index, representative in enumerate((0, 1, 33)):
        counts = [0] * 3
        for value in range(1024):
            label = 0 if not value else 2 if q8(value) else 1
            polar = q8(value ^ representative) ^ q8(value) ^ q8(representative)
            counts[label] += 1 - 2 * polar
        assert tuple(counts) == F8[index]
    check_relation(F8, (1, 1, -1), 32)
    check_relation(F16, (1, 1, -1, 1, -1, 1, 1, -1), 512)
    traces = []
    for matrix, signs, normalization in ((F8, (1, 1, -1), 32),
                                         (F16, (1, 1, -1, 1, -1, 1, 1, -1), 512)):
        st = [[value * signs[j] for j, value in enumerate(row)] for row in matrix]
        t = [[signs[i] * (i == j) for j in range(len(signs))] for i in range(len(signs))]
        traces.append((symmetric_cube_trace(matrix, normalization),
                       symmetric_cube_trace(t, 1), symmetric_cube_trace(st, normalization)))
    assert traces == [(2, 2, 1), (10, 10, 3)]
    dimension = comb(3 + 2, 3) * comb(8 + 2, 3)
    assert (dimension + 3 * traces[0][0] * traces[1][0]
            + 2 * traces[0][2] * traces[1][2]) / 6 == 211
    print("PASS: exact 3x3 and 8x8 Fourier matrices, Krawtchouk formulas, and S3 relations")

    monomials = [mask for mask in range(16) if mask.bit_count() <= 2]
    truth = [[int((value & mask) == mask) for value in range(16)] for mask in monomials]
    for coefficients in range(1 << len(monomials)):
        selected = [index for index in range(len(monomials)) if (coefficients >> index) & 1]
        weight = sum(sum(truth[index][value] for index in selected) & 1 for value in range(16))
        pairs = sum((monomials[i] | monomials[j]) == 15 for i, j in combinations(selected, 2))
        assert (weight + 2 * pairs) % 4 == 0
    print("PASS: quadratic weight refinement for all 2048 quadratic Boolean functions in dimension four")


if __name__ == "__main__":
    main()
