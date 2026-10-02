"""Certify signed translation/permutation orbits of the 19 raw LR polynomials.

Run with ``uv run python genus_three_theta_orbit.py <source-or-tar>
--output <json-path> --engine-output <text-path>``.
Pinned source: https://arxiv.org/src/1907.07431v3, member anc/SiegelMF.txt.

Each source monomial has period two in the six independent period-matrix
coordinates. For an orbit of size s under the 64 translations and six
coordinate permutations, its complete signed contribution is

    representative_sign * s/6 * sum_permutation Proj_integral(representative).

Proj_integral retains precisely scaled keys S=8T with diagonal divisible by
8 and off-diagonal divisible by 4. The formula follows by averaging the 64
translation characters, so it is an exact cancellation certificate for all
fractional exponents, rather than a numerical omission of those exponents.

The output includes only orbits with a possible term in diagonal box 3.
The complete raw polynomial, including omitted orbits, is checked first.
"""

import argparse
import collections
import hashlib
import itertools
import json
from pathlib import Path
import re
import tarfile
import time

from genus_three_theta_bound import (
    INDICES, LETTERS, SOURCE_SHA256, THETA_INDEX, monomial_factors,
)


def characteristic(index):
    return (tuple((index >> (5 - i)) & 1 for i in range(3)),
            tuple((index >> (2 - i)) & 1 for i in range(3)))


def index_of(upper, lower):
    return sum(upper[i] << (5 - i) for i in range(3)) + sum(
        lower[i] << (2 - i) for i in range(3))


