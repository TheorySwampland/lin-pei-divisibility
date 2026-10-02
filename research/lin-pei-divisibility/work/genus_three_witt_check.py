"""Audit the full triple-diagonal restriction of the raw box-three data.

Run with ``uv run python genus_three_witt_check.py <raw-json> [--output <json>]``.

The expected restrictions are independent of the Fourier expansion engine:
raw Alpha4 and Alpha6 have constants 14 and 8 and restrict to 14 E4^tensor3
and 8 E6^tensor3. Raw Alpha12 is 2^21 times the primitive Miyawaki form H,
whose restriction is 288 Delta^tensor3. Raw Alpha12p is 2^15(X-12H), so
its restriction is 2^15(12 sym(E4^3,Delta,Delta)-27648 Delta^tensor3).
The last identity follows from the Niemeier interpolation formula in
Nagaoka--Takemori, arXiv:1504.06715, Theorem 1. The other fifteen raw LR
generators restrict to zero term by term: each source theta monomial has
an odd elliptic characteristic in at least one factor. These claims are
also recorded in the independent source-orbit and CM audits.

This validates all 64 diagonal coefficient triples for each generator.
It certifies neither higher Fourier coefficients nor an integral basis.
"""

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path


SOURCE_SHA256 = "e612997a4572ff8f27bc2f35e983fd390e659f22ab8be2b312996f6ada690b81"
NAMES = ("Alpha4", "Alpha6", "Alpha10", "Alpha12", "Alpha12p", "Beta14",
         "Alpha16", "Beta16", "Chi18", "Alpha18", "Alpha20", "Gamma20",
         "Beta22", "Beta22p", "Alpha24", "Gamma24", "Gamma26", "Chi28",
         "Alpha30")
E4 = (1, 240, 2160, 6720)
E6 = (1, -504, -16632, -122976)
DELTA = (0, 1, -24, 252)
E4_CUBE = (1, 720, 179280, 16954560)


def expected(name, diagonal):
    a, b, c = diagonal
    if name == "Alpha4":
        return 14 * E4[a] * E4[b] * E4[c]
    if name == "Alpha6":
        return 8 * E6[a] * E6[b] * E6[c]
    delta_product = DELTA[a] * DELTA[b] * DELTA[c]
    if name == "Alpha12":
        return 2**21 * 288 * delta_product
    if name == "Alpha12p":
        symmetric = (E4_CUBE[a] * DELTA[b] * DELTA[c]
                     + DELTA[a] * E4_CUBE[b] * DELTA[c]
                     + DELTA[a] * DELTA[b] * E4_CUBE[c])
        return 2**15 * (12 * symmetric - 27648 * delta_product)
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    raw = args.input.read_bytes()
    data = json.loads(raw)
    assert data["source_sha256"] == SOURCE_SHA256
    assert data["diagonal_cutoff"] == 3
    assert data["index_convention"] == ["T11", "T22", "T33", "2T12", "2T13", "2T23"]
    assert set(data["generator"]) == set(NAMES)
    records = []
    for name in NAMES:
        item = data["generator"][name]
        witt = dict.fromkeys(itertools.product(range(4), repeat=3), 0)
        seen = set()
        gcd = 0
        for row in item["rows"]:
            assert len(row) == 7 and all(type(value) is int for value in row)
            a, b, c, x, y, z, coefficient = row
            assert coefficient != 0
            assert all(0 <= value <= 3 for value in (a, b, c))
            assert 4*a*b >= x*x and 4*a*c >= y*y and 4*b*c >= z*z
            assert 4*a*b*c + x*y*z - a*z*z - b*y*y - c*x*x >= 0
            index = tuple(row[:6])
            assert index not in seen
            seen.add(index)
            gcd = math.gcd(gcd, coefficient)
            witt[a, b, c] += coefficient
        for diagonal, value in witt.items():
            assert value == expected(name, diagonal), (name, diagonal, value,
                                                      expected(name, diagonal))
        records.append({"name": name, "support": len(seen),
                        "bounded_coefficient_gcd": str(gcd),
                        "witt_diagonal_triples_checked": len(witt), "result": "PASS"})
    result = {
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "source_sha256": SOURCE_SHA256,
        "diagonal_cutoff": 3,
        "total_witt_diagonal_triples_checked": 19 * 64,
        "positive_semidefinite_indices_and_unique_integer_rows_checked": True,
        "generator": records,
        "result": "PASS",
    }
    output = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(output)
    print(json.dumps({"result": "PASS", "generators": 19,
                      "witt_diagonal_triples": 19 * 64,
                      "input_sha256": result["input_sha256"]}))


if __name__ == "__main__":
    main()
