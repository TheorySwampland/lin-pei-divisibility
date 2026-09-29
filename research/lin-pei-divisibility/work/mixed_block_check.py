"""Exact local arithmetic for mixed-block-filtration.md; run with uv run."""

from math import comb


Pair = tuple[int, int]  # a + b*omega, where omega^2 + omega + 1 = 0.
H: list[Pair] = [
    (-15, 0),
    (-8, -16),
    (-3, 0),
    (0, 0),
    (1, 0),
    (0, 0),
    (-3, 0),
    (-8, -16),
    (-15, 0),
]


def valuation(integer: int) -> int:
    return 1000 if integer == 0 else (abs(integer) & -abs(integer)).bit_length() - 1


def local_value(mask: int) -> Pair:
    z = mask & ((1 << 14) - 1)
    p1, p2, x, y = [(mask >> bit) & 1 for bit in range(14, 18)]
    q = (((z.bit_count() + 1) // 2) + p1 * x + p2 * y) & 1
    value = (-2 + 4 * q, 4 * q)
    if x == y == 0:
        h = H[(z.bit_count() + 1) // 2]
        value = (value[0] + 4 * h[0], value[1] + 4 * h[1])
    if mask == 0:
        value = (value[0] + 1024, value[1])
    return value


def mobius(coefficients: list[int], variables: int) -> None:
    for bit in range(variables):
        step = 1 << bit
        for base in range(0, 1 << variables, 2 * step):
            for index in range(base + step, base + 2 * step):
                coefficients[index] -= coefficients[index - step]


def main() -> None:
    for degree in range(15):
        coefficient = tuple(
            sum(
                (-1) ** (degree - j) * comb(degree, j) * H[(j + 1) // 2][part]
                for j in range(degree + 1)
            )
            for part in range(2)
        )
        assert 1 + min(map(valuation, coefficient)) >= (degree + 1) // 2
    print("All fifteen symmetric coefficients certify 2h in the filtration.")

    values = [local_value(mask) for mask in range(1 << 18)]
    real = [value[0] for value in values]
    omega = [value[1] for value in values]
    mobius(real, 18)
    mobius(omega, 18)
    for mask in range(1 << 18):
        divisor = 1 << ((mask.bit_count() + 1) // 2)
        assert real[mask] % divisor == omega[mask] % divisor == 0
    print("All 262144 Boolean coefficients certify f16 in the filtration.")

    obstruction = 1 | (1 << 16) | (1 << 17)
    coefficient = (real[obstruction] // 2, omega[obstruction] // 2)
    assert coefficient == (-498, -32)
    assert min(map(valuation, coefficient)) == 1
    print("f16/2 has degree-three coefficient -498 - 32*omega (valuation one).")

    # Restriction of (f16/2)*f8 to the explicitly totally singular three-space.
    restricted: list[int] = []
    for mask in range(8):
        x, y, z = [(mask >> bit) & 1 for bit in range(3)]
        if x == y == z == 0:
            value = -14911
        elif z == 0:
            value = -1
        elif x == y == 0:
            value = 45
        else:
            value = -3
        restricted.append(value)
    mobius(restricted, 3)
    assert restricted[7] == 14958
    assert valuation(restricted[7]) == 1
    print("The totally singular mixed restriction has degree-three coefficient 14958.")


if __name__ == "__main__":
    main()
