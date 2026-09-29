"""Verify the explicit c=24 Virasoro derivative certificate.

Run with:
    uv run --with sympy python <this-file>

The coefficient file is data, not generated during verification.  The checker
recomputes every state product and universal trace operator from Virasoro PBW
recursion, keeping the Serre derivatives of the character as independent jets.
"""

import json
from pathlib import Path

from virasoro_contraction_probe import Virasoro, add_scaled, sp


def main():
    path = Path(__file__).with_name("virasoro_derivative_certificate.json")
    data = json.loads(path.read_text())
    assert data["charge"] == 24
    assert data["denominator"] == "E4^3-E6^2"
    vir = Virasoro(24)
    x, y = vir.x, vir.y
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
            assert a >= 0 and b >= 0 and 4*a + 6*b == 38-weight
            numerator += sp.Rational(term["coefficient"]) * x**a * y**b
        trace = vir.trace_sum(vir.vertex(left, 1, right))
        add_scaled(lhs, trace, numerator)
        print(f"Verified contraction data {number}/{len(data['rows'])}.", flush=True)
    add_scaled(lhs, target, -(x**3-y**2))
    residual = {jet: sp.expand(coefficient) for jet, coefficient in lhs.items()}
    assert all(coefficient == 0 for coefficient in residual.values())
    print("Exact universal formal-jet identity passed.", flush=True)
    print("All multipliers have the required weight and cusp pole at most one.")


if __name__ == "__main__":
    main()
