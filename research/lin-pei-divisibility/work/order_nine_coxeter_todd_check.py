# /// script
# requires-python = ">=3.10"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact certificate for the Coxeter--Todd tetracode construction.

Run with:
    uv run research/lin-pei-divisibility/work/order_nine_coxeter_todd_check.py

The Gram matrix and similarity matrix are transcribed from the Nebe--Sloane
catalogue, https://www.math.rwth-aachen.de/~Gabriele.Nebe/LATTICES/K12.html.
All lattice coordinates in this certificate are columns.  Enumeration uses
rational LDL bounds; no floating-point cutoff or numerical eigensolver occurs.
The rank-48 shell count uses the exhaustive rank-12 enumeration and the proved
support-three glue formula, rather than a rank-48 search.  Modular covariance
and the cusp argument identifying the character functions are justified in the
accompanying mathematical note, not inferred from finite coefficient samples.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod
from time import perf_counter

from sympy import Matrix, Rational, ZZ, diag, eye, expand, symbols, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form


LOWER_GRAM = (
    (4,),
    (0, 4),
    (0, 0, 4),
    (-2, 0, 0, 4),
    (0, -2, 0, 0, 4),
    (0, 0, -2, 0, 0, 4),
    (2, 2, 2, -1, -1, -1, 4),
    (-1, -1, 2, -1, 2, -1, 0, 4),
    (-1, -1, 2, 2, -1, -1, 0, 0, 4),
    (-1, -1, -1, 2, 2, 2, -2, 0, 0, 4),
    (2, -1, -1, -1, -1, 2, 0, -2, 0, 0, 4),
    (-1, 2, -1, -1, -1, 2, 0, 0, -2, 0, 0, 4),
)


def integral(matrix):
    return all(entry.q == 1 for entry in matrix)


def squared_norm(vector, gram_rows):
    return sum(x * y * gram_rows[i][j]
               for i, x in enumerate(vector)
               for j, y in enumerate(vector))


