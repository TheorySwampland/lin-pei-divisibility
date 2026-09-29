"""Check orbifold constant-term formulas using exact Laurent-series arithmetic."""

from math import gcd
import sys

sys.dont_write_bytecode = True
from modular_check import colored_partition, divisor_sum, multiply, power


def seed(degree: int, constant: int, precision: int) -> dict[int, int]:
    e4 = [1] + [240 * value for value in divisor_sum(precision + degree, 3)[1:]]
    j_bar = multiply(
        power(e4, 3, precision + degree),
        colored_partition(24, precision + degree),
        precision + degree,
    )
    coefficients = power(j_bar, degree, precision + degree)
    result = {index - degree: value for index, value in enumerate(coefficients)}
    result[0] += constant
    return result


def dmvv_constant(f: dict[int, int], pole: int, count: int) -> list[int]:
    # G_k is retained through q^(pole*(count-k)); this suffices for every
    # later convolution leading to G_count's constant term.
    hecke = [{}]
    for order in range(1, count + 1):
        result: dict[int, int] = {}
        high = pole * (count - order)
        for denominator in range(1, order + 1):
            if order % denominator:
                continue
            numerator = order // denominator
            for exponent in range(-pole // denominator, high // numerator + 1):
                value = denominator * f.get(denominator * exponent, 0)
                if value:
                    q_power = numerator * exponent
                    result[q_power] = result.get(q_power, 0) + value
        hecke.append(result)

    coefficient: list[dict[int, int]] = [{0: 1}]
    for order in range(1, count + 1):
        high = pole * (count - order)
        total: dict[int, int] = {}
        for index in range(1, order + 1):
            for left_power, left in hecke[index].items():
                for right_power, right in coefficient[order - index].items():
                    q_power = left_power + right_power
                    if -pole * order <= q_power <= high:
                        total[q_power] = total.get(q_power, 0) + left * right
        assert all(value % order == 0 for value in total.values())
        coefficient.append({key: value // order for key, value in total.items()})
    return [item.get(0, 0) for item in coefficient]


def cyclic_constant(f: dict[int, int], pole: int, count: int) -> list[int]:
    ordinary_power = {0: 1}
    constant = [1]
    for exponent in range(1, count + 1):
        high = pole * (count - exponent)
        result: dict[int, int] = {}
        for left_power, left in ordinary_power.items():
            for right_power, right in f.items():
                q_power = left_power + right_power
                if -pole * exponent <= q_power <= high:
                    result[q_power] = result.get(q_power, 0) + left * right
        ordinary_power = result
        constant.append(result.get(0, 0))

    jordan = [0] * (count + 1)
    for order in range(1, count + 1):
        jordan[order] = order**2 - sum(
            jordan[d] for d in range(1, order) if order % d == 0
        )
    answer = [1]
    for order in range(1, count + 1):
        numerator = sum(
            jordan[order // d] * constant[d]
            for d in range(1, order + 1)
            if order % d == 0
        )
        assert numerator % order == 0
        answer.append(numerator // order)
    return answer


def main() -> None:
    count = 8
    cases = 0
    for pole in range(1, 4):
        for shift in (0, 1, 4, 6, 12, 24, -744):
            f = seed(pole, shift, pole * count**2)
            base = gcd(24, f[0])
            symmetric = dmvv_constant(f, pole, count)
            cyclic = cyclic_constant(f, pole, count)
            for order in range(1, count + 1):
                divisor = base // gcd(base, order)
                assert symmetric[order] % divisor == 0
                assert cyclic[order] % divisor == 0
            # S_1 = C_1 and S_2 = C_2, so these constructions agree.
            assert symmetric[:3] == cyclic[:3]
            cases += 1
    monster = dmvv_constant(seed(1, -744, count**2), 1, count)
    assert monster[:4] == [1, 0, 196884, 42987520]
    print(f"Exact symmetric and cyclic checks passed for {cases} seeds and 1 <= k <= {count}.")
    print("Monster symmetric-orbifold constant terms for k=0,1,2,3:", monster[:4])
    print("Finite arithmetic verification does not assert existence of any new VOA.")


if __name__ == "__main__":
    main()
