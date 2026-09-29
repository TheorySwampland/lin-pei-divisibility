"""Exact theta checks for A_(m^2-1)[m], m = 5, 7, 11.

Run: uv run python research/lin-pei-divisibility/work/seed_theta_check.py

Construction reference: Conway, The Sensual (Quadratic) Form (1997),
pp. 54--56, especially the A_n glue representatives on p. 55:
https://webhomes.maths.ed.ac.uk/~v1ranick/papers/conwaysens.pdf
Rank-48 independent theta reference (Kok Seng Chua, 2001):
https://oeis.org/A063517

Our derivation: adjoin lambda_m to A_(m^2-1); its norm is m-1 and
its discriminant class has order m, so for odd m the overlattice is
even unimodular. Coset t has minimum norm t(m-t), attained by
binom(m^2, mt) vectors. For these three m, only cosets whose minimum
equals the requested cutoff can contribute, so only their minima
are needed. All arithmetic is integral and uses the standard library.
P is normalized by theta_L = Delta^n P(j), j = E4^3 / Delta.
"""

from math import comb, factorial, isqrt


def root_shell(coordinates, degree):
    """Count integer coordinates with sum zero and squared norm 2*degree.

    Enumerate occupation numbers for each nonzero coordinate value,
    then count the placements by an exact multinomial coefficient.
    """
    bound = isqrt(2 * degree)
    values = tuple(v for v in range(-bound, bound + 1) if v)
    result = 0

    def visit(i, energy, coordinate_sum, occupied, denominator):
        nonlocal result
        if i == len(values):
            if energy == 2 * degree and coordinate_sum == 0:
                result += (
                    factorial(coordinates)
                    // factorial(coordinates - occupied)
                    // denominator
                )
            return
        value = values[i]
        for count in range((2 * degree - energy) // (value * value) + 1):
            visit(
                i + 1,
                energy + count * value * value,
                coordinate_sum + count * value,
                occupied + count,
                denominator * factorial(count),
            )

    visit(0, 0, 0, 0, 1)
    return result


def theta_coefficients(m):
    coordinates = m * m
    assert (coordinates - 1) % 24 == 0
    n = (coordinates - 1) // 24
    root = [root_shell(coordinates, degree) for degree in range(n + 1)]
    theta = root.copy()
    for t in range(1, m):
        minimum_degree = t * (m - t) // 2
        if minimum_degree <= n:
            # Higher shells in a glue coset are unnecessary for these m.
            assert minimum_degree == n
            theta[n] += comb(coordinates, m * t)
    return root, theta


def polynomial(theta):
    """Return descending coefficients of P(j), by triangular elimination."""
    n = len(theta) - 1

    def multiply(a, b):
        return [
            sum(a[i] * b[degree - i] for i in range(degree + 1))
            for degree in range(n + 1)
        ]

    def power(a, exponent):
        result = [1] + [0] * n
        for _ in range(exponent):
            result = multiply(result, a)
        return result

    e4 = [1] + [
        240 * sum(d**3 for d in range(1, k + 1) if k % d == 0)
        for k in range(1, n + 1)
    ]
    delta = [1] + [0] * n
    for k in range(1, n + 1):
        factor = [0] * (n + 1)
        for t in range(n // k + 1):
            factor[t * k] = (-1) ** t * comb(24, t)
        delta = multiply(delta, factor)
    delta = [0] + delta[:-1]
    remainder = theta.copy()
    coefficients = []
    for k in range(n + 1):
        coefficient = remainder[k]
        coefficients.append(coefficient)
        basis = multiply(power(e4, 3 * (n - k)), power(delta, k))
        remainder = [x - coefficient * y for x, y in zip(remainder, basis)]
    assert remainder == [0] * (n + 1)
    return coefficients


EXPECTED = {
    5: ([1, 600], [1, -120]),
    7: ([1, 2352, 1271256], [1, 912, -240456]),
    11: (
        [1, 14520, 50972460, 76868197560, 62990415312330, 34451001969814584],
        [1, 10920, 13704540, 480844440, -2608537026150, 36558611902824],
    ),
}


def main():
    for m, (expected_theta, expected_polynomial) in EXPECTED.items():
        root, theta = theta_coefficients(m)
        coefficients = polynomial(theta)
        assert theta == expected_theta
        assert coefficients == expected_polynomial
        assert coefficients[-1] % 48 == 24
        print(f"A_{m*m-1}[{m}], n={(m*m-1)//24}")
        print(f"  root theta: {root}")
        print(f"  glued theta: {theta}")
        print(f"  P, descending: {coefficients}")
        print(f"  P(0) mod 48: {coefficients[-1] % 48}")


if __name__ == "__main__":
    main()
