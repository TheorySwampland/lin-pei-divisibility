"""Exact coefficient checks for virasoro-arithmetic.md.

Run with: uv run --with sympy python <this-file>
The all-grade lattice and every-weight claims are proved in the note.
"""

import sympy as sp


def main():
    c, x, m = sp.symbols("c x m")
    a = sp.Matrix([[10, 6], [0, 0]])
    b = sp.Matrix([[0, 0], [6, c + 8]])
    gram = sp.Matrix([[5 * c, 3 * c], [3 * c, c * (c + 8) / 2]])
    commutator = a * b - b * a
    assert commutator == sp.Matrix([[36, 6 * (c + 8)], [-60, -36]])
    assert sp.simplify(commutator.T * gram + gram * commutator) == sp.zeros(2)
    assert sp.expand(sp.trace(commutator**2)) == -144 * (5 * c + 22)

    kappas = {}
    for r in range(2, 10):
        # Independent extraction from the coordinate-change residue for L[-r].
        series = sp.series((1 + x) * (sp.log(1 + x) / x) ** (1 - r),
                           x, 0, r).removeO().expand()
        coefficients = {j: series.coeff(x, r - j) for j in range(2, r + 1)}
        energy = sum(
            coefficient * (-1) ** (j - 2)
            * sp.prod(m + z for z in range(2, j)) / sp.factorial(j - 2)
            for j, coefficient in coefficients.items()
        )
        assert sp.expand(energy - (-m) ** (r - 2) / sp.factorial(r - 2)) == 0
        if r == 2:
            continue
        power = 2 * r - 4
        prefactor = sp.Rational((-1) ** (r - 2), sp.factorial(r - 2) ** 2)
        u_matrix = (c + 2) * a + 2 * b
        v_matrix = 2 * prefactor * ((1 + c * 4**power / 2) * a + 2**power * b)
        kappa = 4 * prefactor * (2**power - 1) * (1 - c * 2 ** (power - 1))
        assert sp.simplify(u_matrix * v_matrix - v_matrix * u_matrix
                           - kappa * commutator) == sp.zeros(2)
        kappas[r] = sp.factor(kappa)

    assert sp.expand(kappas[3] - 12 * (2 * c - 1)) == 0
    assert sp.expand(kappas[5] - 7 * (32 * c - 1)) == 0
    print("Bracket coordinate coefficient checked for r=2,...,9.")
    print("Grade-four commutator, invariant transpose, and squared trace checked.")
    print(f"Weight 9 coefficient: {kappas[3]}")
    print(f"Weight 13 coefficient: {kappas[5]}")


if __name__ == "__main__":
    main()