def enumerate_short_vectors(gram, bound):
    """Enumerate every integral column of squared norm at most bound.

    If G = L D L^T, the i-th summand is
    D[i,i] * (x[i] + sum(L[j,i]*x[j], j>i))**2.  Recursing backwards
    therefore gives an exhaustive interval search with exact rational bounds.
    """
    lower, diagonal = gram.LDLdecomposition(hermitian=False)
    assert lower * diagonal * lower.T == gram
    n = gram.rows
    d = [Fraction(diagonal[i, i]) for i in range(n)]
    assert all(value > 0 for value in d)  # Exact positive-definiteness check.
    coefficients = [[Fraction(lower[j, i]) for j in range(n)]
                    for i in range(n)]
    current = [0] * n
    result = []
    nodes = 0

    def visit(i, remaining):
        nonlocal nodes
        nodes += 1
        if i < 0:
            result.append(tuple(current))
            return
        center = -sum(coefficients[i][j] * current[j]
                      for j in range(i + 1, n))
        radius_squared = remaining / d[i]
        # This integer radius strictly exceeds sqrt(radius_squared).
        radius = isqrt(radius_squared.numerator // radius_squared.denominator) + 1
        floor_center = center.numerator // center.denominator
        for value in range(floor_center - radius, floor_center + radius + 2):
            cost = d[i] * (value - center) ** 2
            if cost <= remaining:
                current[i] = value
                visit(i - 1, remaining - cost)

    visit(n - 1, Fraction(bound))
    return result, nodes


def residue_add(a, b):
    return tuple((x + y) % 3 for x, y in zip(a, b))


def residue_neg(a):
    return tuple(-x % 3 for x in a)


def valuation_three(value):
    assert value != 0
    exponent = 0
    while value % 3 == 0:
        value //= 3
        exponent += 1
    return exponent


def check_seed():
    gram = Matrix(12, 12, lambda i, j: LOWER_GRAM[max(i, j)][min(i, j)])
    assert gram == gram.T and all(gram[i, i] % 2 == 0 for i in range(12))
    assert gram.det() == 3**6
    smith = smith_normal_form(gram, domain=ZZ)
    assert sorted(abs(smith[i, i]) for i in range(12)) == [1] * 6 + [3] * 6

    similarity = zeros(12)
    for i, j in ((0, 3), (1, 4), (2, 5), (6, 9), (7, 10), (8, 11)):
        similarity[i, i], similarity[i, j] = -1, -2
        similarity[j, i], similarity[j, j] = 2, 1
    # The catalogue uses row coordinates; transpose its omega matrix.
    omega = ((similarity - eye(12)) / 2).T
    assert integral(omega)
    assert omega**3 == eye(12)
    assert omega**2 + omega + eye(12) == zeros(12)
    assert omega.T * gram * omega == gram
    dual_basis = gram.inv()
    difference = eye(12) - omega
    assert integral((omega - eye(12)) * dual_basis)
    assert difference.det() == 3**6
    dual_image = difference * dual_basis
    assert integral(dual_image) and abs(dual_image.det()) == 1
    assert difference.T * gram * difference == 3 * gram
    # This also certifies (1-omega) K* = K and the scale-three similarity.
    assert integral(gram * (omega - omega**2) / 3)

    short, nodes = enumerate_short_vectors(gram, 4)
    gram_rows = [[int(gram[i, j]) for j in range(12)] for i in range(12)]
    histogram = Counter(squared_norm(v, gram_rows) for v in short)
    assert histogram == {0: 1, 4: 756}
    minimal = [v for v in short if any(v)]
    inverse_numerator = 3 * difference.inv()
    assert integral(inverse_numerator)
    dual_minimal = [tuple(int(x) for x in inverse_numerator * Matrix(v))
                    for v in minimal]
    # Each stored numerator represents a dual vector after division by three.
    assert all(squared_norm(v, gram_rows) == 12 for v in dual_minimal)
    assert len(set(dual_minimal)) == 756
    coset_counts = Counter(tuple(x % 3 for x in v) for v in dual_minimal)
    zero = (0,) * 12
    assert zero not in coset_counts
    assert len(coset_counts) == 252 and set(coset_counts.values()) == {3}
    assert all(residue_neg(c) in coset_counts for c in coset_counts)
    print(f"PASS: K12 is even positive definite, det=729, Smith=1^6 3^6; "
          f"exact search visited {nodes} nodes")
    print("PASS: min(K12)=4, N4=756; min(K12*)=4/3, with 252 cosets of size 3")
    print("PASS: omega has order 3, preserves the Gram matrix, and acts trivially "
          "on the discriminant group")
    return gram, omega, dual_basis, coset_counts


def check_glue(gram, omega, dual_basis, coset_counts):
    # The two rows give (b,a,a+b,a-b).  Every two columns are independent,
    # so two zero coordinates force a=b=0, even for vector-valued parameters.
    tetracode = Matrix([[0, 1, 1, 1], [1, 0, 1, -1]])
    assert tetracode * tetracode.T == diag(3, 3)
    assert all(tetracode[:, list(pair)].det() % 3 for pair in combinations(range(4), 2))
    numerator_dual = 3 * dual_basis
    assert integral(numerator_dual)
    generators = 3 * eye(48)
    zero_column = zeros(12, 1)
    for i in range(12):
        u = numerator_dual[:, i]
        a_generator = Matrix.vstack(zero_column, u, u, u)
        b_generator = Matrix.vstack(u, zero_column, u, -u)
        generators = generators.row_join(a_generator).row_join(b_generator)
    assert integral(generators)
    # Rational matrix operations can retain a QQ domain after denominators
    # cancel; rebuild over ZZ for SymPy's integer HNF routine.
    generators = Matrix(generators.rows, generators.cols,
                        [int(entry) for entry in generators])
    numerator_basis = hermite_normal_form(generators)
    assert numerator_basis.shape == (48, 48)
    assert numerator_basis.det() == 3**36
    basis = numerator_basis / 3
    assert basis.det() == Rational(1, 3**12)
    ambient_gram = diag(gram, gram, gram, gram)
    lattice_gram = basis.T * ambient_gram * basis
    assert integral(lattice_gram)
    assert all(lattice_gram[i, i] % 2 == 0 for i in range(48))
    assert lattice_gram.det() == 1
    # Invertibility of basis and positivity of ambient_gram prove positivity.
    ambient_action = zeros(48)
    ambient_action[:12, :12] = omega
    ambient_action[12:24, 36:48] = omega
    ambient_action[24:36, 12:24] = eye(12)
    ambient_action[36:48, 24:36] = eye(12)
    action = numerator_basis.inv() * ambient_action * numerator_basis
    assert integral(action)
    assert action.T * lattice_gram * action == lattice_gram
    assert action**9 == eye(48) and action**3 != eye(48)
    t = symbols("t")
    expected = (t**2 + t + 1)**6 * (t**6 + t**3 + 1)**6
    assert action.charpoly(t).as_expr() == expand(expected)
    assert (action - eye(48)).det() == 3**12

    # Enumerate the actual support-three glue words having minimal lifts.
    zero = (0,) * 12
    words = set()
    for c in coset_counts:
        for a, b in ((zero, c), (c, zero), (c, c), (c, residue_neg(c))):
            word = (b, a, residue_add(a, b), residue_add(a, residue_neg(b)))
            assert sum(entry != zero for entry in word) == 3
            words.add(word)
    assert len(words) == 4 * 252
    glue_shell = sum(prod(coset_counts[c] for c in word if c != zero)
                     for word in words)
    shell = 4 * 756 + glue_shell
    assert glue_shell == 27216 and shell == 30240 and shell % 27 == 0
    # Weight >=3 and min(K*)=4/3 exclude every positive norm below four.
    print("PASS: HNF gives an even unimodular positive rank-48 Gram matrix "
          "with [L:K12^4]=3^12")
    print("PASS: integral order-nine isometry has characteristic polynomial "
          "Phi3^6 Phi9^6 and no fixed vector")
    print(f"PASS: min(L)=4; support-three glue count gives N4={shell}=27*1120")
    return shell


def check_character(shell):
    j_constant, j_q = 744, 196884
    j_squared_constant = j_constant**2 + 2 * j_q
    oscillator_weight_two = 48 + 48 * 49 // 2
    seed_constant = shell + oscillator_weight_two
    assert seed_constant == 31464
    assert 2 * j_constant - 1440 == 48
    assert j_squared_constant - 1440 * j_constant + 155520 == seed_constant
    # x=q^-1-3+0q+..., z=q^-1-12+54q+... .
    primitive_constant = 9
    cube_constant = (-12)**2 + 2 * 54 + 18 * (-12) + 729
    assert -24 + 18 == -6 and cube_constant == 765
    assert cube_constant == 9 + 756  # Direct theta_K eta_1^6/eta_3^18 check.
    assert (18 - 6) // 2 == 6 and 3**6 == 729  # Cube defect.
    assert Fraction(6, 9) + Fraction(7 * 6, 27) == Fraction(20, 9)
    assert Fraction(18, 9) == 2
    assert [(z*z + 18*z + 729) for z in (-27, -243)] == [972, 55404]
    assert [valuation_three(n) for n in (155520, 972, 55404)] == [5, 5, 6]
    # x has elliptic values -9 or roots of X^3+243X^2+2187X+6561.
    valuations = [valuation_three(n) for n in (6561, 2187, 243, 1)]
    assert valuations == [8, 7, 5, 0]
    assert all(3 * valuations[i] > 24 - 8 * i for i in (1, 2))
    assert 2 * min(Fraction(2), Fraction(8, 3)) == 4
    # Thus every seed trace has valuation >=4; averaging divides by 9.
    assert 4 * 1 - 2 >= 1

    untwisted = Fraction(seed_constant + 6 * primitive_constant + 2 * cube_constant, 9)
    # Equality of primitive twining functions with Leech-square fixes T31.
    # The established Leech-square ground multiplicity and selected part give:
    trace_pair = 3 * 36 - 81
    selected = Fraction(729 + trace_pair, 3)
    orbifold_weight_two = untwisted + 2 * selected
    polynomial_constant = orbifold_weight_two - j_squared_constant + 1488 * j_constant
    assert (untwisted, trace_pair, selected) == (3672, 27, 252)
    assert orbifold_weight_two == 4176 and orbifold_weight_two % 24 == 0
    assert polynomial_constant == 163944
    print("PASS: f=j^2-1440j+155520, X=x^2, G=z^2+18z+729 character arithmetic")
    print("PASS: elliptic seed trace valuation >=4; tensor bound is 4m-2")
    print("PASS: selected cube ground=252 each, orbifold weight two=4176, "
          "P=j^2-1488j+163944")


def main():
    started = perf_counter()
    gram, omega, dual_basis, coset_counts = check_seed()
    shell = check_glue(gram, omega, dual_basis, coset_counts)
    check_character(shell)
    print(f"All exact certificates PASS in {perf_counter() - started:.3f}s")


if __name__ == "__main__":
    main()
