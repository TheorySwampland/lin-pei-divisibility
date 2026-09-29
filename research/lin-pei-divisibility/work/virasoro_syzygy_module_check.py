"""Verify the uniform finite ranks for the all-pole Virasoro syzygy theorem.

Run: uv run --with sympy python <this-file>

Every actual bracket product is recomputed with symbolic central charge.
The all-pole conclusion is proved by dimension and leading-coefficient
arguments in virasoro-syzygy-module.md, not by sampling pole orders.
"""

import json
from pathlib import Path

from sympy.polys.matrices import DomainMatrix

from virasoro_contraction_probe import sp, trace_vector
from virasoro_parameter_probe import ParameterVirasoro


def contraction_matrix(vir, traces, states, pole):
    columns = []
    for trace, (left, right) in zip(traces, states):
        gap = 12*pole-sum(left)-sum(right)+2
        for a in range(max(0, gap//4+1)):
            for b in range(max(0, gap//6+1)):
                if 4*a+6*b == gap:
                    columns.append(trace_vector(vir, {
                        r: coefficient*vir.x**a*vir.y**b
                        for r, coefficient in trace.items()}, 12*pole))
    matrix = sp.Matrix.hstack(*columns)
    active = [r for r in range(matrix.rows) if any(matrix[r, :])]
    return matrix[active, :]


def no_allowed_zero(expression, c):
    """Exact sufficient proof of nonvanishing for every real c>=24."""
    numerator, denominator = sp.fraction(sp.cancel(expression))
    assert not denominator.has(c)
    constant, factors = sp.factor_list(numerator, c)
    assert constant != 0
    t = sp.Symbol("t", nonnegative=True)
    for factor, multiplicity in factors:
        assert multiplicity > 0
        factor = sp.Poly(factor, c).monic().as_expr()
        shifted = sp.Poly(sp.expand(factor.subs(c, 24*(t+1))), t)
        assert shifted.nth(0) > 0
        assert all(value >= 0 for value in shifted.all_coeffs())


def main():
    data = json.loads(Path(__file__).with_name(
        "virasoro_character_certificate.json").read_text())
    vir = ParameterVirasoro()
    c, x, y = vir.charge, vir.x, vir.y
    traces, states = [], []
    for index, row in enumerate(data["rows"], 1):
        left, right = tuple(row["left"]), tuple(row["right"])
        states.append((left, right))
        traces.append(vir.trace_sum(vir.vertex(left, 1, right)))
        print(f"Recomputed actual contraction {index}/10.", flush=True)
    assert [max(r for r, value in trace.items() if value)
            for trace in traces] == [3,4,4,5,5,5,3,5,4,4]

    cusp = sp.Matrix([[trace.get(r, sp.S.Zero).subs({x:1, y:1})
                       for trace in traces] for r in range(6)])
    determinant = sp.factor(cusp[:, :6].det(method="domain-ge"))
    expected = 603*c*(2*c-1)**3*(2*c+87)*(5*c+22)**2 \
        / sp.Integer(343127153344898949679152500)
    assert sp.cancel(determinant-expected) == 0
    no_allowed_zero(determinant, c)
    print("Cusp rank6 is certified at every c>=24.", flush=True)

    for pole, shape, rank in [(3, (18,16), 16), (4, (24,26), 24)]:
        matrix = contraction_matrix(vir, traces, states, pole)
        assert matrix.shape == shape
        minor = matrix[:rank, :rank]
        domain = DomainMatrix.from_Matrix(minor).convert_to(sp.QQ.poly_ring(c))
        determinant = domain.domain.to_sympy(domain.det())
        no_allowed_zero(determinant, c)
        print(f"Pole{pole}: rank{rank}, no exceptional charge c>=24.", flush=True)

    # Independent modular-dimension identities used in the all-pole proof.
    dim = lambda w: len([(a,b) for a in range(w//4+1)
                          for b in range(w//6+1) if 4*a+6*b == w])
    for pole in range(4, 15):
        source = sum(dim(12*pole-sum(left)-sum(right)+2)
                     for left, right in states)
        target = sum(dim(12*pole-2*r) for r in range(6))
        assert source == 10*pole-14 and target == 6*pole
    print("Finite certificate PASS; written pole induction proves all poles.")


if __name__ == "__main__":
    main()
