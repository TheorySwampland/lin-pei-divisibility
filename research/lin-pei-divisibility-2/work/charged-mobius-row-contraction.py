"""Exact coefficient certificate for the charged Mobius row formula.

Compare the integral sl2 commutation formula with a separate rational
decomposition into quasiprimary descendants. This is an algebra identity
check, not a scan of VOAs or a proof of arithmetic integrality.
"""

from fractions import Fraction
from math import comb


def choose(n: int, k: int) -> int:
    return comb(n, k) if 0 <= k <= n else 0


def skew_coefficient(h: int, n: int, j: int) -> int:
    return (-1) ** (h - j) * choose(n - 1 - j, h - 1 - j)


def integral_coefficient(h: int, n: int, ell: int) -> int:
    """Coefficient of G_ell from integral divided sl2 commutation."""
    coefficient = (
        2 * skew_coefficient(h, n, ell) * choose(h + n - 1, n - ell)
    )
    for j in range(ell, h):
        for k in range(ell, h):
            coefficient += (
                skew_coefficient(h, n, j)
                * skew_coefficient(h, n, k)
                * choose(h + j - 1, j - ell)
                * choose(h + k - 1, k - ell)
                * choose(3 * n + ell - 1, n - j - k + ell)
            )
    return coefficient


def descendant_coefficient(h: int, n: int, j: int, ell: int) -> Fraction:
    """Coefficient of T^[j-ell] v_ell in q_j, from L1 covariance."""
    result = Fraction(1)
    for r in range(j - ell):
        result *= Fraction(h + ell + r, 2 * n + 2 * ell + r)
    return result


def orthogonal_coefficients(h: int, n: int) -> list[Fraction]:
    """Expand the independently orthogonalized norm correction in G."""
    # norms[ell] is the formal norm of v_ell, as a vector in G_0,...,G_{h-1}.
    norms: list[list[Fraction]] = []
    for ell in range(h):
        norm = [Fraction(int(i == ell)) for i in range(h)]
        for i in range(ell):
            factor = (
                descendant_coefficient(h, n, ell, i) ** 2
                * choose(2 * n + ell + i - 1, ell - i)
            )
            norm = [a - factor * b for a, b in zip(norm, norms[i])]
        norms.append(norm)

    result = [Fraction(0) for _ in range(h)]
    for ell in range(h):
        e = sum(
            (
                skew_coefficient(h, n, j)
                * descendant_coefficient(h, n, j, ell)
                * choose(n - ell, n - j)
                for j in range(ell, h)
            ),
            Fraction(0),
        )
        factor = (
            2 * e * choose(h + n - 1, n - ell)
            + e**2 * choose(3 * n + ell - 1, n - ell)
        )
        result = [a + factor * b for a, b in zip(result, norms[ell])]
    return result


def main() -> None:
    cases = 0
    for h in range(1, 7):
        for n in range(h, h + 7):
            integral = [integral_coefficient(h, n, ell) for ell in range(h)]
            orthogonal = orthogonal_coefficients(h, n)
            assert integral == orthogonal, (h, n, integral, orthogonal)
            cases += 1

            q = choose(3 * n - 1, n)
            if h == 1:
                assert integral == [q - 2]
            if h == 2:
                s = choose(3 * n, n - 1)
                old_constant = q * (n - 2) ** 2 - Fraction(2 * s, n) + 2 * (n**2 - 1)
                assert integral == [old_constant, s - n * (n + 1)]

    print(f"PASS: {cases} exact Mobius-row comparisons, including both known low rows.")
    print("Scope: coefficients only; physical coevaluations and their conductors are retained.")


if __name__ == "__main__":
    main()