def group_action():
    """All translations mod two followed by the six coordinate permutations."""
    position = {value: i for i, value in enumerate(INDICES)}
    actions = []
    coordinates = ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))
    for entries in itertools.product((0, 1), repeat=6):
        matrix = [[0] * 3 for _ in range(3)]
        for entry, (i, j) in zip(entries, coordinates):
            matrix[i][j] = matrix[j][i] = entry
        diagonal = [matrix[i][i] for i in range(3)]
        translated = []
        phases = []
        for index in INDICES:
            upper, lower = characteristic(index)
            unreduced = [lower[i] + diagonal[i] + sum(matrix[i][j] * upper[j]
                         for j in range(3)) for i in range(3)]
            reduced = [value % 2 for value in unreduced]
            carry = [(unreduced[i] - reduced[i]) // 2 for i in range(3)]
            quadratic = sum(upper[i] * matrix[i][j] * upper[j]
                            for i in range(3) for j in range(3))
            phase = (4 * sum(upper[i] * carry[i] for i in range(3))
                     - quadratic - 2 * sum(upper[i] * diagonal[i]
                                           for i in range(3))) % 8
            # Independent check from each individual summand of the theta
            # definition: translation multiplies it by zeta8**(v^t B v).
            for offset in itertools.product((-1, 0, 1), repeat=3):
                vector = [upper[i] + 2 * offset[i] for i in range(3)]
                left_phase = (2 * sum(vector[i] * lower[i] for i in range(3))
                              + sum(vector[i] * matrix[i][j] * vector[j]
                                    for i in range(3) for j in range(3))) % 8
                right_phase = (phase + 2 * sum(vector[i] * reduced[i]
                                               for i in range(3))) % 8
                assert left_phase == right_phase
            translated.append((upper, reduced))
            phases.append(phase)
        phase_entries = tuple((i, phase) for i, phase in enumerate(phases) if phase)
        for permutation in itertools.permutations(range(3)):
            direct = [position[index_of([upper[i] for i in permutation],
                                        [lower[i] for i in permutation])]
                      for upper, lower in translated]
            assert sorted(direct) == list(range(36))
            inverse = [0] * 36
            for i, j in enumerate(direct):
                inverse[j] = i
            actions.append((tuple(inverse), phase_entries))
    assert len(actions) == 384
    return actions


def minimum_diagonal(key):
    return tuple(sum(power * ((index >> (5 - i)) & 1)
                     for index, power in zip(INDICES, key)) for i in range(3))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--engine-output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    if tarfile.is_tarfile(args.source):
        with tarfile.open(args.source) as archive:
            data = archive.extractfile("anc/SiegelMF.txt").read()
    else:
        data = args.source.read_bytes()
    assert hashlib.sha256(data).hexdigest() == SOURCE_SHA256
    source = re.sub(r"/\*.*?\*/", "", data.decode(), flags=re.S)
    actions = group_action()
    position = {letter: i for i, letter in enumerate(LETTERS)}
    generators = []
    engine = []
    for name, body in re.findall(r"(\w+)\s*:=\s*(.*?);", source, re.S):
        tick = time.monotonic()
        body = body.strip()
        if body[0] not in "+-":
            body = "+" + body
        terms = re.findall(r"([+-])([^+-]+)", body)
        weight = int(re.search(r"\d+", name).group())
        polynomial = {}
        for sign, text in terms:
            key = [0] * 36
            for letter, exponent in monomial_factors(text):
                key[position[letter]] += exponent
            key = bytes(key)
            assert sum(key) == 2 * weight
            assert key not in polynomial
            polynomial[key] = 1 if sign == "+" else -1
            minimum = minimum_diagonal(key)
            assert all(value % 4 == 0 for value in minimum)
            for i, j in ((0, 1), (0, 2), (1, 2)):
                assert sum(power * ((index >> (5 - i)) & 1)
                           * ((index >> (5 - j)) & 1)
                           for index, power in zip(INDICES, key)) % 2 == 0

        visited = set()
        records = []
        complete_orbits = 0
        feasible_terms = 0
        for representative in sorted(polynomial):
            if representative in visited:
                continue
            sign = polynomial[representative]
            multiplicity = collections.Counter()
            for inverse, phases in actions:
                image = bytes(representative[i] for i in inverse)
                phase = sum(representative[i] * value for i, value in phases) % 8
                assert phase in (0, 4), (name, phase)
                image_sign = sign if phase == 0 else -sign
                assert polynomial.get(image) == image_sign, (name, "source invariance")
                multiplicity[image] += 1
            size = len(multiplicity)
            assert 384 % size == 0
            assert set(multiplicity.values()) == {384 // size}
            assert not visited.intersection(multiplicity)
            visited.update(multiplicity)
            complete_orbits += 1
            minimum = minimum_diagonal(representative)
            assert {tuple(sorted(minimum_diagonal(member)))
                    for member in multiplicity} == {tuple(sorted(minimum))}
            if max(minimum) > 24:
                continue
            feasible_terms += size
            records.append({
                "coefficient": sign,
                "orbit_size": size,
                "minimum_scaled_diagonal": list(minimum),
                "factor": [[index, power] for index, power
                           in zip(INDICES, representative) if power],
                "signed_member_sha256": hashlib.sha256(b"".join(
                    bytes([polynomial[member] + 1]) + member
                    for member in sorted(multiplicity))).hexdigest(),
            })
        assert len(visited) == len(polynomial) == len(terms)
        record = {"name": name, "weight": weight, "source_terms": len(terms),
                  "complete_orbits": complete_orbits, "feasible_terms": feasible_terms,
                  "feasible_orbits": len(records), "orbit": records}
        generators.append(record)
        engine.append(f"{name} {weight} {len(records)}")
        for orbit in records:
            fields = [orbit["coefficient"], orbit["orbit_size"], len(orbit["factor"])]
            fields += [value for pair in orbit["factor"] for value in pair]
            engine.append(" ".join(map(str, fields)))
        print(json.dumps({"name": name, "source_terms": len(terms),
                          "complete_orbits": complete_orbits,
                          "feasible_orbits": len(records), "feasible_terms": feasible_terms,
                          "seconds": time.monotonic() - tick}), flush=True)

    assert len(generators) == 19
    result = {
        "source_sha256": SOURCE_SHA256,
        "normalization": "LR raw/bold",
        "diagonal_cutoff": 3,
        "group_order": 384,
        "formula": "sign * orbit_size / 6 * sum_S3 Proj_integral(representative)",
        "fractional_cancellation": "exact average over the 64 period-two translations",
        "all_source_monomial_periods_verified": True,
        "translation_phase_checked_against_theta_summands": True,
        "all_signed_source_orbits_verified": True,
        "generator": generators,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    args.engine_output.write_text(str(len(generators)) + "\n" + "\n".join(engine) + "\n")
    print(json.dumps({"result": "PASS", "seconds": time.monotonic() - started,
                      "total_feasible_orbits": sum(r["feasible_orbits"] for r in generators)}),
          flush=True)


if __name__ == "__main__":
    main()
