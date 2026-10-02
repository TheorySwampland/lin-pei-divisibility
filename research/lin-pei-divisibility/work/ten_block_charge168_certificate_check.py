"""Verify the nine-slot symmetric relation in a square-zero algebra over F_2.

At slot i, x_i, y_i, z_i have weights 1, 2, 4 and square to zero.
A local exponent a in 0,...,7 records its three bits, so its weight is a.
O_a denotes the sum of distinct monomials with sorted local exponents a.
Gamma_k is the sum of all squarefree monomials of weight k.

For a fixed output monomial b, a source monomial can contribute precisely
when its local exponent a_i is a bitwise subset of b_i at every slot.
The complementary Gamma monomial is then unique. If the source weight is
30-k, that complement has weight k. Thus the coefficient of b in
Gamma_k O_a is the parity of these labeled-slot choices with the prescribed
source multiplicities. The dynamic program below makes those choices one
slot at a time, retaining only multiplicities that have odd counts. It uses
neither Lucas compression nor the Gaussian elimination used in discovery.

Both sides are invariant under slot permutations and homogeneous of weight
30. Checking all sorted output tuples therefore checks every coefficient.
This verifies the algebraic identity, not the preceding VOA reduction.
"""

import json
from collections import Counter
from itertools import combinations, combinations_with_replacement
from pathlib import Path


SLOT_COUNT = 9
WEIGHT = 30
CERTIFICATE_PATH = Path(__file__).with_name("ten-block-charge168-certificate.json")
BETA_ORBITS = (
    (0, 1, 1, 1, 1, 5, 5, 5, 6),
    (0, 1, 1, 1, 2, 5, 5, 5, 5),
)
T_ORBIT = (2, 2, 2, 2, 2, 2, 6, 6, 6)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def multiplicity(orbit):
    return tuple(orbit.count(a) for a in range(8))


def coefficient(output, source_counts):
    """Return one output coefficient by direct labeled-slot parity counting."""
    states = {(0,) * 8}
    for b in output:
        next_states = set()
        for used in states:
            for a in range(8):
                if (a & b) != a or used[a] >= source_counts[a]:
                    continue
                updated = used[:a] + (used[a] + 1,) + used[a + 1 :]
                if updated in next_states:
                    next_states.remove(updated)
                else:
                    next_states.add(updated)
        states = next_states
    return int(source_counts in states)


def read_certificate():
    data = json.loads(CERTIFICATE_PATH.read_text(encoding="utf-8"))
    require(isinstance(data, dict), "Certificate must be a JSON object")
    require(
        set(data) == {"format", "slot_count", "weight", "multiplier_orbits"},
        "Unexpected certificate fields",
    )
    require(
        data["format"] == "lin-pei-symmetric-orbit-certificate-v1",
        "Unknown certificate format",
    )
    require(
        type(data["slot_count"]) is int and data["slot_count"] == SLOT_COUNT,
        "Expected nine slots",
    )
    require(
        type(data["weight"]) is int and data["weight"] == WEIGHT,
        "Expected weight 30",
    )
    groups = data["multiplier_orbits"]
    require(isinstance(groups, dict), "Multiplier orbits must form a JSON object")
    require(set(groups) == {"6", "8", "16"}, "Unexpected Gamma multipliers")

    sources = []
    for k, expected_count in ((6, 2), (8, 10), (16, 4)):
        raw_orbits = groups[str(k)]
        require(isinstance(raw_orbits, list), f"Gamma_{k} requires an orbit list")
        require(len(raw_orbits) == expected_count, f"Wrong Gamma_{k} orbit count")
        orbits = []
        for raw in raw_orbits:
            require(isinstance(raw, list), f"Gamma_{k} orbit must be a list")
            require(len(raw) == SLOT_COUNT, f"Gamma_{k} orbit has wrong length")
            require(
                all(type(a) is int and 0 <= a < 8 for a in raw),
                f"Gamma_{k} orbit has invalid local exponents",
            )
            orbit = tuple(raw)
            require(orbit == tuple(sorted(orbit)), f"Unsorted orbit: {orbit}")
            require(sum(orbit) == WEIGHT - k, f"Wrong source weight: {orbit}")
            orbits.append(orbit)
        require(orbits == sorted(orbits), f"Gamma_{k} orbit list is not sorted")
        require(len(orbits) == len(set(orbits)), f"Repeated Gamma_{k} orbit")
        sources.extend((k, multiplicity(orbit)) for orbit in orbits)
    require(len(sources) == 16, "Expected 16 multiplier orbits")
    return sources


def check_beta():
    """Expand sum_{|I|=4} sum_{o notin I} z_I sum_{j!=o} y_j prod_{k!=o,j} x_k."""
    monomials = Counter()
    summand_count = 0
    for support in combinations(range(SLOT_COUNT), 4):
        for omitted in range(SLOT_COUNT):
            if omitted in support:
                continue
            for y_slot in range(SLOT_COUNT):
                if y_slot == omitted:
                    continue
                term = tuple(
                    4 * (i in support)
                    + 2 * (i == y_slot)
                    + int(i != omitted and i != y_slot)
                    for i in range(SLOT_COUNT)
                )
                require(sum(term) == 25, "Beta summand has wrong weight")
                monomials[term] += 1
                summand_count += 1
    require(summand_count == 5040, "Wrong number of beta summands")
    require(len(monomials) == 5040, "Beta has repeated monomials")
    require(all(n == 1 for n in monomials.values()), "Wrong beta coefficient")
    orbit_counts = Counter(tuple(sorted(term)) for term in monomials)
    require(
        orbit_counts == Counter({orbit: 2520 for orbit in BETA_ORBITS}),
        "Beta does not have the two claimed 2520-monomial orbits",
    )


def main():
    sources = read_certificate()
    all_orbits = tuple(combinations_with_replacement(range(8), SLOT_COUNT))
    orbit_counts = Counter(map(sum, all_orbits))
    expected_counts = {14: 93, 22: 297, 24: 354, 25: 379, 30: 464}
    for degree, expected in expected_counts.items():
        require(orbit_counts[degree] == expected, f"Wrong weight-{degree} orbit count")
    check_beta()

    beta_counts = tuple(map(multiplicity, BETA_ORBITS))
    target_support = 0
    checked = 0
    for output in all_orbits:
        if sum(output) != WEIGHT:
            continue
        target = int(output == T_ORBIT)
        for counts in beta_counts:
            target ^= coefficient(output, counts)
        actual = 0
        for _, counts in sources:
            actual ^= coefficient(output, counts)
        require(actual == target, f"Coefficient mismatch at output orbit {output}")
        target_support += target
        checked += 1
    require(checked == 464, "Wrong number of checked output orbits")
    require(target_support == 12, "Wrong target support size")

    print("PASS: orbit counts 14=93, 22=297, 24=354, 25=379, 30=464")
    print("PASS: 5040 beta summands give two 2520-monomial orbits, coefficient one")
    print("PASS: 16 multiplier orbits; all 464 output coefficients; 12 target orbits")


if __name__ == "__main__":
    main()
