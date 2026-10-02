"""Certify exact-arithmetic bounds for the raw LR theta polynomials at box 3.

Run with ``uv run python genus_three_theta_bound.py <source-or-tar>``.
The optional ``--output <path>`` saves the JSON certificate.
Pinned source: https://arxiv.org/src/1907.07431v3, member anc/SiegelMF.txt.

For a theta monomial of total degree d, let m_i count factors whose upper
characteristic in coordinate i is odd, counting multiplicity. Ignoring phases,
the number of vector tuples with scaled diagonal at most 24 is the product of
the three coefficients sums of theta_even**(d-m_i)*theta_odd**m_i, truncated
at degree 24. This bounds the L1 norm of the six-variable expansion, even
before any cancellation. The same argument applies to every partial product.

The largest such one-coordinate count for d <= 60 is 3387774105. Its cube
has 95 bits. Multiplication by the largest generator's 90720 source terms
still has only 112 bits. An orbit numerator before division by six has at
most 115 bits. Signed 128-bit arithmetic therefore suffices for
all accepted coefficient products and accumulations in these 19 expansions.
Rejected index pairs must be discarded before coefficient multiplication.
This certificate does not cover later products of generators at weight 36.
"""

import argparse
import collections
import hashlib
import json
from pathlib import Path
import re
import tarfile


SOURCE_SHA256 = "e612997a4572ff8f27bc2f35e983fd390e659f22ab8be2b312996f6ada690b81"
LETTERS = "abcdefghijklmnopqrABCDEFGHIJKLMNOPQR"
# The ancillary header labels the all-zero characteristic 64; use index 0.
INDICES = (31, 27, 56, 48, 49, 59, 24, 16, 17, 28, 20, 21, 55, 54,
           62, 47, 12, 4, 5, 8, 0, 1, 35, 34, 42, 40, 32, 33, 3, 2,
           10, 7, 6, 14, 45, 61)
THETA_INDEX = dict(zip(LETTERS, INDICES))
SCALED_BOUND = 24
MAX_DEGREE = 60


def multiply(left, right):
    result = [0] * (SCALED_BOUND + 1)
    for i, a in enumerate(left):
        if not a:
            continue
        for j, b in enumerate(right[:SCALED_BOUND + 1 - i]):
            result[i + j] += a * b
    return result


def monomial_factors(text):
    text = "".join(text.split())
    outer = re.fullmatch(r"\(([^()]+)\)\^(\d+)", text)
    outer_power = 1
    if outer:
        text, outer_power = outer.group(1), int(outer.group(2))
    factors = []
    for factor in text.split("*"):
        match = re.fullmatch(r"([a-rA-R])(?:\^(\d+))?", factor)
        assert match, factor
        factors.append((match.group(1), outer_power * int(match.group(2) or 1)))
    return factors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if tarfile.is_tarfile(args.source):
        with tarfile.open(args.source) as archive:
            data = archive.extractfile("anc/SiegelMF.txt").read()
    else:
        data = args.source.read_bytes()
    assert hashlib.sha256(data).hexdigest() == SOURCE_SHA256
    source = re.sub(r"/\*.*?\*/", "", data.decode(), flags=re.S)

    theta = [[0] * (SCALED_BOUND + 1) for _ in range(2)]
    for value in range(-4, 5):
        theta[value % 2][value * value] += 1
    unit = [1] + [0] * SCALED_BOUND
    powers = [[unit], [unit]]
    for parity in range(2):
        for _ in range(MAX_DEGREE):
            powers[parity].append(multiply(powers[parity][-1], theta[parity]))
    row_bound = {
        (degree, odd): sum(multiply(powers[0][degree - odd], powers[1][odd]))
        for degree in range(MAX_DEGREE + 1)
        for odd in range(degree + 1)
    }
    maximum_key = max(row_bound, key=row_bound.get)
    maximum = row_bound[maximum_key]
    assert (maximum, maximum_key) == (3387774105, (60, 0))

    records = []
    for name, body in re.findall(r"(\w+)\s*:=\s*(.*?);", source, re.S):
        body = body.strip()
        if body[0] not in "+-":
            body = "+" + body
        terms = re.findall(r"([+-])([^+-]+)", body)
        weight = int(re.search(r"\d+", name).group())
        minima = collections.Counter()
        absolute_bound = 0
        for _, text in terms:
            factors = monomial_factors(text)
            degree = sum(exponent for _, exponent in factors)
            assert degree == 2 * weight <= MAX_DEGREE
            minimum = tuple(sum(exponent * ((THETA_INDEX[char] >> (5 - i)) & 1)
                                for char, exponent in factors) for i in range(3))
            if max(minimum) > SCALED_BOUND:
                continue
            minima[tuple(sorted(minimum))] += 1
            bound = 1
            for odd in minimum:
                bound *= row_bound[degree, odd]
            absolute_bound += bound
        records.append({
            "name": name,
            "weight": weight,
            "source_terms": len(terms),
            "feasible_terms": sum(minima.values()),
            "minimum_diagonal_histogram": [
                {"sorted_scaled_diagonal": list(key), "terms": value}
                for key, value in sorted(minima.items())
            ],
            "absolute_coefficient_sum_bound": str(absolute_bound),
            "bound_bits": absolute_bound.bit_length(),
        })
    assert len(records) == 19
    largest_term_count = max(record["source_terms"] for record in records)
    assert largest_term_count == 90720
    universal = maximum ** 3
    accumulation = universal * largest_term_count
    orbit_numerator = 6 * accumulation
    assert universal.bit_length() == 95
    assert accumulation.bit_length() == 112 < 127
    assert orbit_numerator.bit_length() == 115 < 127
    assert max(record["bound_bits"] for record in records) == 95
    result = {
        "source_sha256": SOURCE_SHA256,
        "diagonal_cutoff": 3,
        "maximum_theta_degree": MAX_DEGREE,
        "maximum_row_count": maximum,
        "maximum_row_degree_and_odd_count": list(maximum_key),
        "partial_product_l1_bound": str(universal),
        "generator_accumulation_l1_bound": str(accumulation),
        "orbit_numerator_before_division_by_six_bound": str(orbit_numerator),
        "signed_128_bit_arithmetic_certified": True,
        "generator": records,
    }
    output = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(output)
        print(json.dumps({"result": "PASS", "output": str(args.output),
                          "partial_product_bits": universal.bit_length(),
                          "generator_accumulation_bits": accumulation.bit_length(),
                          "orbit_numerator_bits": orbit_numerator.bit_length()}))
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
