"""Independently verify the saved genus-three weight-36 row certificate.

Run with ``uv run python genus_three_box_three_verify.py --output RESULT.json``.
This verifier uses Python integers and fractions, not Sage, HNF, or the
certificate-construction script. It rebuilds all 102 spanning columns from
the reviewed raw Fourier data and checks the saved identity on each column.
It does not certify the Fourier expansion engine or a determining box.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from functools import cache
import hashlib
import json
from math import lcm
from pathlib import Path
import time


SOURCE_SHA256 = "e612997a4572ff8f27bc2f35e983fd390e659f22ab8be2b312996f6ada690b81"
NAMES = (
    "Alpha4", "Alpha6", "Alpha10", "Alpha12", "Alpha12p", "Beta14",
    "Alpha16", "Beta16", "Chi18", "Alpha18", "Alpha20", "Gamma20",
    "Beta22", "Beta22p", "Alpha24", "Gamma24", "Gamma26", "Chi28",
    "Alpha30",
)
ELLIPTIC = (-27302400, 108900, -672, 1)


def buckets(polynomial):
    result = defaultdict(list)
    for key, coefficient in polynomial.items():
        result[key[:3]].append((key[3:], coefficient))
    return result


def weighted_monomials(weights, target):
    result = []

    def visit(position, remaining, exponent):
        if position == len(weights):
            if remaining == 0:
                result.append(tuple(exponent))
            return
        for power in range(remaining // weights[position] + 1):
            visit(position + 1, remaining - power * weights[position],
                  exponent + [power])

    visit(0, target, [])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    directory = Path(__file__).resolve().parent
    parser.add_argument("--data", type=Path,
                        default=directory / "genus_three_raw_box3.json")
    parser.add_argument("--certificate", type=Path,
                        default=directory / "genus_three_box_three_result.json")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    raw_bytes = args.data.read_bytes()
    certificate_bytes = args.certificate.read_bytes()
    data = json.loads(raw_bytes)
    certificate = json.loads(certificate_bytes)
    assert hashlib.sha256(raw_bytes).hexdigest() == certificate["input_sha256"]
    assert data["source_sha256"] == certificate["source_sha256"] == SOURCE_SHA256
    assert data["diagonal_cutoff"] == certificate["box"] == 3
    assert data["complete"] and data["generator_count"] == len(NAMES)
    assert data["index_convention"] == [
        "T11", "T22", "T33", "2T12", "2T13", "2T23",
    ]
    assert tuple(certificate["generator_order"]) == NAMES
    scalings = certificate["column_divisor_exponents"]
    assert len(scalings) == len(NAMES)
    weights = [data["generator"][name]["weight"] for name in NAMES]
    assert weights == [int("".join(filter(str.isdigit, name))) for name in NAMES]
    generator = []
    for name, valuation in zip(NAMES, scalings):
        polynomial = {}
        for row in data["generator"][name]["rows"]:
            assert len(row) == 7 and all(type(value) is int for value in row)
            key, coefficient = tuple(row[:6]), row[6]
            a, b, c, x, y, z = key
            assert all(0 <= value <= 3 for value in (a, b, c))
            assert 4*a*b >= x*x and 4*a*c >= y*y and 4*b*c >= z*z
            assert 4*a*b*c + x*y*z - a*z*z - b*y*y - c*x*x >= 0
            assert key not in polynomial and coefficient % 2**valuation == 0
            polynomial[key] = coefficient // 2**valuation
        generator.append(polynomial)

    row = {}
    for item in certificate["certificate_for_32"]:
        key = tuple(item["index"])
        assert key not in row
        row[key] = Fraction(int(item["numerator"]), int(item["denominator"]))
    assert all(value and value.denominator % 2 for value in row.values())
    denominator = lcm(*(value.denominator for value in row.values()))
    assert denominator == 55
    integer_row = {key: int(denominator * value) for key, value in row.items()}
    columns = weighted_monomials(weights, 36)
    assert len(columns) == certificate["columns"] == 102
    assert columns == [tuple(exponent) for exponent in certificate["spanning_monomials"]]

    @cache
    def expansion(exponent):
        if not any(exponent):
            return {(0, 0, 0, 0, 0, 0): 1}
        # Peel the first factor, independently of the constructor's last-factor
        # recursion. Nonnegative diagonals make the box truncation exact.
        position = next(i for i, power in enumerate(exponent) if power)
        previous = list(exponent)
        previous[position] -= 1
        result = defaultdict(int)
        for left, left_terms in buckets(expansion(tuple(previous))).items():
            for right, right_terms in buckets(generator[position]).items():
                diagonal = tuple(a + b for a, b in zip(left, right))
                if any(value > 3 for value in diagonal):
                    continue
                for x, coefficient_x in left_terms:
                    for y, coefficient_y in right_terms:
                        key = diagonal + tuple(a + b for a, b in zip(x, y))
                        result[key] += coefficient_x * coefficient_y
        return {key: value for key, value in result.items() if value}

    for number, exponent in enumerate(columns):
        polynomial = expansion(exponent)
        from_certificate = sum(value * polynomial.get(key, 0)
                               for key, value in integer_row.items())
        from_fourier = sum(value * ELLIPTIC[key[0]] * ELLIPTIC[key[1]]
                           * ELLIPTIC[key[2]] for key, value in polynomial.items())
        if any(exponent[i] for i in range(len(NAMES))
               if NAMES[i] not in ("Alpha6", "Alpha12", "Alpha12p")):
            from_source = Fraction(0)
        else:
            a, b, c = (exponent[NAMES.index(name)]
                       for name in ("Alpha6", "Alpha12", "Alpha12p"))
            assert a % 2 == 0
            # Independent source CM normalization: Delta=1/256 in each
            # elliptic factor; raw A6^2=-3^9, A12=36, A12p=-54.
            from_source = Fraction(
                2**72 * (-3**9)**(a//2) * 36**b * (-54)**c,
                2**sum(power * valuation for power, valuation
                       in zip(exponent, scalings)),
            )
        assert from_fourier == from_source, (number, "Fourier/source functional")
        assert 32 * from_certificate == denominator * from_source, (
            number, "integer certificate identity",
        )

    result = {
        "result": "PASS",
        "input_sha256": hashlib.sha256(raw_bytes).hexdigest(),
        "certificate_sha256": hashlib.sha256(certificate_bytes).hexdigest(),
        "source_sha256": SOURCE_SHA256,
        "spanning_columns_checked": len(columns),
        "nonzero_certificate_rows": len(row),
        "common_odd_denominator": denominator,
        "identity": "55 lambda = 32 sum_T n_T a(T), with integer n_T",
        "direct_full_box_functional_and_source_CM_agree": True,
        "scope": "Functional identity only; no determining-box or global-integrality claim.",
    }
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({**result, "seconds": time.monotonic() - started}, sort_keys=True))


if __name__ == "__main__":
    main()
