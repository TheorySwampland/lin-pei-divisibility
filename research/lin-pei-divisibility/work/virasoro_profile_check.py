"""Exact grade profiles of the fixed universal pole-four normalization.

Run: uv run --with sympy python <this-file>

All zero-mode traces are recomputed from actual vacuum Virasoro products.
The only character specializations are J at c=24 and J^2 at c=48.
"""

import json
import sys
from fractions import Fraction as F
from math import comb
from pathlib import Path

from virasoro_contraction_probe import Virasoro, add_scaled, basis, sp, trace_vector
from virasoro_character_check import polynomial


def mul(a, b):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(len(a))]


def power(a, exponent):
    out = [F(1)] + [F(0)]*(len(a)-1)
    for _ in range(exponent):
        out = mul(out, a)
    return out


def inverse(a):
    assert a[0] == 1
    out = [F(1)] + [F(0)]*(len(a)-1)
    for i in range(1, len(a)):
        out[i] = -sum(a[j]*out[i-j] for j in range(1, i+1))
    return out


def valuation(value, prime):
    value = F(value)
    assert value
    result = 0
    numerator, denominator = abs(value.numerator), value.denominator
    while numerator % prime == 0:
        numerator //= prime
        result += 1
    while denominator % prime == 0:
        denominator //= prime
        result -= 1
    return result


