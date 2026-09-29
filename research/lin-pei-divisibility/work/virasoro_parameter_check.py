"""Verify first-derivative membership with symbolic central charge.

Run with:
    uv run --with sympy python <this-file>

The fixed JSON supplies a polynomial certificate.  Verification recomputes the
actual Virasoro state products and retains independent formal Serre jets.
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
    path = Path(__file__).with_name("virasoro_parameter_certificate.json")
    data = json.loads(path.read_text())
    assert data["modular_denominator"] == "E4^3-E6^2"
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
    print("Central denominator is strictly positive at every c=24n, n>=1.",
          flush=True)

    a13 = vir.product({(2, 2): 1}, 0, {(5, 5): 1})
    target = vir.derivative(vir.trace_sum(vir.product(a13, 1, a13)))
    lhs = {}
    for number, row in enumerate(data["rows"], 1):
        left, right = tuple(row["left"]), tuple(row["right"])
        weight = sum(left) + sum(right) - 2
        assert sum(left) % 2 == sum(right) % 2 == 1
        assert row["contraction_weight"] == weight
        numerator = 0
        for term in row["numerator"]:
            a, b = term["e4"], term["e6"]
            assert a >= 0 and b >= 0 and 4*a+6*b == 38-weight
            numerator += polynomial(term["c_coefficients"], c) * x**a * y**b
        trace = vir.trace_sum(vir.vertex(left, 1, right))
        add_scaled(lhs, trace, numerator)
        print(f"Recomputed symbolic contraction {number}/{len(data['rows'])}.",
              flush=True)
    add_scaled(lhs, target, -denominator*(x**3-y**2))
    residual = {jet: sp.expand(coefficient) for jet, coefficient in lhs.items()}
    assert all(coefficient == 0 for coefficient in residual.values())
    print("Polynomial identity passed over Q[c,E4,E6] in independent Serre jets.")
    print("Every c=24n has the certified first-derivative membership, pole <=1.")


if __name__ == "__main__":
    main()
