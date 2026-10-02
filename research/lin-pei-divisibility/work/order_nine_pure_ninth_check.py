# /// script
# requires-python = ">=3.10"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact certificate for the pure-ninth-root seed and the rank-168 example.

Run with:
    uv run research/lin-pei-divisibility/work/order_nine_pure_ninth_check.py

The frozen order_nine_coxeter_todd_check.py is an explicit read-only dependency:
its exact Gram matrix, exhaustive minimal-vector enumeration, and tetracode
shell count certify the underlying rootless rank-48 lattice.  This script adds
the new pure Phi9 action, the actual rank-168 lattice and fixed lattices, and an
independent integer Euler-product calculation of the critical coefficient.

A1 and A2 below are the first two ROW AUTO matrices in the Nebe--Sloane entry:
https://www.math.rwth-aachen.de/~Gabriele.Nebe/LATTICES/K12.html
The word W=A1**3*A2*A1*A2 acts on rows; its transpose acts on columns.
No network access or floating-point arithmetic is used by the certificate.
"""

from fractions import Fraction
from math import comb
import sys
from time import perf_counter

# Importing the frozen dependency must not create a bytecode artifact beside it.
sys.dont_write_bytecode = True

from sympy import Matrix, diag, eye, expand, kronecker_product, symbols, zeros
from sympy.matrices.normalforms import hermite_normal_form

from order_nine_coxeter_todd_check import check_glue, check_seed


A1 = Matrix([
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 0, 0, 1, -1, -1, 0, 1, -1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
    [1, -1, -1, 0, 0, 0, 1, 0, 1, 0, -1, 1],
    [0, 0, 0, 0, 0, -1, 0, 0, 0, 1, 1, 1],
    [0, 0, 0, 0, -1, 0, 0, 1, -1, 1, 0, -1],
    [0, 0, 0, 0, -1, -1, 0, 0, 0, 1, 0, 0],
    [0, 0, -1, 0, 0, 0, 1, 1, 1, 0, 0, 0],
    [0, -1, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1],
    [0, -1, -1, 0, 0, 0, 1, 0, 0, 0, 0, 0],
])

A2 = Matrix([
    [-2, 0, 0, 0, 0, 0, 1, 0, -1, 0, 1, -1],
    [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    [0, 0, 2, 0, 0, 0, -1, -1, -1, 0, 0, 0],
    [0, 0, 0, -2, 0, 0, 0, -1, 1, 1, -1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0, 2, 0, 0, 0, -1, -1, -1],
    [-1, 1, 1, 0, 0, 0, 0, 0, -1, 0, 1, -1],
    [1, 0, 1, 1, 0, 0, -1, 0, -1, 0, 0, 0],
    [0, 0, 1, -1, 0, 0, -1, -1, 0, 0, -1, 0],
    [0, 0, 0, -1, 1, 1, 0, -1, 1, 0, -1, 0],
    [-1, 0, 0, 0, 0, 1, 0, 0, 0, -1, 0, -1],
    [1, 0, 0, 1, 0, 1, 0, 1, 0, -1, 0, 0],
])


def integral(matrix):
    return all(entry.q == 1 for entry in matrix)


def check_pure_seed():
    gram, omega, dual_basis, coset_counts = check_seed()
    shell = check_glue(gram, omega, dual_basis, coset_counts)
    assert shell == 30240
    assert A1 * gram * A1.T == gram
    assert A2 * gram * A2.T == gram
    row_action = A1**3 * A2 * A1 * A2
    action12 = row_action.T
    assert integral(action12)
    assert action12.T * gram * action12 == gram
    assert action12**6 + action12**3 + eye(12) == zeros(12)
    assert action12**9 == eye(12) and action12**3 != eye(12)
    t = symbols("t")
    phi9 = t**6 + t**3 + 1
    assert action12.charpoly(t).as_expr() == expand(phi9**2)

    # Numerators of generators of K^4 plus (0,a,a,a) and (b,0,b,-b),
    # for a,b in K*: the actual lattice is the numerator span divided by 3.
    generators = 3 * eye(48)
    zero_column = zeros(12, 1)
    numerator_dual = 3 * dual_basis
    assert integral(numerator_dual)
    for i in range(12):
        u = numerator_dual[:, i]
        generators = generators.row_join(Matrix.vstack(zero_column, u, u, u))
        generators = generators.row_join(Matrix.vstack(u, zero_column, u, -u))
    assert integral(generators)
    generators = Matrix(48, 72, [int(entry) for entry in generators])
    basis = hermite_normal_form(generators) / 3
    gram48 = basis.T * diag(gram, gram, gram, gram) * basis
    action48 = basis.inv() * diag(action12, action12, action12, action12) * basis
    assert integral(gram48) and integral(action48)
    assert all(gram48[i, i] % 2 == 0 for i in range(48))
    assert gram48.det() == 1
    assert action48.T * gram48 * action48 == gram48
    assert action48**6 + action48**3 + eye(48) == zeros(48)
    assert action48**9 == eye(48) and action48**3 != eye(48)
    assert action48.charpoly(t).as_expr() == expand(phi9**8)
    # The lattice is exactly the previously certified rootless tetracode lattice.
    print("PASS: W=A1^3 A2 A1 A2 is an exact K12 isometry with char Phi9^2")
    print("PASS: diagonal W preserves the rank-48 HNF lattice, with char Phi9^8")
    return gram48, action48


def check_rank168(gram48, action48):
    # E8 Dynkin graph with arms of lengths 2,4,1 about vertex 2.
    e8 = 2 * eye(8)
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 7)):
        e8[i, j] = e8[j, i] = -1
    lower, diagonal = e8.LDLdecomposition(hermitian=False)
    assert lower * diagonal * lower.T == e8
    assert all(diagonal[i, i] > 0 for i in range(8))
    assert e8.det() == 1 and all(e8[i, i] % 2 == 0 for i in range(8))
    cycle9 = Matrix(9, 9, lambda i, j: int(i == (j + 1) % 9))
    regular = kronecker_product(cycle9, eye(8))
    gram = diag(*([e8] * 9), gram48, gram48)
    action = diag(regular, action48, action48)
    assert gram.shape == action.shape == (168, 168)
    assert integral(gram) and integral(action)
    assert gram.det() == 1
    assert all(gram[i, i] % 2 == 0 for i in range(168))
    assert action.T * gram * action == gram
    assert action**9 == eye(168) and action**3 != eye(168)
    t = symbols("t")
    expected = (t - 1)**8 * (t*t + t + 1)**8 * (t**6 + t**3 + 1)**24
    assert action.charpoly(t).as_expr() == expand(expected)

    fixed_basis = Matrix.vstack(*([eye(8)] * 9), zeros(96, 8))
    assert action * fixed_basis == fixed_basis
    assert fixed_basis.T * gram * fixed_basis == 9 * e8
    # A cyclic permutation fixes precisely its diagonal, and the two other
    # blocks have no eigenvalue 1.  Thus this is the entire integral fixed lattice.
    cube_fixed_basis = zeros(168, 24)
    for i in range(9):
        cube_fixed_basis[8*i:8*i+8, 8*(i % 3):8*(i % 3)+8] = eye(8)
    assert action**3 * cube_fixed_basis == cube_fixed_basis
    assert cube_fixed_basis.T * gram * cube_fixed_basis == diag(3*e8, 3*e8, 3*e8)
    r, s, t_multiplicity, n = 8, 8, 24, 7
    assert r + 2*s + 6*t_multiplicity == 24*n
    rho = Fraction(3*s + 7*t_multiplicity, 27)
    cube_rho = Fraction(t_multiplicity, 3)
    assert rho == Fraction(64, 9) and 9*rho == 64
    assert rho > n and cube_rho == 8 > n
    assert t_multiplicity > r == s and n % 3 != 0
    # Only the E8 factors contain roots.  Their nine-cycle preserves a chosen
    # simple-root system and has order 9 on root components.  The rootless
    # complement has trivial Weyl group, so the entire action lies in H_Delta.
    print("PASS: actual even unimodular rank-168 lattice, profile (8,8,24)")
    print("PASS: full fixed lattice is E8(9)=3E8; cube-fixed lattice is E8(3)^3")
    print("PASS: standard lift is type zero; primitive/cube weights 64/9 and 8 exceed 7")


BOUND = 7


def multiply(a, b):
    result = [0] * (BOUND + 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b[:BOUND + 1 - i]):
            result[i + j] += x * y
    return result


def power(a, exponent):
    result = [1] + [0] * BOUND
    for _ in range(exponent):
        result = multiply(result, a)
    return result


def eisenstein_four(d=1):
    result = [1] + [0] * BOUND
    for k in range(1, BOUND // d + 1):
        result[d*k] = 240 * sum(j**3 for j in range(1, k + 1) if k % j == 0)
    return result


def euler_product(exponents):
    """Truncate prod_d prod_{j>=1}(1-q^(d*j))^exponents[d], exactly."""
    result = [1] + [0] * BOUND
    for d, exponent in exponents.items():
        for degree in range(d, BOUND + 1, d):
            factor = [0] * (BOUND + 1)
            for k in range(BOUND // degree + 1):
                if exponent < 0:
                    value = comb(-exponent + k - 1, k)
                else:
                    value = (-1)**k * comb(exponent, k) if k <= exponent else 0
                factor[k*degree] = value
            result = multiply(result, factor)
    return result


def check_critical_coefficient():
    # j=q^-1 J and f48=q^-2 F.  The lattice character is j^3*f48^2.
    j_unit = multiply(power(eisenstein_four(), 3), euler_product({1: -24}))
    f_unit = power(j_unit, 2)
    for k in range(1, BOUND + 1):
        f_unit[k] -= 1440 * j_unit[k - 1]
    f_unit[2] += 155520
    assert j_unit[:3] == [1, 744, 196884]
    assert f_unit[:3] == [1, 48, 31464]
    lattice_unit = multiply(power(j_unit, 3), power(f_unit, 2))
    untwisted = lattice_unit[BOUND]
    # All three series below start at q^-7, so their constants need q^7 only.
    primitive = multiply(eisenstein_four(9), euler_product({3: 16, 9: -24}))[BOUND]
    cube = multiply(power(eisenstein_four(3), 3), euler_product({1: 48, 3: -72}))[BOUND]
    assert untwisted == 273763040247727612416
    assert primitive == 0 and cube == 86387040
    assert untwisted % 27 == cube % 27 == 0
    numerator = untwisted + 6*primitive + 2*cube
    assert numerator % 9 == 0
    orbifold = numerator // 9
    assert orbifold == 30418115583100042944
    assert orbifold == 24 * 1267421482629168456
    eisenstein_two = [1] + [
        -24 * sum(d for d in range(1, k + 1) if k % d == 0)
        for k in range(1, BOUND + 1)
    ]
    weighted_constant = multiply(eisenstein_two, lattice_unit)[BOUND]
    assert weighted_constant == 261965431524896870400
    assert weighted_constant == 108 * 2425605847452748800
    print(f"PASS: critical untwisted coefficient={untwisted}")
    print(f"PASS: primitive twining constant={primitive}; cube constant={cube}")
    print(f"PASS: orbifold critical dimension={orbifold}=24*1267421482629168456")
    print(f"PASS: CT(E2*Z_L)={weighted_constant}=108*2425605847452748800")


def main():
    started = perf_counter()
    gram48, action48 = check_pure_seed()
    check_rank168(gram48, action48)
    check_critical_coefficient()
    print(f"All pure-ninth-root certificates PASS in {perf_counter() - started:.3f}s")


if __name__ == "__main__":
    main()
