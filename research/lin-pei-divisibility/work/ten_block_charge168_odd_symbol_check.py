"""Verify the weight-29 polar identity in nine square-zero slots over F_2.

At slot i, x_i, y_i, z_i have weights 1, 2, 4 and square to zero.
A local exponent a in 0,...,7 encodes its three bits and has weight a.
O_a is the sum of distinct monomials with sorted local exponents a;
Gamma_k is the sum of all squarefree monomials of weight k.

The target is the weight-29 part of prod_i(x_i+y_i) e_3(z), plus
Gamma_5 times sum_{|I|=4} sum_{o notin I} z_I prod_{k!=o} x_k.
The first part requires exactly one x and eight y. The script expands both
target pieces directly, checking their orbit coefficients and sizes.

For a fixed output monomial b, a source monomial contributes if and only
if a_i is a bitwise subset of b_i at every labeled slot. The complementary
Gamma monomial is unique and has the required weight by homogeneity.
The dynamic program makes those choices one slot at a time, retaining only
multiplicity states reached an odd number of times. Its final state gives
the coefficient of b in Gamma_k O_a without an orbit-size factor.

Both sides are symmetric and homogeneous of weight 29, so checking every
sorted output tuple proves the identity. This checker uses no matrix or
Lucas compression. It verifies only the polar component; it makes no claim
about the remaining odd symbol mu_59 or the complete VOA divisibility goal.

The separate local check works in F_2[t,u_1,...,u_14]/(t^2,u_i^2-t u_i).
For elementary symmetric polynomials, a product e_a e_b can retain only
disjoint supports or supports with exactly one common index. For a fixed
output support, these have binomial(a+b,a) and
(a+b-1)*binomial(a+b-2,a-1) choices, respectively. The latter contributes
one t; two common indices vanish. This proves the multiplication formula
used below, including its interpretation when an input already has a t.
The local Q symbol is also computed independently by integer finite
differences before reduction modulo two.
"""

import json
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb
from pathlib import Path


SLOT_COUNT = 9
WEIGHT = 29
CERTIFICATE_PATH = Path(__file__).with_name("ten-block-charge168-odd-symbol.json")
T_ORBITS = (
    (2, 2, 2, 2, 2, 2, 5, 6, 6),
    (1, 2, 2, 2, 2, 2, 6, 6, 6),
)
BETA_ORBIT = (0, 1, 1, 1, 1, 5, 5, 5, 5)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def multiplicity(orbit):
    return tuple(orbit.count(a) for a in range(8))


def local_product(left, right):
    """Multiply sums of pairs (t power, elementary degree) in 14 variables."""
    result = set()
    for t_left, a in left:
        for t_right, b in right:
            t_power = t_left + t_right
            contributions = []
            if t_power < 2 and a + b <= 14 and comb(a + b, a) % 2:
                contributions.append((t_power, a + b))
            if (
                t_power + 1 < 2
                and a >= 1
                and b >= 1
                and a + b - 1 <= 14
                and ((a + b - 1) * comb(a + b - 2, a - 1)) % 2
            ):
                contributions.append((t_power + 1, a + b - 1))
            for term in contributions:
                if term in result:
                    result.remove(term)
                else:
                    result.add(term)
    return result


