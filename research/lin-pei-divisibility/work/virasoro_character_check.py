"""Verify universal complex character normalization by odd contractions.

Run with:
    uv run --with sympy python <this-file>

This reads a fixed polynomial certificate and recomputes every Virasoro product
with symbolic central charge.  Formal Serre jets remain independent.
"""

import json
from pathlib import Path

from virasoro_contraction_probe import add_scaled, sp
from virasoro_parameter_probe import ParameterVirasoro


def polynomial(coefficients, variable):
    result = 0
    for coefficient in coefficients:
        result = result * variable + sp.Integer(coefficient)
    return result


def main():
    path = Path(__file__).with_name("virasoro_character_certificate.json")
    data = json.loads(path.read_text())
    assert data["modular_denominator"] == {
        "polynomial": "E4^3-E6^2", "power": 4}
    vir = ParameterVirasoro()
    c, x, y = vir.charge, vir.x, vir.y
    denominator_data = data["central_denominator"]
    denominator = sp.Integer(denominator_data["constant"])
    assert denominator > 0
    n = sp.Symbol("n")
    for factor_data in denominator_data["factors"]:
        factor = polynomial(factor_data["c_coefficients"], c)
        power = factor_data["multiplicity"]
        assert power > 0
        shifted = sp.Poly(factor.subs(c, 24*(n+1)), n)
        assert all(coefficient >= 0 for coefficient in shifted.all_coeffs())
        assert shifted.nth(0) > 0
        denominator *= factor**power
    print("The central denominator is nonzero at every allowed charge.",
          flush=True)

    lhs = {}
    orders = []
    for number, row in enumerate(data["rows"], 1):
        left, right = tuple(row["left"]), tuple(row["right"])
        weight = sum(left) + sum(right) - 2
        assert left == (3, 2, 2, 2)
        assert sum(left) % 2 == sum(right) % 2 == 1
        assert row["contraction_weight"] == weight
        numerator = 0
        for term in row["numerator"]:
            a, b = term["e4"], term["e6"]
            assert a >= 0 and b >= 0 and 4*a+6*b == 48-weight
            numerator += polynomial(term["c_coefficients"], c) * x**a * y**b
        trace = vir.trace_sum(vir.vertex(left, 1, right))
        orders.append(max(j for j, coefficient in trace.items() if coefficient))
        add_scaled(lhs, trace, numerator)
        print(f"Recomputed character contraction {number}/{len(data['rows'])}.",
              flush=True)
    add_scaled(lhs, {0: denominator*(x**3-y**2)**4}, -1)
    residual = {jet: sp.expand(coefficient) for jet, coefficient in lhs.items()}
    assert all(coefficient == 0 for coefficient in residual.values())
    print("Exact character identity passed over Q[c,E4,E6] and all formal jets.",
          flush=True)

    assert orders == [3, 4, 4, 5, 5, 5, 3, 5, 4, 4]
    a13 = vir.product({(2, 2): 1}, 0, {(5, 5): 1})
    trace13 = vir.trace_sum(vir.product(a13, 1, a13))
    assert max(j for j, coefficient in trace13.items() if coefficient) == 3
    leading = 56*y*(18319*x**3+2750*y**2)/sp.Integer(366795)
    assert sp.expand(trace13[3]-leading) == 0
    print("The fixed-family obstruction at the sixth formal jet also passed.")
    print("Conclusion: character membership, cusp pole <=4; no arithmetic claim.")


if __name__ == "__main__":
    main()
