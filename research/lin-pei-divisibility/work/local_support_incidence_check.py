"""Check the local-support configuration in a four-dimensional plus quotient."""

from itertools import combinations, product


def q(vector):
    return ((vector & 3) & (vector >> 2)).bit_count() % 2


def pairing(left, right):
    return q(left ^ right) ^ q(left) ^ q(right)


def span(vectors):
    result = {0}
    for vector in vectors:
        result |= {value ^ vector for value in result}
    return result


def main():
    original = span([4, 8])
    opposite = [span([1, 8]), span([2, 4]), span([3, 12])]
    disjoint_planes = set()
    connected_choices = 0
    for alpha, beta, gamma in product(range(2), repeat=3):
        vectors = [1 ^ (alpha * 8), 2 ^ (beta * 4), 3 ^ (gamma * 12)]
        assert all(vector in plane - original for vector, plane in zip(vectors, opposite))
        pairings = [pairing(vectors[i], vectors[j]) for i, j in combinations(range(3), 2)]
        assert pairings == [alpha ^ beta, alpha ^ gamma, beta ^ gamma]
        generated = span(vectors)
        if sum(pairings) == 0:
            assert len(generated) == 4
            assert generated & original == {0}
            assert all(q(value) == 0 for value in generated)
            disjoint_planes.add(tuple(sorted(generated)))
        else:
            assert sum(pairings) == 2
            assert len(generated) == 8
            assert len(generated & original) == 2
            connected_choices += 1
    assert len(disjoint_planes) == 2
    assert connected_choices == 6
    print("PASS: all 8 point choices; 2 disjoint planes and 6 connected three-space cases")


if __name__ == "__main__":
    main()