def check_local_symbol():
    one = {(0, 0)}
    x = {(0, 2), (1, 1)}
    y = {(0, 4)}
    z = {(0, 8)}
    for name, symbol in (("X", x), ("Y", y), ("Z", z)):
        require(not local_product(symbol, symbol), f"{name} is not square-zero")

    h = x ^ y
    b = local_product(z, h)
    v = local_product(one ^ z, h)
    require(h == {(0, 2), (0, 4), (1, 1)}, "Wrong H symbol")
    require(b == {(0, 10), (0, 12), (1, 9)}, "Wrong B=ZH symbol")
    require(
        v == {(0, 2), (0, 4), (0, 10), (0, 12), (1, 1), (1, 9)},
        "Wrong V=(1+Z)H symbol",
    )
    q_factored = local_product(local_product(one ^ x, one ^ y), one ^ z)

    q_differences = set()
    for degree in range(15):
        difference = sum(
            (-1) ** (degree - weight)
            * comb(degree, weight)
            * (-1) ** ((weight + 1) // 2)
            for weight in range(degree + 1)
        )
        normalization = 2 ** ((degree + 1) // 2)
        require(difference % normalization == 0, "Q violates the local filtration")
        if (difference // normalization) % 2:
            q_differences.add((degree % 2, degree))
    expected_q = {(0, degree) for degree in range(0, 15, 2)} | {
        (1, degree) for degree in (1, 5, 9, 13)
    }
    require(q_differences == expected_q, "Wrong normalized finite differences of Q")
    require(q_factored == q_differences, "Q differs from (1+X)(1+Y)(1+Z)")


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
        "Expected weight 29",
    )
    groups = data["multiplier_orbits"]
    require(isinstance(groups, dict), "Multiplier orbits must form a JSON object")
    require(set(groups) == {"6", "8", "16"}, "Unexpected Gamma multipliers")

    sources = []
    for k, expected_count in ((6, 1), (8, 5), (16, 2)):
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
    require(len(sources) == 8, "Expected eight multiplier orbits")
    return sources


def check_target_extraction():
    """Expand the polar core and the minimal symmetrized W expression."""
    core = Counter()
    for support in combinations(range(SLOT_COUNT), 3):
        for local_choices in product((1, 2), repeat=SLOT_COUNT):
            if sum(local_choices) + 4 * len(support) != WEIGHT:
                continue
            require(local_choices.count(1) == 1, "Core does not have exactly one x")
            term = tuple(
                local_choices[i] + 4 * (i in support) for i in range(SLOT_COUNT)
            )
            core[term] += 1
    require(len(core) == 756, "Wrong number of weight-29 core monomials")
    require(all(n == 1 for n in core.values()), "Wrong core coefficient")
    core_orbits = Counter(tuple(sorted(term)) for term in core)
    require(
        core_orbits == Counter({T_ORBITS[0]: 252, T_ORBITS[1]: 504}),
        "Core does not have the two claimed orbits",
    )

    beta = Counter()
    summand_count = 0
    for support in combinations(range(SLOT_COUNT), 4):
        for omitted in range(SLOT_COUNT):
            if omitted in support:
                continue
            term = tuple(
                4 * (i in support) + int(i != omitted) for i in range(SLOT_COUNT)
            )
            require(sum(term) == 24, "Beta summand has wrong weight")
            beta[term] += 1
            summand_count += 1
    require(summand_count == 630, "Wrong number of minimal beta summands")
    require(len(beta) == 630, "Minimal beta has repeated monomials")
    require(all(n == 1 for n in beta.values()), "Wrong minimal beta coefficient")
    beta_orbits = Counter(tuple(sorted(term)) for term in beta)
    require(
        beta_orbits == Counter({BETA_ORBIT: 630}),
        "Minimal beta does not have the claimed orbit",
    )


def main():
    check_local_symbol()
    sources = read_certificate()
    all_orbits = tuple(combinations_with_replacement(range(8), SLOT_COUNT))
    orbit_counts = Counter(map(sum, all_orbits))
    expected_counts = {13: 75, 21: 268, 23: 325, 24: 354, 29: 454}
    for degree, expected in expected_counts.items():
        require(orbit_counts[degree] == expected, f"Wrong weight-{degree} orbit count")
    check_target_extraction()

    beta_counts = multiplicity(BETA_ORBIT)
    target_support = 0
    checked = 0
    for output in all_orbits:
        if sum(output) != WEIGHT:
            continue
        target = int(output in T_ORBITS) ^ coefficient(output, beta_counts)
        actual = 0
        for _, counts in sources:
            actual ^= coefficient(output, counts)
        require(actual == target, f"Coefficient mismatch at output orbit {output}")
        target_support += target
        checked += 1
    require(checked == 454, "Wrong number of checked output orbits")
    require(target_support == 6, "Wrong target support size")

    print("PASS: local Rees squares, H/B/V factorizations, and all 15 Q differences")
    print("PASS: orbit counts 13=75, 21=268, 23=325, 24=354, 29=454")
    print("PASS: core orbits have 252 and 504 monomials; minimal beta has 630")
    print("PASS: 8 multiplier orbits; all 454 output coefficients; 6 target orbits")


if __name__ == "__main__":
    main()