def modular_series(order):
    sigma = lambda k, r: sum(d**r for d in range(1, k+1) if k % d == 0)
    e2 = [F(1)] + [F(-24*sigma(k, 1)) for k in range(1, order+1)]
    e4 = [F(1)] + [F(240*sigma(k, 3)) for k in range(1, order+1)]
    e6 = [F(1)] + [F(-504*sigma(k, 5)) for k in range(1, order+1)]
    delta = [F(1)] + [F(0)]*order
    for m in range(1, order+1):
        factor = [F(0)]*(order+1)
        for k in range(min(24, order//m)+1):
            factor[m*k] = F((-1)**k*comb(24, k))
        delta = mul(delta, factor)
    j = mul(power(e4, 3), inverse(delta))
    j[1] -= 744  # This array represents q J.
    assert j[:4] == [1, 0, 196884, 21493760]
    return e2, e4, e6, delta, j


def evaluate_polynomial(expression, vir, e4, e6):
    out = [F(0)]*len(e4)
    for (a, b), coefficient in sp.Poly(expression, vir.x, vir.y).terms():
        coefficient = F(coefficient)
        term = mul(power(e4, a), power(e6, b))
        out = [u + coefficient*v for u, v in zip(out, term)]
    return out


def evaluate_trace(expression, vir, jets, e4, e6):
    out = [F(0)]*len(e4)
    for index, coefficient in expression.items():
        term = mul(evaluate_polynomial(coefficient, vir, e4, e6), jets[index])
        out = [u+v for u, v in zip(out, term)]
    return out


def quadratic_trace(vir, left, right):
    """Return the genuine two-zero-mode trace as F + E2 A/12.

    F = Z(left[-1]right) - sum_{m>=2} G_{2m} Z(left[2m-1]right),
    where G_{2m} is Dong--Mason normalized.  The E2 coefficient is
    returned separately to keep the one-point formal jets modular.
    """
    regular = vir.trace_sum(vir.vertex(left, -1, right))
    for weight in range(4, sum(left)+sum(right)+1, 2):
        add_scaled(regular, vir.trace_sum(vir.vertex(left, weight-1, right)),
                   -vir.eisenstein(weight))
    regular = {j: sp.expand(v) for j, v in regular.items()}
    anomaly = vir.trace_sum(vir.vertex(left, 1, right))
    return regular, anomaly


def grade_four_anchor(charge, dimension_two):
    """Independent Virasoro-module check using o(p)=-o(a9)/24."""
    vacuum = -sp.Rational(2*charge-1, 2)*sp.Matrix([
        [36, 6*(charge+8)], [-60, -36]])
    a1 = sp.Matrix([[0, 0], [3, 10]])
    a2 = sp.Matrix([[sp.Rational(charge, 2)+8, 12], [0, 0]])
    primary = (a1*a2-a2*a1)/2
    return F(sp.trace(vacuum**2)+(dimension_two-1)*sp.trace(primary**2))


def profile(n, create=False):
    order = n+4
    vir = Virasoro(24*n)
    weight_nine = basis(9)
    derivative = sp.Matrix.hstack(*[
        sp.Matrix([vir.act(-1, state).get(term, 0) for term in weight_nine])
        for state in basis(8)])
    a9 = vir.product({(2, 2): 1}, 0, {(3, 3): 1})
    add_scaled(a9, {(3, 2, 2, 2): 1}, 24)
    vector = sp.Matrix([a9.get(term, 0) for term in weight_nine])
    assert derivative.row_join(vector).rank() == derivative.rank()
    e2, e4, e6, delta, j = modular_series(order)
    character = power(j, n)  # q^n J^n, through the required ordinary grade.
    assert character[1] == 0 and all(value >= 5 for value in character[4:])
    jets = [character]
    for r in range(12):
        correction = mul(e2, jets[-1])
        jets.append([(s-n)*value-F(r, 6)*correction[s]
                     for s, value in enumerate(jets[-1])])
    data = json.loads(Path(__file__).with_name(
        "virasoro_character_certificate.json").read_text())
    denominator_data = data["central_denominator"]
    denominator = int(denominator_data["constant"])
    for factor in denominator_data["factors"]:
        denominator *= polynomial(factor["c_coefficients"], 24*n)**factor["multiplicity"]
    denominator *= 1728**4
    inverse_delta4 = power(inverse(delta), 4)
    beta = [F(0)]*(order+1)
    row_profiles = []
    anomalies, traces = [], []
    for i, row in enumerate(data["rows"], 1):
        left, right = tuple(row["left"]), tuple(row["right"])
        numerator = sum(polynomial(term["c_coefficients"], 24*n)
                        *vir.x**term["e4"]*vir.y**term["e6"]
                        for term in row["numerator"])
        multiplier = mul(evaluate_polynomial(numerator, vir, e4, e6), inverse_delta4)
        multiplier = [value/F(denominator) for value in multiplier]
        regular, anomaly = quadratic_trace(vir, left, right)
        trace = evaluate_trace(regular, vir, jets, e4, e6)
        anomalous = mul(e2, evaluate_trace(anomaly, vir, jets, e4, e6))
        trace = [a+b/12 for a, b in zip(trace, anomalous)]
        assert trace[:4] == [0, 0, 0, 0]
        if i == 1:
            assert trace[4] == grade_four_anchor(24*n, character[2])
        anomalies.append(anomaly)
        traces.append(trace)
        row_profile = [2*n*multiplier[n-s+4]*trace[s] for s in range(order+1)]
        row_profiles.append(row_profile)
        beta = [a+b for a, b in zip(beta, row_profile)]
        print(f"Recomputed c={24*n} quadratic trace {i}/10.", flush=True)
    expected_constant = F(n, 6)*mul(e2, character)[n]
    assert sum(beta) == expected_constant
    print(f"c={24*n}: beta={[str(value) for value in beta]}", flush=True)
    print(f"c={24*n}: total={sum(beta)}", flush=True)
    assert all(value.denominator > 1 for value in beta[4:])
    expected_valuations = {1: [(-5, -4), (-5, -4)],
                           2: [(-6, -8), (-9, -8), (-9, -6)]}
    assert [(valuation(value, 2), valuation(value, 3)) for value in beta[4:]] \
        == expected_valuations[n]
    labels, columns = [], []
    for i, row in enumerate(data["rows"]):
        gap = 48-row["contraction_weight"]
        for a in range(gap//4+1):
            for b in range(gap//6+1):
                if 4*a+6*b == gap:
                    labels.append((i, a, b))
                    columns.append(trace_vector(vir, {
                        j: value*vir.x**a*vir.y**b
                        for j, value in anomalies[i].items()}, 48))
    matrix = sp.Matrix.hstack(*columns)
    assert matrix.cols == 26 and len(matrix.rref()[1]) == 24
    profile_columns = []
    for i, a, b in labels:
        multiplier = mul(mul(power(e4, a), power(e6, b)), inverse_delta4)
        profile_columns.append(sp.Matrix([
            sp.Rational(2*n*multiplier[n-s+4]*traces[i][s])
            for s in range(order+1)]))
    profile_matrix = sp.Matrix.hstack(*profile_columns)
    if create:
        kernel = matrix.nullspace()
        assert len(kernel) == 2
        images = [profile_matrix*vector for vector in kernel]
        if n == 1:
            index = next(i for i, image in enumerate(images) if image[4])
            corrections = [kernel[index]/images[index][4]]
        else:
            block = sp.Matrix.hstack(*images)[4:6, :]
            assert block.det() != 0
            corrections = list((sp.Matrix.hstack(*kernel)*block.inv()).columnspace())
    else:
        certificate = json.loads(Path(__file__).with_name(
            "virasoro_profile_certificate.json").read_text())[str(24*n)]
        assert certificate["labels"] == [list(label) for label in labels]
        assert certificate["fixed_profile"] == [str(value) for value in beta]
        corrections = [sp.Matrix([sp.Rational(value) for value in column])
                       for column in certificate["correction_columns"]]
    assert len(corrections) == n
    images = []
    for i, vector in enumerate(corrections):
        assert matrix*vector == sp.zeros(matrix.rows, 1)
        image = profile_matrix*vector
        expected = sp.zeros(order+1, 1)
        expected[4+i], expected[order] = 1, -1
        assert image == expected
        images.append(image)
    print(f"c={24*n}: exact formal syzygies give every zero-sum active profile.", flush=True)
    target = sp.Matrix([0]*order+[expected_constant])
    repaired = sp.Matrix(beta)
    for i, image in enumerate(images):
        repaired -= beta[4+i]*image
    assert repaired == target
    assert all(value.q == 1 and value.p % 2 == 0 for value in repaired)
    if not create:
        assert certificate["repaired_profile"] == [str(value) for value in repaired]
    print(f"c={24*n}: repaired profile={list(repaired)}", flush=True)
    return {
        "labels": labels,
        "correction_columns": [[str(value) for value in vector] for vector in corrections],
        "fixed_profile": [str(value) for value in beta],
        "repaired_profile": [str(value) for value in repaired],
    }


def main():
    create = "--write-certificate" in sys.argv
    results = {}
    for n in (1, 2):
        results[str(24*n)] = profile(n, create)
    if create:
        Path(__file__).with_name("virasoro_profile_certificate.json").write_text(
            json.dumps(results, indent=2)+"\n")


if __name__ == "__main__":
    main()
