"""Exact finite checks for lattice-shell-parity.md; no dependencies required."""

from math import isqrt


def mul(left, right, limit):
    return [
        sum(left[j] * right[k - j] for j in range(k + 1))
        for k in range(limit + 1)
    ]


def power(series, exponent, limit):
    result = [1] + [0] * limit
    factor = series[:]
    while exponent:
        if exponent & 1:
            result = mul(result, factor, limit)
        factor = mul(factor, factor, limit)
        exponent //= 2
    return result


def inverse(series, limit):
    assert series[0] == 1
    result = [1] + [0] * limit
    for k in range(1, limit + 1):
        result[k] = -sum(series[j] * result[k - j] for j in range(1, k + 1))
    return result


def euler_power(colors, limit):
    """Return coefficients of phi(q)^(-colors), using an exact recurrence."""
    sigma = [0] * (limit + 1)
    for divisor in range(1, limit + 1):
        for multiple in range(divisor, limit + 1, divisor):
            sigma[multiple] += divisor
    result = [1] + [0] * limit
    for k in range(1, limit + 1):
        numerator = colors * sum(sigma[j] * result[k - j] for j in range(1, k + 1))
        assert numerator % k == 0
        result[k] = numerator // k
    return result


def weight(n, degree, partition):
    k, residue = divmod(degree, 8)

    def p(index):
        return partition[index] if index >= 0 else 0

    if residue == 0:
        return (
            p(k)
            + (2 * n + 2) * sum(p(k - a * a) for a in range(1, isqrt(k) + 1))
            - 2 * n * sum(p(k - 2 * a * a) for a in range(1, isqrt(k // 2) + 1))
        )
    if residue == 2:
        return 4 * sum(p(k - a * (a + 1)) for a in range(isqrt(k) + 1))
    if residue == 4:
        return (4 - 2 * n) * sum(
            p(k - 2 * a * (a + 1)) for a in range(isqrt(k // 2) + 1)
        )
    return 0


def check_weight():
    comparisons = 0
    for n in range(1, 102, 2):
        limit = n + 8
        exact = euler_power(24 * n, limit)
        partition = euler_power(3 * n, limit // 8)
        for degree, coefficient in enumerate(exact):
            assert (coefficient - weight(n, degree, partition)) % 8 == 0
            comparisons += 1
    return comparisons


def check_lagrange():
    """Use theta=E4^(3(n-l))*Delta^l, whose j-polynomial constant is known."""
    comparisons = 0
    for n in range(1, 16, 2):
        e4 = [1] + [240 * sum(d**3 for d in range(1, k + 1) if k % d == 0)
                    for k in range(1, n + 1)]
        de4 = [k * coefficient for k, coefficient in enumerate(e4)]
        logarithmic = mul(de4, inverse(e4, n), n)
        denominator = euler_power(24 * n, n)
        for ell in range(n + 1):
            theta_unit = mul(power(e4, 3 * (n - ell), n), euler_power(-24 * ell, n), n)
            theta = [0] * ell + theta_unit[: n + 1 - ell]
            derivative = [k * coefficient for k, coefficient in enumerate(theta)]
            first = mul(derivative, denominator, n)[n]
            correction = mul(mul(theta, logarithmic, n), denominator, n)[n]
            expected = int(ell == n)
            assert first - 3 * n * correction == n * expected
            assert first % n == 0
            assert (expected - first // n) % 720 == 0
            comparisons += 1
    return comparisons


if __name__ == "__main__":
    print(f"Euler weight comparisons passed: {check_weight()}")
    print(f"Exact Lagrange basis checks passed: {check_lagrange()}")
