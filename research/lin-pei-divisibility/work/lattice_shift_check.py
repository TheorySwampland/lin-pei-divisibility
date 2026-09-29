"""Exact shifted order-three example for lattice-shift.md; run with uv run <this-file>."""

from itertools import combinations, product

from modular_check import colored_partition, divisor_sum, multiply, power


def shell(weight: int) -> set[tuple[int, ...]]:
    """Return doubled coordinates of all E8 vectors of squared norm 2*weight."""
    if weight == 0:
        return {(0,) * 8}
    result = set()
    if weight == 1:
        for positions in combinations(range(8), 2):
            for signs in product((-1, 1), repeat=2):
                vector = [0] * 8
                for i, sign in zip(positions, signs):
                    vector[i] = 2 * sign
                result.add(tuple(vector))
        for vector in product((-1, 1), repeat=8):
            if sum(vector) % 4 == 0:
                result.add(vector)
    elif weight == 2:
        for i in range(8):
            for sign in (-1, 1):
                vector = [0] * 8
                vector[i] = 4 * sign
                result.add(tuple(vector))
        for positions in combinations(range(8), 4):
            for signs in product((-1, 1), repeat=4):
                vector = [0] * 8
                for i, sign in zip(positions, signs):
                    vector[i] = 2 * sign
                result.add(tuple(vector))
        for i in range(8):
            for signs in product((-1, 1), repeat=8):
                vector = list(signs)
                vector[i] *= 3
                if sum(vector) % 4 == 0:
                    result.add(tuple(vector))
    else:
        raise ValueError("Only weights zero, one and two are needed.")
    assert all(sum(x * x for x in vector) == 8 * weight for vector in result)
    return result


def main() -> None:
    shells = [shell(i) for i in range(3)]
    assert [len(vectors) for vectors in shells] == [1, 240, 2160]
    inserted_theta = []
    shifted_theta = [0] * 5
    for weight, vectors in enumerate(shells):
        residues = [sum(v[0] % 3 == r for v in vectors) for r in range(3)]
        assert residues[1] == residues[2]
        inserted_theta.append(residues[0] - residues[1])
        for vector in vectors:
            degree = 3 * weight - vector[0]
            if 0 <= degree <= 4:
                shifted_theta[degree] += 1
    assert inserted_theta == [1, 6, -27]
    assert shifted_theta == [1, 14, 65, 148, 344]
    # For weight e>=3, Cauchy gives 3e-x_1 >= 3e-sqrt(8e)>4.
    # Therefore no omitted shell contributes to shifted_theta through degree four.

    e4 = [1] + [240 * x for x in divisor_sum(4, 3)[1:]]
    j_bar = multiply(power(e4, 3, 2), colored_partition(24, 2), 2)
    lattice_dimension = power(j_bar, 2, 2)[2]
    g_bar = multiply(
        multiply(inserted_theta, power(e4, 4, 2), 2),
        colored_partition(36, 2),
        2,
    )
    e4_at_three = [e4[i // 3] if i % 3 == 0 else 0 for i in range(5)]
    p36 = colored_partition(36, 1)
    p36_at_three = [p36[i // 3] if i % 3 == 0 else 0 for i in range(5)]
    h_bar = multiply(
        multiply(
            multiply(shifted_theta, power(e4_at_three, 4, 4), 4),
            p36_at_three,
            4,
        ),
        colored_partition(4, 4),
        4,
    )
    moving_half_rank, discriminant_exponent = 4, 0
    defect = 3 ** ((moving_half_rank - discriminant_exponent) // 2)
    twisted_dimension = defect * h_bar[4]
    numerator = lattice_dimension + 2 * g_bar[2]
    assert numerator % 3 == 0
    orbifold_dimension = numerator // 3 + 2 * twisted_dimension
    assert g_bar == [1, 1002, 395451]
    assert h_bar == [1, 18, 135, 1640, 20439]
    assert twisted_dimension == 183951
    assert orbifold_dimension == 947304
    assert orbifold_dimension % 24 == 0
    print("E8 shell sizes: 1, 240, 2160; inserted and shifted theta coefficients verified.")
    print(f"Twining constant: {g_bar[2]}; each twisted grade-two dimension: {twisted_dimension}.")
    print(f"Actual shifted orbifold: dim W_2={orbifold_dimension}=24*{orbifold_dimension // 24}.")


if __name__ == "__main__":
    main()
