"""One exact counterexample to a proposed modular Jordan-type implication.

Category: SU(4)_3 = Rep(L_sl4(3,0)), of rank 20.
Reduction: F_3[z]/(z^6-z^4+z^3+z^2-1), with z a primitive 56th root.
The Kac--Peterson formula is evaluated directly. No numerical input is used.
Run with uv run research/lin-pei-divisibility/msg/2026-10-07-global-dimension-jordan-check.py.
"""

from functools import lru_cache
from itertools import permutations, product

PRIME = 3
DEGREE = 6
MODULUS = (2, 0, 1, 1, 2, 0)
ZERO = (0,) * DEGREE
ONE = (1,) + (0,) * (DEGREE - 1)
ROOT = (0, 1, 0, 0, 0, 0)


def add(a, b):
    return tuple((x + y) % PRIME for x, y in zip(a, b))


def negate(a):
    return tuple(-x % PRIME for x in a)


def subtract(a, b):
    return add(a, negate(b))


@lru_cache(None)
def multiply(a, b):
    coefficients = [0] * (2 * DEGREE - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            coefficients[i + j] += x * y
    for i in range(2 * DEGREE - 2, DEGREE - 1, -1):
        for j, value in enumerate(MODULUS):
            coefficients[i - DEGREE + j] -= value * coefficients[i]
    return tuple(x % PRIME for x in coefficients[:DEGREE])


def power(a, exponent):
    result = ONE
    while exponent:
        if exponent % 2:
            result = multiply(result, a)
        a = multiply(a, a)
        exponent //= 2
    return result


def inverse(a):
    assert a != ZERO
    result = power(a, PRIME**DEGREE - 2)
    assert multiply(a, result) == ONE
    return result


def total(values):
    result = ZERO
    for value in values:
        result = add(result, value)
    return result


ROOT_POWER = [power(ROOT, exponent) for exponent in range(56)]
assert total(ROOT_POWER[exponent] if sign == 1 else negate(ROOT_POWER[exponent])
             for exponent, sign in ((24, 1), (20, -1), (16, 1), (12, -1),
                                    (8, 1), (4, -1), (0, 1))) == ZERO
assert power(ROOT, 56) == ONE
assert power(ROOT, 28) != ONE and power(ROOT, 8) != ONE
# The checked polynomial divides Phi_56. Since ord_56(3)=6, its degree-six
# factors are irreducible, so these operations are in the field F_(3^6).
assert next(j for j in range(1, 7) if pow(3, j, 56) == 1) == 6

LABEL = [label for label in product(range(4), repeat=3) if sum(label) <= 3]
SIZE = len(LABEL)
assert SIZE == 20


def shifted_coordinate(label):
    a, b, c = label
    row = (a + b + c, b + c, c, 0)
    weight_sum = sum(row)
    return tuple(4 * x - weight_sum + y for x, y in zip(row, (6, 2, -2, -6)))


SHIFTED = [shifted_coordinate(label) for label in LABEL]
WEYL = [(permutation, (-1)**sum(permutation[i] > permutation[j]
                               for i in range(4) for j in range(i + 1, 4)))
        for permutation in permutations(range(4))]
gauss = total(ROOT_POWER[8 * a] if a in (1, 2, 4) else negate(ROOT_POWER[8 * a])
              for a in range(1, 7))
sqrt_seven = multiply(ROOT_POWER[42], gauss)
assert sqrt_seven == (2, 0, 0, 0, 0, 0)
# The exact KP prefactor is -1/(14 sqrt(7)). Here 14 reduces to 2.
prefactor = negate(inverse(multiply((2, 0, 0, 0, 0, 0), sqrt_seven)))
S = []
for left in SHIFTED:
    row = []
    for right in SHIFTED:
        terms = []
        for permutation, sign in WEYL:
            pairing = sum(left[permutation[i]] * right[i] for i in range(4))
            assert pairing % 2 == 0
            term = ROOT_POWER[(-pairing // 2) % 56]
            terms.append(term if sign == 1 else negate(term))
        row.append(multiply(prefactor, total(terms)))
    S.append(row)
assert all(sum(x * x for x in coordinate) % 4 == 0 for coordinate in SHIFTED)
T = [ROOT_POWER[(sum(x * x for x in coordinate) // 4 - 35) % 56]
     for coordinate in SHIFTED]
IDENTITY = [[ONE if i == j else ZERO for j in range(SIZE)] for i in range(SIZE)]
CONJUGATION = [[ONE if LABEL[j] == LABEL[i][::-1] else ZERO for j in range(SIZE)]
               for i in range(SIZE)]
assert CONJUGATION != IDENTITY


def matrix_product(a, b):
    size = len(a)
    return [[total(multiply(a[i][k], b[k][j]) for k in range(size))
             for j in range(size)] for i in range(size)]


def matrix_rank(matrix):
    matrix = [row[:] for row in matrix]
    size = len(matrix)
    rank = 0
    for column in range(size):
        pivot = next((i for i in range(rank, size) if matrix[i][column] != ZERO), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        scale = inverse(matrix[rank][column])
        matrix[rank] = [multiply(scale, entry) for entry in matrix[rank]]
        for i in range(rank + 1, size):
            scale = matrix[i][column]
            matrix[i] = [subtract(x, multiply(scale, y))
                         for x, y in zip(matrix[i], matrix[rank])]
        rank += 1
    return rank


assert matrix_product(S, S) == CONJUGATION
ST = [[multiply(S[i][j], T[j]) for j in range(SIZE)] for i in range(SIZE)]
U = matrix_product(ST, ST)
assert matrix_product(U, ST) == CONJUGATION
assert matrix_product(matrix_product(U, U), U) == IDENTITY
nilpotent = [[subtract(U[i][j], IDENTITY[i][j]) for j in range(SIZE)]
             for i in range(SIZE)]
r1 = matrix_rank(nilpotent)
r2 = matrix_rank(matrix_product(nilpotent, nilpotent))
assert (r1, r2) == (12, 6)
j3 = r2
j2 = r1 - 2 * j3
j1 = SIZE - 2 * j2 - 3 * j3
assert (j1, j2, j3) == (2, 0, 6)
assert S[0][0] != ZERO
print("PASS: S^2=C != I, (ST)^3=C, U=(ST)^2, U^3=I")
print("PASS: rank(U-I)=12, rank((U-I)^2)=6; Jordan type J1^2 + J3^6")
print("S00 modulo the chosen prime:", S[0][0])
print("Global dimension modulo the chosen prime:", inverse(multiply(S[0][0], S[0][0])))

# The full ST/charge-conjugation scope check uses only these 20-dimensional
# data. In each C eigenspace choose e_i +/- e_(i*) on a two-element orbit.
assert ST == matrix_product(CONJUGATION, matrix_product(U, U))
for sign, expected in ((1, (13, 8, 4, 1, 0, 4)), (-1, (7, 4, 2, 1, 0, 2))):
    orbit = []
    for i, label in enumerate(LABEL):
        j = LABEL.index(label[::-1])
        if i < j:
            orbit.append((i, j))
        elif i == j and sign == 1:
            orbit.append((i, None))
    restricted = []
    for i, _ in orbit:
        row = []
        for j, other in orbit:
            entry = U[i][j]
            if other is not None:
                entry = add(entry, U[i][other] if sign == 1 else negate(U[i][other]))
            row.append(entry)
        restricted.append(row)
    size = len(orbit)
    difference = [[subtract(restricted[i][j], ONE if i == j else ZERO)
                   for j in range(size)] for i in range(size)]
    rank1 = matrix_rank(difference)
    rank2 = matrix_rank(matrix_product(difference, difference))
    counts = (size - 2 * rank1 + rank2, rank1 - 2 * rank2, rank2)
    assert (size, rank1, rank2, *counts) == expected
    print(f"PASS: C sign {sign:+}, dimension {size}, ranks {rank1},{rank2}; "
          f"J1,J2,J3 multiplicities {counts}")
