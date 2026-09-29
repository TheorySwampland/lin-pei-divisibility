"""Exact differential and pattern checks for actual ground trace cancellation."""

from itertools import product


PRECISION = 32
MODULUS = 8


def multiply(left, right):
    result = [0] * (PRECISION + 1)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right[:PRECISION + 1 - i]):
                result[i + j] = (result[i + j] + a * b) % MODULUS
    return result


def inverse(series):
    assert series[0] == 1
    result = [1] + [0] * PRECISION
    for degree in range(1, PRECISION + 1):
        result[degree] = -sum(series[j] * result[degree - j]
                              for j in range(1, degree + 1)) % MODULUS
    return result


def power(series, exponent):
    if exponent < 0:
        return power(inverse(series), -exponent)
    result = [1] + [0] * PRECISION
    while exponent:
        if exponent & 1:
            result = multiply(result, series)
        series = multiply(series, series)
        exponent >>= 1
    return result


def partition(step):
    result = [1] + [0] * PRECISION
    for part in range(step, PRECISION + 1, step):
        for degree in range(part, PRECISION + 1):
            result[degree] = (result[degree] + result[degree - part]) % MODULUS
    return result


def main():
    p = partition(4)
    correction = multiply(power(partition(2), 2), inverse(p))
    assert all(not coefficient or degree % 2 == 0
               for degree, coefficient in enumerate(correction))
    assert all(coefficient % 2 == 0 for coefficient in correction[1:])
    assert all(degree * coefficient % 4 == 0
               for degree, coefficient in enumerate(correction))
    assert all(degree * coefficient % 4 == 0
               for degree, coefficient in enumerate(p))
    checked = 0
    for blocks in range(13):
        for nonsingular in range(blocks + 1):
            regular = multiply(power(correction, nonsingular), power(p, 2 * blocks - 3 * nonsingular))
            # The omitted q^(nonsingular/2) contributes exactly nonsingular
            # to 2D; this checks the remaining derivative modulo eight.
            assert all(2 * degree * coefficient % 8 == 0
                       for degree, coefficient in enumerate(regular))
            checked += 1
    assert checked == 91
    print("PASS: all 91 doubled-weight differential checks through q^32 modulo eight")

    # Every ground family is even, and C202 is zero modulo four.
    for c033, c113, c122, c211, c300 in product((0, 2), repeat=5):
        counts = (c033, c113, c122, 0, c211, c300)
        total = sum(counts)
        weighted = sum(c * value for c, value in zip((3, 3, 2, 2, 1, 0), counts))
        if (weighted - 2 * total) % 4 == 0:
            assert (c033 + c113 + c211) % 4 == 0
            assert (total - c122 - c300) % 4 == 0
    examples = (
        (6172, 15460, 23158, 9852, 9420, 450),
        (6070, 15332, 23074, 9868, 9462, 446),
    )
    for counts in examples:
        total = sum(counts)
        weighted = sum(c * value for c, value in zip((3, 3, 2, 2, 1, 0), counts))
        assert (weighted - 2 * total) % 4 == 0
        assert (counts[0] + counts[1] + counts[4]) % 4 == 0
        assert (total - counts[2] - counts[5]) % 4 == 0
    print("PASS: exact six-family consequence and both actual circulant counts")


if __name__ == "__main__":
    main()
