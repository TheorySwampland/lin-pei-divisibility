"""Exact characteristic-two checks for maximal-singular-parity.md; use uv run."""

from math import comb


PRECISION = 128


def multiply(a: list[int], b: list[int]) -> list[int]:
    result = [0] * (PRECISION + 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[: PRECISION + 1 - i]):
                result[i + j] ^= y
    return result


def inverse(a: list[int]) -> list[int]:
    assert a[0] == 1
    result = [1] + [0] * PRECISION
    for degree in range(1, PRECISION + 1):
        result[degree] = sum(a[j] * result[degree - j] for j in range(1, degree + 1)) % 2
    return result


def power(a: list[int], exponent: int) -> list[int]:
    if exponent < 0:
        return power(inverse(a), -exponent)
    result = [1] + [0] * PRECISION
    while exponent:
        if exponent & 1:
            result = multiply(result, a)
        a = multiply(a, a)
        exponent >>= 1
    return result


def partition(step: int = 1, odd_only: bool = False) -> list[int]:
    result = [1] + [0] * PRECISION
    for part in range(step, PRECISION + 1, step):
        if odd_only and (part // step) % 2 == 0:
            continue
        for degree in range(part, PRECISION + 1):
            result[degree] ^= result[degree - part]
    return result


def multiply4(a: list[int], b: list[int]) -> list[int]:
    result = [0] * (PRECISION + 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[: PRECISION + 1 - i]):
                result[i + j] = (result[i + j] + x * y) % 4
    return result


def power4(a: list[int], exponent: int) -> list[int]:
    if exponent < 0:
        inverse4 = [1] + [0] * PRECISION
        for degree in range(1, PRECISION + 1):
            inverse4[degree] = -sum(
                a[j] * inverse4[degree - j] for j in range(1, degree + 1)
            ) % 4
        return power4(inverse4, -exponent)
    result = [1] + [0] * PRECISION
    while exponent:
        if exponent & 1:
            result = multiply4(result, a)
        a = multiply4(a, a)
        exponent >>= 1
    return result


def partition4(step: int = 1, odd_only: bool = False) -> list[int]:
    result = [1] + [0] * PRECISION
    for part in range(step, PRECISION + 1, step):
        if odd_only and (part // step) % 2 == 0:
            continue
        for degree in range(part, PRECISION + 1):
            result[degree] = (result[degree] + result[degree - part]) % 4
    return result


def main() -> None:
    for weight in range(15):
        quadratic = (comb(weight, 1) + comb(weight, 2)) % 2
        kappa = (1 + comb(weight, 4) + comb(weight, 8)) % 2
        assert quadratic * kappa == int(weight in (1, 2, 13, 14))
    print("All fourteen-variable weight classes verify the exact indicator identity.")

    p = partition(4)
    assert partition(8) == power(p, 2)
    assert partition(16) == power(p, 4)
    assert partition(4, odd_only=True) == power(p, -1)
    assert partition(8, odd_only=True) == power(p, -2)
    psi4 = [0] * (PRECISION + 1)
    for index in range(PRECISION + 1):
        degree = 2 * index * (index + 1)
        if degree > PRECISION:
            break
        psi4[degree] ^= 1
    assert multiply(psi4, partition(16)) == p
    print(f"All five local character series identities agree through q^{PRECISION}.")

    for remainder in range(1, PRECISION + 1):
        assert power(p, 6 * remainder)[remainder] == 0
    print(f"Critical-grade Frobenius cancellation passes for remainders 1..{PRECISION}.")

    p4 = partition4(4)
    correction = multiply4(power4(partition4(2), 2), power4(p4, -1))
    assert all(coefficient % 2 == 0 for coefficient in correction[1:])
    assert power4(correction, 2) == [1] + [0] * PRECISION
    assert power4(partition4(), 8) == power4(p4, 2)
    assert power4(partition4(), 16) == power4(p4, 4)
    assert power4(partition4(2, odd_only=True), 2) == multiply4(correction, power4(p4, -1))
    assert power4(partition4(4, odd_only=True), 2) == power4(p4, -2)
    psi2 = [0] * (PRECISION + 1)
    for index in range(PRECISION + 1):
        degree = index * (index + 1)
        if degree > PRECISION:
            break
        psi2[degree] += 1
    nonsingular16 = multiply4(power4(psi2, 2), power4(partition4(), 16))
    assert nonsingular16 == multiply4(correction, p4)
    for remainder in range(1, PRECISION + 1):
        assert power4(p4, 6 * remainder)[remainder] == 0
    print(f"Modulo-four local identities, correction cancellation, and critical coefficients pass through q^{PRECISION}.")

    checked = 0
    for n in range(1, 41):
        for count16 in range(3 * n // 2 + 1):
            count8 = 3 * n - 2 * count16
            dimension = 5 * count8 + 9 * count16
            for singular in range(count16 + 1):
                for nonsingular16 in range(count16 - singular + 1):
                    nonsingular8 = 2 * n - 2 * singular - nonsingular16
                    if not 0 <= nonsingular8 <= count8:
                        continue
                    degree = (
                        10 * (count8 - nonsingular8)
                        + 18 * (count16 - singular - nonsingular16)
                        + 4 * singular
                        + 12 * nonsingular16
                        + 2 * nonsingular8
                        - 2
                    )
                    assert degree <= 14 * n - 2
                    if count16 <= n + 1:
                        assert degree < dimension
                    checked += 1
    print(f"The symbolic degree inequalities pass for {checked} mixed type patterns.")


if __name__ == "__main__":
    main()
