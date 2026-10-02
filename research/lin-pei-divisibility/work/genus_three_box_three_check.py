"""Exact finite-row arithmetic for the genus-three weight-36 space.

Run with ``uv run sage -python genus_three_box_three_check.py DATA.json``.
The input contains the complete integral Fourier expansions of the nineteen
raw Lercier--Ritzenthaler generators through diagonal box three.  This script
does not infer Fourier integrality from a truncated expansion.  It constructs
an exact row identity on their 102 weight-36 spanning monomials.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations, product
import hashlib
import json
from math import isqrt
from pathlib import Path
import time


GENERATOR = (
    "Alpha4", "Alpha6", "Alpha10", "Alpha12", "Alpha12p", "Beta14",
    "Alpha16", "Beta16", "Chi18", "Alpha18", "Alpha20", "Gamma20",
    "Beta22", "Beta22p", "Alpha24", "Gamma24", "Gamma26", "Chi28",
    "Alpha30",
)
WEIGHT = (4, 6, 10, 12, 12, 14, 16, 16, 18, 18, 20, 20, 22, 22, 24, 24, 26, 28, 30)
# These column scalings reduce the integers in the calculation.  The row
# certificate uses only rational spanning and does not assume these basis
# forms are integral.  Independently, the scalings are certified by polynomial
# substitution and the primitive weight-twelve basis (for Alpha12/Alpha12p).
DIVISOR_EXPONENT = (1, 3, 12, 21, 15, 15, 14, 18, 28, 15, 24, 28, 30, 26, 27, 31, 30, 42, 36)
BOX = 3
ELLIPTIC_FUNCTIONAL = (-27302400, 108900, -672, 1)
ZERO = (0, 0, 0, 0, 0, 0)


def emit(**entry):
    print(json.dumps(entry, sort_keys=True), flush=True)


def indices(box):
    """Keys are (T11,T22,T33,2T12,2T13,2T23)."""
    for a, b, c in product(range(box + 1), repeat=3):
        for x in range(-isqrt(4*a*b), isqrt(4*a*b) + 1):
            for y in range(-isqrt(4*a*c), isqrt(4*a*c) + 1):
                for z in range(-isqrt(4*b*c), isqrt(4*b*c) + 1):
                    if 4*a*b*c + x*y*z - a*z*z - b*y*y - c*x*x >= 0:
                        yield (a, b, c, x, y, z)


def gram(key):
    a, b, c, x, y, z = key
    return ((2*a, x, y), (x, 2*b, z), (y, z, 2*c))


def key_from_gram(m):
    assert all(m[i][i] % 2 == 0 for i in range(3))
    return (m[0][0]//2, m[1][1]//2, m[2][2]//2,
            m[0][1], m[0][2], m[1][2])


@lru_cache(maxsize=None)
def representative(key):
    m = gram(key)
    return min(
        (m[p[0]][p[0]]//2, m[p[1]][p[1]]//2, m[p[2]][p[2]]//2,
         s*m[p[0]][p[1]], t*m[p[0]][p[2]], s*t*m[p[1]][p[2]])
        for p in permutations(range(3)) for s, t in product((1, -1), repeat=2)
    )


def validate_series(series, all_index, name):
    allowed = set(all_index)
    assert set(series) <= allowed, (name, "index outside integral PSD box")
    for key in all_index:
        value = series.get(key, 0)
        assert value == series.get(representative(key), 0), (name, key, "signed permutation")
        m = gram(key)
        for i, j in permutations(range(3), 2):
            # U has column i equal to e_i + e_j and all other columns fixed.
            new = [list(row) for row in m]
            new[i][i] = m[i][i] + 2*m[i][j] + m[j][j]
            if new[i][i] > 2*BOX:
                continue
            for k in range(3):
                if k != i:
                    new[i][k] = new[k][i] = m[i][k] + m[j][k]
            transformed = key_from_gram(new)
            assert value == series.get(transformed, 0), (name, key, transformed, "GL3 shear")


def multiply(left, right):
    left_bucket = defaultdict(list)
    right_bucket = defaultdict(list)
    for key, coefficient in left.items():
        left_bucket[key[:3]].append((key[3:], coefficient))
    for key, coefficient in right.items():
        right_bucket[key[:3]].append((key[3:], coefficient))
    result = defaultdict(int)
    for a, aa in left_bucket.items():
        for b, bb in right_bucket.items():
            diagonal = tuple(x + y for x, y in zip(a, b))
            if max(diagonal) > BOX:
                continue
            for x, cx in aa:
                for y, cy in bb:
                    key = diagonal + tuple(u + v for u, v in zip(x, y))
                    result[key] += cx*cy
    return {key: value for key, value in result.items() if value}


def monomials(target, position=0):
    if position == len(WEIGHT):
        if target == 0:
            yield ()
        return
    for exponent in range(target//WEIGHT[position] + 1):
        for tail in monomials(target - exponent*WEIGHT[position], position + 1):
            yield (exponent,) + tail


def cm_functional(exponent):
    if any(e for i, e in enumerate(exponent) if i not in (1, 3, 4)):
        return 0
    assert exponent[1] % 2 == 0
    r, b, c = exponent[1]//2, exponent[3], exponent[4]
    assert r + b + c == 3
    numerator = (-1)**(r+c) * 2**(72+2*b+c) * 3**(9*r+2*b+3*c)
    denominator = 2**sum(e*v for e, v in zip(exponent, DIVISOR_EXPONENT))
    assert numerator % denominator == 0
    return numerator//denominator


def read_data(path):
    data = json.loads(path.read_text())
    assert data["diagonal_cutoff"] == BOX
    assert data["normalization"] in ("LR raw/bold", "raw LR bold, unscaled")
    assert data["complete"] and data["generator_count"] == len(GENERATOR)
    assert data["index_convention"] == ["T11", "T22", "T33", "2T12", "2T13", "2T23"]
    result = []
    for name, valuation in zip(GENERATOR, DIVISOR_EXPONENT):
        raw = data["generator"][name]["rows"]
        series = {}
        for row in raw:
            assert len(row) == 7
            key, value = tuple(map(int, row[:6])), int(row[6])
            assert key not in series
            assert value % 2**valuation == 0, (name, key, "certified divisor")
            if value:
                series[key] = value//2**valuation
        result.append(series)
    return {key: value for key, value in data.items() if key != "generator"}, result


def row_certificate(rows, functional, orbit, output):
    from sage.all import GF, matrix, vector, QQ, ZZ

    tick = time.monotonic()
    a = matrix(ZZ, rows)
    target = vector(QQ, functional)
    h = a.hermite_form(include_zero_rows=False)
    pivot = h.pivots()
    square = h.matrix_from_columns(pivot)
    coordinates = square.transpose().solve_right(vector(QQ, [target[i] for i in pivot]))
    assert coordinates*h == target, "CM functional is not in the rational row span"
    valuation = min(q.valuation(2) for q in coordinates if q)
    emit(stage="row_lattice", rank=h.nrows(), valuation=int(valuation),
         seconds=time.monotonic()-tick)
    cert = None
    candidate = None
    if valuation >= 5:
        # Express the original rows in the HNF basis by exact triangular
        # division.  This avoids computing a large integer HNF transformation.
        row_coordinates = []
        for row in a.rows():
            c = []
            for j, p in enumerate(pivot):
                numerator = row[p] - sum(c[i]*square[i, j] for i in range(j))
                q, remainder = numerator.quo_rem(square[j, j])
                assert remainder == 0
                c.append(q)
            row_coordinates.append(c)
        c = matrix(ZZ, row_coordinates)
        assert c*h == a
        selected = tuple(c.change_ring(GF(2)).transpose().pivots())
        assert len(selected) == h.nrows()
        local_basis = c.matrix_from_rows(selected)
        coefficient = local_basis.transpose().solve_right(coordinates/32)
        cert = vector(QQ, [0]*a.nrows())
        for i, q in zip(selected, coefficient):
            cert[i] = q
        assert all(q.denominator() % 2 for q in cert)
        assert cert*a == target/32
    else:
        # A finite-box candidate records why these rows alone are insufficient.
        # It is an actual rational modular form, but global integrality is not
        # asserted: its coefficients outside the selected rows remain unchecked.
        j = next(i for i, q in enumerate(coordinates) if q and q.valuation(2) == valuation)
        unit = vector(QQ, [int(i == j) for i in range(h.nrows())])
        pivot_coordinates = square.solve_right(unit)
        candidate_vector = vector(QQ, [0]*a.ncols())
        for i, q in zip(pivot, pivot_coordinates):
            candidate_vector[i] = q
        assert h*candidate_vector == unit
        assert all(q.denominator() == 1 for q in a*candidate_vector)
        candidate_value = target.dot_product(candidate_vector)
        assert candidate_value == coordinates[j]
        candidate = {
            "column_coefficients": [
                {"column": i, "numerator": str(q.numerator()),
                 "denominator": str(q.denominator())}
                for i, q in enumerate(candidate_vector) if q
            ],
            "functional_numerator": str(candidate_value.numerator()),
            "functional_denominator": str(candidate_value.denominator()),
            "all_selected_coefficients_integral": True,
            "global_integrality": "Not established by this finite-row calculation.",
        }
    result = {
        "box": BOX, "columns": a.ncols(), "rows": a.nrows(),
        "rank": h.nrows(), "functional_divisibility_valuation": int(valuation),
        "certificate_for_32": None if cert is None else [
            {"index": list(key), "numerator": str(q.numerator()),
             "denominator": str(q.denominator())}
            for key, q in zip(orbit, cert) if q
        ],
        "finite_box_candidate": candidate,
        "scope": "Exact finite-row functional identity; no full integral-lattice claim.",
    }
    output.write_text(json.dumps(result, indent=2) + "\n")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    tick = time.monotonic()
    metadata, generator = read_data(args.data)
    all_index = tuple(indices(BOX))
    orbit_size = Counter(representative(key) for key in all_index)
    orbit = tuple(sorted(orbit_size))
    assert len(all_index) == 8512 and len(orbit) == 524
    for name, series in zip(GENERATOR, generator):
        validate_series(series, all_index, name)
    emit(stage="generator_validation", seconds=time.monotonic()-tick)

    @lru_cache(maxsize=None)
    def expansion(exponent):
        if not any(exponent):
            return {ZERO: 1}
        # Peel the last factor to reuse common lower-weight prefixes.
        i = max(i for i, e in enumerate(exponent) if e)
        remaining = list(exponent)
        remaining[i] -= 1
        return multiply(expansion(tuple(remaining)), generator[i])

    spanning = tuple(monomials(36))
    assert len(spanning) == 102
    row = [[] for _ in orbit]
    functional = []
    integer_functional = [
        orbit_size[key] * ELLIPTIC_FUNCTIONAL[key[0]]
        * ELLIPTIC_FUNCTIONAL[key[1]] * ELLIPTIC_FUNCTIONAL[key[2]]
        for key in orbit
    ]
    for j, exponent in enumerate(spanning):
        series = expansion(exponent)
        column = [series.get(key, 0) for key in orbit]
        value = cm_functional(exponent)
        assert sum(a*b for a, b in zip(integer_functional, column)) == value, (
            "Fourier/CM functional mismatch", exponent)
        for destination, coefficient in zip(row, column):
            destination.append(coefficient)
        functional.append(value)
        if (j+1) % 10 == 0 or j+1 == len(spanning):
            emit(stage="spanning_expansion", completed=j+1,
                 cached=expansion.cache_info().currsize,
                 seconds=time.monotonic()-tick)
    result = row_certificate(row, functional, orbit, args.output)
    result["input_sha256"] = hashlib.sha256(args.data.read_bytes()).hexdigest()
    result["source_sha256"] = metadata["source_sha256"]
    result["generator_order"] = list(GENERATOR)
    result["column_divisor_exponents"] = list(DIVISOR_EXPONENT)
    result["spanning_monomials"] = [list(exponent) for exponent in spanning]
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    emit(stage="complete", result=str(args.output),
         certificate_for_32=result["certificate_for_32"] is not None,
         seconds=time.monotonic()-tick)


if __name__ == "__main__":
    main()
