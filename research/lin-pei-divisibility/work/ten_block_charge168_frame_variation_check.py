"""Replay the distinguished-slot weight-28 quotient identity over F_2.

At each of nine slots, g_a records the three bits of a in square-zero
variables x,y,z of weights 1,2,4. Slot 0 is distinguished; the other eight
slots are symmetric. The quotient g_6(0)=0 retains distinguished exponents
0,...,5 and kills both 6 and 7.

The target is D1(T29)+D2(T30)+Gamma5*(D1(beta24)+D2(beta25)), where
D1=partial_x+x*partial_y+x*y*partial_z and D2=partial_y+y*partial_z act
only at slot 0. Differentiate in the FULL local algebra before taking the
quotient: these derivations do not descend to the quotient by g_6.

The script expands the four source polynomials directly, applies those
partial-derivative formulas, and checks symmetry and weights. For each
surviving output orbit, it then counts the possible source exponents one
labeled slot at a time. An exponent must be a bitwise subset of the output;
its complementary Gamma exponent is unique. Homogeneity forces the Gamma
weight, so no extra coefficient or orbit-size factor occurs. Counts are
ordinary integers until their parity is taken.

Every symmetric weight-28 output orbit is checked. The certificate therefore
proves ideal membership modulo g_6(0), without a discovery matrix or Lucas
compression. The checker does not assert that the remaining scalar odd
functional vanishes.
"""

import json
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import factorial, prod
from pathlib import Path


CERTIFICATE_PATH = Path(__file__).with_name("ten-block-charge168-frame-variation.json")
SLOT_COUNT = 9
WEIGHT = 28


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def toggle(terms, term):
    if term in terms:
        terms.remove(term)
    else:
        terms.add(term)


def multiplicity(orbit):
    return tuple(orbit.count(a) for a in range(8))


def local_derivative(a, order):
    """Apply the partial-derivative expression in the full local algebra."""
    recipe = ((1, 0), (2, 1), (4, 3)) if order == 1 else ((2, 0), (4, 2))
    terms = set()
    for variable, coefficient in recipe:
        if a & variable:
            remaining = a ^ variable
            if not remaining & coefficient:
                toggle(terms, remaining | coefficient)
    return terms


def differentiate(polynomial, order):
    result = set()
    for term in polynomial:
        for exponent in local_derivative(term[0], order):
            if exponent <= 5:
                toggle(result, (exponent,) + term[1:])
    return result


def orbit_summary(polynomial):
    """Check that every supported S8 orbit is complete, with coefficient one."""
    counts = Counter((term[0], tuple(sorted(term[1:]))) for term in polynomial)
    for orbit, count in counts.items():
        expected = factorial(8) // prod(factorial(n) for n in Counter(orbit[1]).values())
        require(count == expected, f"Incomplete S8 orbit: {orbit}")
    return set(counts)


def check_derivation():
    def product(a, b):
        return None if a & b else a | b

    for order in (1, 2):
        for a in range(8):
            expected = {a - order} if a >= order else set()
            require(local_derivative(a, order) == expected, "Wrong local decrement")
            for b in range(8):
                ab = product(a, b)
                left = set() if ab is None else local_derivative(ab, order)
                right = set()
                for da in local_derivative(a, order):
                    term = product(da, b)
                    if term is not None:
                        toggle(right, term)
                for db in local_derivative(b, order):
                    term = product(a, db)
                    if term is not None:
                        toggle(right, term)
                require(left == right, f"Leibniz failure for D{order}, {a}, {b}")


def extract_target():
    t30, t29, beta24, beta25 = set(), set(), set(), set()
    for support in combinations(range(SLOT_COUNT), 3):
        t30.add(tuple(2 + 4 * (i in support) for i in range(SLOT_COUNT)))
        for x_slot in range(SLOT_COUNT):
            t29.add(tuple(
                (1 if i == x_slot else 2) + 4 * (i in support)
                for i in range(SLOT_COUNT)
            ))
    for support in combinations(range(SLOT_COUNT), 4):
        for omitted in range(SLOT_COUNT):
            if omitted in support:
                continue
            beta24.add(tuple(
                4 * (i in support) + int(i != omitted) for i in range(SLOT_COUNT)
            ))
            for y_slot in range(SLOT_COUNT):
                if y_slot == omitted:
                    continue
                beta25.add(tuple(
                    4 * (i in support) + 2 * (i == y_slot)
                    + int(i != omitted and i != y_slot)
                    for i in range(SLOT_COUNT)
                ))
    require(tuple(map(len, (t30, t29, beta24, beta25))) == (84, 756, 630, 5040),
            "Wrong source expansion sizes")
    for polynomial, weight in ((t30, 30), (t29, 29), (beta24, 24), (beta25, 25)):
        require(all(sum(term) == weight for term in polynomial), "Wrong source weight")
    direct = orbit_summary(differentiate(t29, 1) ^ differentiate(t30, 2))
    beta = orbit_summary(differentiate(beta24, 1) ^ differentiate(beta25, 2))
    require(len(direct) == 4 and len(beta) == 2, "Wrong differentiated orbit counts")
    require(all(a + sum(rest) == WEIGHT for a, rest in direct), "Wrong direct weight")
    require(all(a + sum(rest) == WEIGHT - 5 for a, rest in beta), "Wrong beta weight")
    return direct, tuple((a, multiplicity(rest)) for a, rest in beta)


