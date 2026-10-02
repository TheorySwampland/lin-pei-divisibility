"""Exact finite coefficient check for order-nine-shifted-permutation.md.

Run with uv run research/lin-pei-divisibility/work/order-nine-shifted-permutation.py.
Only the Python standard library is used. All lattice coordinates and series
coefficients are integers; the square-root cutoff uses math.isqrt.
"""

from math import isqrt


def multiply(left, right, degree):
    result = [0] * (degree + 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            if i + j <= degree:
                result[i + j] += a * b
    return result


def power(series, exponent, degree):
    result = [1] + [0] * degree
    for _ in range(exponent):
        result = multiply(result, series, degree)
    return result


def rescale(series, scale, degree):
    result = [0] * (degree + 1)
    for i, value in enumerate(series):
        if scale * i <= degree:
            result[scale * i] = value
    return result


def oscillator(rank, degree):
    result = [1] + [0] * degree
    for mode in range(1, degree + 1):
        for _ in range(rank):
            for weight in range(mode, degree + 1):
                result[weight] += result[weight - mode]
    return result


def lattice_data(max_weight):
    """Enumerate u=2*x for x in E8, with (x,x)/2 <= max_weight."""
    charge = [[0, 0, 0] for _ in range(max_weight + 1)]
    shifted = [0] * 4

    def visit(prefix, remaining, parity):
        if len(prefix) == 8:
            if sum(prefix) % 4:
                return
            norm = 8 * max_weight - remaining
            assert norm % 8 == 0
            weight = norm // 8
            root_pairing = (prefix[0] - prefix[1]) // 2
            charge[weight][root_pairing % 3] += 1
            # With x=q^(1/3), relative shifted energy is 3*Q(v)+(a,v).
            exponent = 3 * weight + root_pairing
            if 0 <= exponent <= 3:
                shifted[exponent] += 1
            return
        bound = isqrt(remaining)
        for coordinate in range(-bound, bound + 1):
            if coordinate % 2 == parity:
                visit(prefix + (coordinate,), remaining - coordinate**2, parity)

    for parity in (0, 1):
        visit((), 8 * max_weight, parity)
    return charge, shifted


def main():
    degree = 4
    charge, shifted_theta = lattice_data(degree)
    assert charge == [
        [1, 0, 0],
        [126, 57, 57],
        [756, 702, 702],
        [2184, 2268, 2268],
        [5310, 6105, 6105],
    ]
    assert shifted_theta == [1, 1, 56, 126]
    assert all(row[1] == row[2] for row in charge)

    theta = [sum(row) for row in charge]
    twined_theta = [row[0] - row[1] for row in charge]
    eta_inverse = oscillator(8, degree)
    seed = multiply(theta, eta_inverse, degree)
    twined = multiply(twined_theta, eta_inverse, degree)
    assert seed == [1, 248, 4124, 34752, 213126]
    assert twined == [1, 77, 650, 3576, 14883]

    identity_ct = power(seed, 12, degree)[degree]
    cube_insert_ct = multiply(
        power(twined, 3, degree),
        power(rescale(seed, 3, degree), 3, degree),
        degree,
    )[degree]
    primitive_insert_ct = multiply(
        rescale(twined, 3, degree), rescale(seed, 9, degree), degree
    )[degree]
    untwisted_numerator = identity_ct + 2 * cube_insert_ct + 6 * primitive_insert_ct
    assert untwisted_numerator % 9 == 0
    untwisted = untwisted_numerator // 9

    shifted_character = multiply(
        shifted_theta, rescale(eta_inverse, 3, 3), 3
    )
    pair = multiply(shifted_character, seed, 3)
    assert shifted_character == [1, 1, 56, 134]
    assert pair == [1, 249, 4428, 52898]
    cube_full = power(pair, 3, 3)[3]
    primitive_selected = 249
    # The canonical phase is proved analytically in the companion note.
    assert (cube_full - 249) % 3 == 0
    cube_selected = (cube_full - 249) // 3
    critical = untwisted + 2 * cube_selected + 6 * primitive_selected

    expected = {
        "identity_ct": 2042124031080,
        "cube_insert_ct": 14697675,
        "primitive_insert_ct": 0,
        "untwisted": 226905936270,
        "cube_full": 22212375,
        "cube_selected": 7404042,
        "primitive_selected": 249,
        "critical": 226920745848,
    }
    actual = {
        "identity_ct": identity_ct,
        "cube_insert_ct": cube_insert_ct,
        "primitive_insert_ct": primitive_insert_ct,
        "untwisted": untwisted,
        "cube_full": cube_full,
        "cube_selected": cube_selected,
        "primitive_selected": primitive_selected,
        "critical": critical,
    }
    assert actual == expected
    assert critical % 24 == 0 and critical // 24 == 9455031077
    for key, value in actual.items():
        print(f"{key}: {value:,}")
    print(f"critical / 24: {critical // 24:,}")
    print("PASS: exact lattice enumeration and finite coefficient arithmetic")


if __name__ == "__main__":
    main()
