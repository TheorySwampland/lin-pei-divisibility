"""Replay two symmetric square-zero identities by integer slot counting.

There are nine slots, each with square-zero generators x_i, y_i, z_i of
weights 1, 2, 4. A local exponent a in 0,...,7 records those three bits and
has weight a. O_a sums distinct monomials with sorted local exponents a.
Gamma_k sums all squarefree monomials of weight k.

For a fixed output monomial b in Gamma_k O_a, a source monomial can
contribute precisely when its exponent at each labeled slot is a bitwise
subset of b's exponent. Its complementary Gamma monomial is unique.
The required source weight ensures that the complement has weight k.
The dynamic program counts such choices with their prescribed source
multiplicities, using integers throughout and reducing only the final
coefficient modulo two. No orbit-size factors, matrix elimination, or
Lucas compression enter this calculation.

The corrected C_1 target is explicitly constructed as
Gamma_5 R29_6 + Gamma_4 R30_6 + Gamma_4 beta24 + Gamma_3 beta25.
The beta25 target is the sum of its two explicit monomial orbits.
Every polynomial is symmetric and homogeneous, so one output monomial
from every orbit suffices to prove each identity. These are algebraic
certificate checks; this script does not verify the surrounding VOA proof.
"""

import json
from collections import defaultdict
from itertools import combinations_with_replacement
from pathlib import Path


SLOT_COUNT = 9
CERTIFICATE_PATH = Path(__file__).with_name("ten-block-charge168-odd-certificate.json")
BETA24 = (0, 1, 1, 1, 1, 5, 5, 5, 5)
BETA25 = (
    (0, 1, 1, 1, 1, 5, 5, 5, 6),
    (0, 1, 1, 1, 2, 5, 5, 5, 5),
)
R29_6 = ((2, 2, 2, 2, 3, 3, 3, 3, 3),)
R30_6 = (
    (0, 3, 3, 3, 3, 3, 3, 3, 3),
    (1, 1, 3, 3, 3, 3, 3, 3, 4),
)
C1_SOURCES = (
    tuple((5, orbit) for orbit in R29_6)
    + tuple((4, orbit) for orbit in R30_6)
    + ((4, BETA24),)
    + tuple((3, orbit) for orbit in BETA25)
)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def multiplicity(orbit):
    return tuple(orbit.count(a) for a in range(8))


def coefficient(output, source_counts):
    """Count all labeled-slot choices integrally, then take their parity."""
    states = {(0,) * 8: 1}
    for b in output:
        next_states = defaultdict(int)
        for used, number in states.items():
            for a in range(8):
                if (a & b) != a or used[a] >= source_counts[a]:
                    continue
                updated = used[:a] + (used[a] + 1,) + used[a + 1 :]
                next_states[updated] += number
        states = next_states
    return states.get(source_counts, 0) % 2


def read_witness(data, name, weight, group_counts):
    require(isinstance(data, dict), f"{name} must be a JSON object")
    require(set(data) == {"weight", "multiplier_orbits"}, f"Wrong {name} fields")
    require(
        type(data["weight"]) is int and data["weight"] == weight,
        f"Wrong {name} weight",
    )
    groups = data["multiplier_orbits"]
    require(isinstance(groups, dict), f"{name} multiplier orbits must form an object")
    require(set(groups) == {str(k) for k in group_counts}, f"Wrong {name} generators")

    sources = []
    for k, expected_count in group_counts.items():
        raw_orbits = groups[str(k)]
        require(isinstance(raw_orbits, list), f"{name}, Gamma_{k}: expected a list")
        require(
            len(raw_orbits) == expected_count,
            f"{name}, Gamma_{k}: wrong number of orbits",
        )
        orbits = []
        for raw in raw_orbits:
            require(isinstance(raw, list), f"{name}: source orbit must be a list")
            require(len(raw) == SLOT_COUNT, f"{name}: source orbit has wrong length")
            require(
                all(type(a) is int and 0 <= a < 8 for a in raw),
                f"{name}: invalid local exponents",
            )
            orbit = tuple(raw)
            require(orbit == tuple(sorted(orbit)), f"{name}: unsorted orbit {orbit}")
            require(sum(orbit) + k == weight, f"{name}: wrong source weight {orbit}")
            orbits.append(orbit)
        require(orbits == sorted(orbits), f"{name}, Gamma_{k}: unsorted orbit list")
        require(len(orbits) == len(set(orbits)), f"{name}, Gamma_{k}: repeated orbit")
        sources.extend(multiplicity(orbit) for orbit in orbits)
    require(len(sources) == sum(group_counts.values()), f"{name}: wrong source count")
    return sources


def read_certificate():
    data = json.loads(CERTIFICATE_PATH.read_text(encoding="utf-8"))
    require(isinstance(data, dict), "Certificate must be a JSON object")
    require(set(data) == {"format", "slot_count", "witnesses"}, "Wrong certificate fields")
    require(
        data["format"] == "lin-pei-symmetric-pair-certificate-v1",
        "Unknown certificate format",
    )
    require(
        type(data["slot_count"]) is int and data["slot_count"] == SLOT_COUNT,
        "Expected nine slots",
    )
    witnesses = data["witnesses"]
    require(isinstance(witnesses, dict), "Witnesses must form a JSON object")
    require(set(witnesses) == {"corrected_C1", "beta25"}, "Unexpected witness names")
    return {
        "corrected_C1": read_witness(
            witnesses["corrected_C1"], "corrected_C1", 28, {6: 1, 8: 5, 16: 3}
        ),
        "beta25": read_witness(
            witnesses["beta25"], "beta25", 25, {1: 2, 2: 3, 4: 6, 8: 7, 16: 1}
        ),
    }


def main():
    sources = read_certificate()
    require(len(C1_SOURCES) == 6, "Corrected C_1 requires six target pieces")
    for k, orbit in C1_SOURCES:
        require(sum(orbit) + k == 28, "Wrong corrected C_1 target weight")
    require(all(sum(orbit) == 25 for orbit in BETA25), "Wrong beta25 target weight")
    c1_counts = tuple(multiplicity(orbit) for _, orbit in C1_SOURCES)
    all_orbits = tuple(combinations_with_replacement(range(8), SLOT_COUNT))

    for name, weight, expected_rows, expected_support in (
        ("corrected_C1", 28, 441, 12),
        ("beta25", 25, 379, 2),
    ):
        rows = tuple(orbit for orbit in all_orbits if sum(orbit) == weight)
        require(len(rows) == expected_rows, f"{name}: wrong output orbit count")
        target_support = 0
        for output in rows:
            if name == "corrected_C1":
                target = sum(coefficient(output, counts) for counts in c1_counts) % 2
            else:
                target = int(output in BETA25)
            actual = sum(coefficient(output, counts) for counts in sources[name]) % 2
            require(actual == target, f"{name}: coefficient mismatch at {output}")
            target_support += target
        require(target_support == expected_support, f"{name}: wrong target support")
        print(
            f"PASS: {name}; {len(sources[name])} source orbits; "
            f"all {len(rows)} output coefficients; {target_support} target orbits"
        )


if __name__ == "__main__":
    main()