def read_certificate():
    data = json.loads(CERTIFICATE_PATH.read_text(encoding="utf-8"))
    metadata = {
        "format": "lin-pei-distinguished-orbit-certificate-v1",
        "slot_count": SLOT_COUNT,
        "weight": WEIGHT,
        "distinguished_slot": 0,
        "distinguished_quotient_generator": 6,
    }
    require(isinstance(data, dict), "Certificate must be a JSON object")
    require(set(data) == set(metadata) | {"multiplier_orbits"}, "Unexpected fields")
    for name, expected in metadata.items():
        require(type(data[name]) is type(expected) and data[name] == expected,
                f"Wrong metadata: {name}")
    groups = data["multiplier_orbits"]
    require(isinstance(groups, dict) and set(groups) == {"6", "8"}, "Wrong generators")
    sources = []
    for k, expected_count in ((6, 5), (8, 25)):
        raw_orbits = groups[str(k)]
        require(isinstance(raw_orbits, list) and len(raw_orbits) == expected_count,
                f"Wrong Gamma_{k} orbit count")
        orbits = []
        for raw in raw_orbits:
            require(isinstance(raw, list) and len(raw) == 2, "Wrong orbit format")
            a, rest = raw
            require(type(a) is int and 0 <= a <= 5, "Invalid distinguished exponent")
            require(isinstance(rest, list) and len(rest) == 8, "Expected eight other slots")
            require(all(type(b) is int and 0 <= b <= 7 for b in rest),
                    "Invalid other exponent")
            require(rest == sorted(rest), "Unsorted orbit representative")
            require(a + sum(rest) == WEIGHT - k, "Wrong multiplier weight")
            orbits.append((a, tuple(rest)))
        require(orbits == sorted(orbits), "Unsorted multiplier list")
        require(len(orbits) == len(set(orbits)), "Repeated multiplier orbit")
        sources.extend((a, multiplicity(rest)) for a, rest in orbits)
    require(len(sources) == 30, "Expected thirty multiplier orbits")
    return sources


@lru_cache(None)
def assignments(output, remaining):
    """Count labeled-slot assignments as integers, without multiplicity factors."""
    if not output:
        return int(not any(remaining))
    b = output[0]
    total = 0
    for a in range(8):
        if remaining[a] and (a & b) == a:
            counts = remaining[:a] + (remaining[a] - 1,) + remaining[a + 1:]
            total += assignments(output[1:], counts)
    return total


def coefficient(output, source):
    b, rest = output
    a, counts = source
    return 0 if (a & b) != a else assignments(rest, counts) % 2


def main():
    check_derivation()
    direct, beta = extract_target()
    sources = read_certificate()
    all_orbits = tuple(
        (a, rest) for a in range(6)
        for rest in combinations_with_replacement(range(8), 8)
    )
    counts = Counter(a + sum(rest) for a, rest in all_orbits)
    expected_counts = {12: 202, 20: 889, 22: 1115, 23: 1225, 28: 1638}
    for weight, expected in expected_counts.items():
        require(counts[weight] == expected, f"Wrong weight-{weight} orbit count")
    checked = target_support = 0
    for output in all_orbits:
        if output[0] + sum(output[1]) != WEIGHT:
            continue
        target = int(output in direct)
        for source in beta:
            target ^= coefficient(output, source)
        actual = 0
        for source in sources:
            actual ^= coefficient(output, source)
        require(actual == target, f"Coefficient mismatch: {output}")
        target_support += target
        checked += 1
    require(checked == 1638 and target_support == 14, "Wrong output support counts")
    print("PASS: D1/D2 on all local monomials and all 128 Leibniz products")
    print("PASS: source expansions 84/756/630/5040; differentiated orbit counts 4/2")
    print("PASS: orbit counts 12=202, 20=889, 22=1115, 23=1225, 28=1638")
    print("PASS: 30 multiplier orbits; all 1638 output coefficients; 14 target orbits")


if __name__ == "__main__":
    main()
