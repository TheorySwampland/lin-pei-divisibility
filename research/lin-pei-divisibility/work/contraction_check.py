# /// script
# dependencies = ["sympy"]
# ///

"""Exact checks for contraction-span.md; run with uv run <script>.

A basis label (p, q) means product(x(-r), r in p) product(y(-s), s in q).
The Heisenberg commutator form is orthonormal. Positive Fock norms agree
with the normalized invariant form on the even-oscillator states used here.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import product
from math import factorial, prod

import sympy as sp


def partitions(n, minimum=1):
    if n == 0:
        yield ()
    for first in range(minimum, n + 1):
        for tail in partitions(n - first, first):
            yield (first,) + tail


def fock_basis(weight):
    return [
        (p, q)
        for left in range(weight + 1)
        for p in partitions(left)
        for q in partitions(weight - left)
    ]


def multiply_series(left, right, bound):
    return [sum(left[index] * right[degree - index]
                for index in range(degree + 1))
            for degree in range(bound + 1)]


def moonshine_dimensions(bound):
    """Reconstruct qJ from E4^3 / product(1-q^m)^24 - 744q."""
    e4 = [1] + [240 * int(sp.divisor_sigma(degree, 3))
                for degree in range(1, bound + 1)]
    inverse_eta = [1] + [0] * bound
    euler = [1] + [0] * bound
    for mode in range(1, bound + 1):
        factor = [0] * (bound + 1)
        for multiplicity in range(bound // mode + 1):
            factor[mode * multiplicity] = int(sp.binomial(23 + multiplicity, 23))
        inverse_eta = multiply_series(inverse_eta, factor, bound)
        factor = [1] + [0] * bound
        factor[mode] = -1
        euler = multiply_series(euler, factor, bound)
    dimensions = multiply_series(
        multiply_series(multiply_series(e4, e4, bound), e4, bound),
        inverse_eta, bound,
    )
    dimensions[1] -= 744
    primary_dimensions = multiply_series(dimensions, euler, bound)
    primary_dimensions[0] -= 1
    primary_dimensions[1] += 1
    return dimensions, primary_dimensions


def virasoro_positive(mode, basis):
    """L(mode) on a momentum-zero rank-two Fock monomial."""
    result = defaultdict(lambda: sp.S.Zero)
    for color in range(2):
        parts = list(basis[color])
        for degree in set(parts):
            if degree > mode:
                target = parts.copy()
                target.remove(degree)
                target.append(degree - mode)
                label = list(basis)
                label[color] = tuple(sorted(target))
                result[tuple(label)] += degree * parts.count(degree)
        for first in range(1, mode):
            second = mode - first
            target = parts.copy()
            if first not in target:
                continue
            coefficient = first * target.count(first)
            target.remove(first)
            if second not in target:
                continue
            coefficient *= second * target.count(second)
            target.remove(second)
            label = list(basis)
            label[color] = tuple(target)
            result[tuple(label)] += sp.Rational(coefficient, 2)
    return {label: value for label, value in result.items() if value}


def apply_virasoro(mode, state):
    result = defaultdict(lambda: sp.S.Zero)
    for basis, coefficient in state.items():
        for target, value in virasoro_positive(mode, basis).items():
            result[target] += coefficient * value
    return {label: value for label, value in result.items() if value}


def fock_norm(basis):
    # Every displayed monomial has an even number of oscillators, so its
    # invariant norm equals the following positive Fock norm.
    return prod(
        prod(degree**multiplicity * factorial(multiplicity)
             for degree, multiplicity in Counter(parts).items())
        for parts in basis
    )


@cache
def derivative_coefficient(degree, mode):
    return (-1) ** (degree - 1) * sp.binomial(mode + degree - 1, degree - 1)


def zero_mode_on_grade_two(state):
    """Independent normal-order calculation, using derivative Heisenberg fields."""
    basis = fock_basis(2)
    position = {label: index for index, label in enumerate(basis)}
    matrix = sp.zeros(len(basis))
    for label, coefficient in state.items():
        fields = [(color, degree) for color in range(2) for degree in label[color]]
        if len(fields) > 4:
            continue
        for modes in product((-2, -1, 1, 2), repeat=len(fields)):
            if sum(modes) or sum(mode for mode in modes if mode > 0) > 2:
                continue
            field_coefficient = coefficient * prod(
                derivative_coefficient(degree, mode)
                for (_, degree), mode in zip(fields, modes)
            )
            if not field_coefficient:
                continue
            for column, incoming in enumerate(basis):
                parts = [list(incoming[0]), list(incoming[1])]
                value = field_coefficient
                for (color, _), mode in zip(fields, modes):
                    if mode > 0:
                        value *= mode * parts[color].count(mode)
                        if not value:
                            break
                        parts[color].remove(mode)
                if not value:
                    continue
                for (color, _), mode in zip(fields, modes):
                    if mode < 0:
                        parts[color].append(-mode)
                outgoing = tuple(tuple(sorted(part)) for part in parts)
                matrix[position[outgoing], column] += value
    return basis, matrix


WITNESS = {
    ((1,), (1, 1, 1, 1, 2)): 7,
    ((1,), (1, 1, 4)): -210,
    ((1,), (1, 2, 3)): 448,
    ((1,), (2, 2, 2)): -224,
    ((1,), (6,)): -8,
    ((2,), (1, 1, 1, 1, 1)): -7,
    ((2,), (1, 1, 3)): -28,
    ((2,), (5,)): 24,
    ((1, 1, 1), (1, 1, 2)): -210,
    ((1, 1, 1), (4,)): 126,
    ((3,), (1, 1, 2)): 28,
    ((3,), (4,)): -40,
    ((1, 1, 2), (1, 1, 1)): 210,
    ((1, 1, 2), (3,)): -252,
    ((4,), (1, 1, 1)): -14,
    ((4,), (3,)): 40,
    ((1, 1, 1, 1, 1), (2,)): -105,
    ((1, 1, 3), (2,)): 252,
    ((5,), (2,)): -24,
    ((1, 1, 1, 1, 2), (1,)): 105,
    ((1, 1, 4), (1,)): -126,
    ((6,), (1,)): 8,
}

# Direct Heisenberg expansion of u(-4)v, u=x(-1)^2-y(-1)^2, v=x(-1)y(-1).
PRODUCT = {
    ((1, 1, 4), (1,)): 2,
    ((1, 2, 3), (1,)): 2,
    ((1,), (1, 1, 4)): -2,
    ((1,), (1, 2, 3)): -2,
    ((6,), (1,)): 2,
    ((1,), (6,)): -2,
}


def main():
    assert all(sum(p) + sum(q) == 7 for p, q in WITNESS)
    assert all((len(p) + len(q)) % 2 == 0 for p, q in WITNESS)
    for mode in range(1, 8):
        assert not apply_virasoro(mode, WITNESS), mode
    norm = sum(coefficient**2 * fock_norm(label)
               for label, coefficient in WITNESS.items())
    pairing = sum(coefficient * PRODUCT.get(label, 0) * fock_norm(label)
                  for label, coefficient in WITNESS.items())
    assert norm == 11377920
    assert pairing == -3840

    basis, matrix = zero_mode_on_grade_two(WITNESS)
    vector_u = sp.Matrix([int(label == ((1, 1), ())) - int(label == ((), (1, 1)))
                          for label in basis])
    vector_v = sp.Matrix([int(label == ((1,), (1,))) for label in basis])
    gram = sp.diag(*(fock_norm(label) for label in basis))
    assert (vector_v.T * gram * matrix * vector_u)[0] == 3840
    assert matrix.T * gram + gram * matrix == sp.zeros(len(basis))
    assert sp.trace(matrix * matrix) < 0
    even_index = [index for index, label in enumerate(basis)
                  if sum(map(len, label)) % 2 == 0]
    even_matrix = matrix.extract(even_index, even_index)
    even_squared_trace = sp.trace(even_matrix * even_matrix)
    assert even_squared_trace == -7372800

    dimensions, primary_dimensions = moonshine_dimensions(7)
    assert dimensions == [1, 0, 196884, 21493760, 864299970,
                          20245856256, 333202640600, 4252023300096]
    dim_primary_seven = primary_dimensions[7]
    dim_orthogonal = dimensions[2] * (dimensions[2] - 1) // 2
    assert dim_primary_seven == 3898575000125 > 2 * dim_orthogonal

    x = sp.symbols("x")
    for weight in (1, 3, 7, 13, 19):
        coefficient = sp.expand(
            sp.series(sp.log(1 + x), x, 0, 2 * weight).removeO()
            * (1 + x) ** (weight - 1)
        ).coeff(x, 2 * weight - 1)
        assert coefficient == (-1) ** (weight - 1) * sp.Rational(
            factorial(weight - 1) ** 2, factorial(2 * weight - 1)
        )

    # CT(E2 H(j))=0, determined by the two polar terms and q^0 term.
    ct_j_squared = 744**2 + 2 * 196884
    ct_h = ct_j_squared - 1464 * 744 + 142560
    assert ct_h - 24 * (24 + 3) == 0

    print("All positive Virasoro modes annihilate the weight-seven witness.")
    print(f"Norm={norm}; pairing={pairing}; direct zero-mode matrix entry=3840.")
    print(f"Even Fock grade-two squared trace={even_squared_trace}.")
    print(f"dim P7={dim_primary_seven}; dim so(V2)={dim_orthogonal}.")
    print("Vacuum coefficient and modular polynomial identities verified exactly.")


if __name__ == "__main__":
    main()
