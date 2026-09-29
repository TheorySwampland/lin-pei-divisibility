"""Exact checks for modular-route.md; execute with uv run <this-file>."""

from math import gcd


def multiply(a: list[int], b: list[int], precision: int) -> list[int]:
    result = [0] * (precision + 1)
    for i, left in enumerate(a[: precision + 1]):
        if left:
            for j, right in enumerate(b[: precision + 1 - i]):
                result[i + j] += left * right
    return result


def power(a: list[int], exponent: int, precision: int) -> list[int]:
    result = [1] + [0] * precision
    while exponent:
        if exponent % 2:
            result = multiply(result, a, precision)
        a = multiply(a, a, precision)
        exponent //= 2
    return result


def divisor_sum(precision: int, exponent: int) -> list[int]:
    result = [0] * (precision + 1)
    for divisor in range(1, precision + 1):
        for multiple in range(divisor, precision + 1, divisor):
            result[multiple] += divisor**exponent
    return result


def colored_partition(color: int, precision: int) -> list[int]:
    sigma = divisor_sum(precision, 1)
    result = [1] + [0] * precision
    for degree in range(1, precision + 1):
        numerator = color * sum(
            sigma[index] * result[degree - index]
            for index in range(1, degree + 1)
        )
        assert numerator % degree == 0
        result[degree] = numerator // degree
    return result


def euler_product(precision: int) -> list[int]:
    result = [1] + [0] * precision
    for factor in range(1, precision + 1):
        for degree in range(precision, factor - 1, -1):
            result[degree] -= result[degree - factor]
    return result


def main() -> None:
    precision = 120
    e4 = [1] + [240 * value for value in divisor_sum(precision, 3)[1:]]
    phi = euler_product(precision)
    assert set(phi) <= {-1, 0, 1}
    j_bar = multiply(
        power(e4, 3, precision), colored_partition(24, precision), precision
    )
    assert j_bar[:5] == [1, 744, 196884, 21493760, 864299970]

    j_bar_power = [1] + [0] * precision
    monster_bar = j_bar.copy()
    monster_bar[1] -= 744
    monster_bar_power = [1] + [0] * precision
    constant = []
    for n in range(1, precision + 1):
        j_bar_power = multiply(j_bar_power, j_bar, precision)
        monster_bar_power = multiply(monster_bar_power, monster_bar, precision)
        constant.append(j_bar_power[n])
        assert constant[-1] % 24 == 0
        partition = colored_partition(24 * n, n)
        sigma = divisor_sum(n, 1)
        assert partition[n] == 24 * sum(
            sigma[index] * partition[n - index] for index in range(1, n + 1)
        )
        assert (constant[-1] - partition[n]) % 24 == 0

        candidate_primary = multiply(j_bar_power, phi, precision)
        for index in range(precision + 1 - n):
            candidate_primary[index + n] += phi[index]
        candidate_primary[0] -= 1
        candidate_primary[1] += 1
        assert candidate_primary[0] == 0
        assert all(value > 0 for value in candidate_primary[1:])

        divisor = 12 // gcd(12, n)
        assert (constant[-1] + 1) % divisor == 1 % divisor

        if n >= 2:
            assert monster_bar_power[1] == 0
            assert monster_bar_power[n] % 24 == 0
            monster_primary = multiply(monster_bar_power, phi, precision)
            assert monster_primary[2] == n * 196884 - 1
            assert monster_primary[3] == n * (21493760 - 196884)
            assert all(value >= 196883**2 for value in monster_primary[4:])
            for index in range(precision + 1 - n):
                monster_primary[index + n] += phi[index]
            monster_primary[0] -= 1
            monster_primary[1] += 1
            assert monster_primary[:2] == [0, 0]
            assert all(value > 0 for value in monster_primary[2:])

    assert constant[:3] == [744, 947304, 1355202240]
    assert gcd(constant[0], constant[1]) == 24
    for m in range(1, precision + 1):
        for n in range(1, precision + 1):
            divisor_m = 12 // gcd(12, m)
            divisor_n = 12 // gcd(12, n)
            divisor_sum_mn = 12 // gcd(12, m + n)
            assert (divisor_m * divisor_n) % divisor_sum_mn == 0

    print(f"CT(j^n) and Euler recurrence verified for 1 <= n <= {precision}.")
    print("CT(j), CT(j^2), CT(j^3):", constant[:3])
    print(
        f"j^n + 1: positive primary multiplicities verified through grade {precision} "
        f"for 1 <= n <= {precision}."
    )
    print(f"Tensor-product divisor compatibility checked for m,n <= {precision}.")
    print(
        f"J^n + 1: zero weight one and positive primary multiplicities verified "
        f"through grade {precision} for 2 <= n <= {precision}."
    )
    print("These are exact finite checks; the accompanying note proves the all-order claims.")


if __name__ == "__main__":
    main()
