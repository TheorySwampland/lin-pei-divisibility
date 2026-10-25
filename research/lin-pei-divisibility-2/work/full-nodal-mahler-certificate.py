# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact differential certificate for the second-descendant Mahler operator."""

import sympy as sp


y, x, kappa = sp.symbols("y x kappa", nonzero=True)
flow = (1 - y) / 2


def flow_derivative_ratio(ratio):
    """Return (d/ds)(p * ratio) / p, with y=1-2s and p=y**(-x/2)."""
    return x * ratio / y - 2 * sp.diff(ratio, y)


def euler_ratio(ratio):
    return flow * flow_derivative_ratio(ratio)


def assert_zero(value):
    assert sp.simplify(sp.expand(value)) == 0, sp.simplify(value)


q = x * (3 - 1 / y - 2 * sp.sqrt(y))
q11 = (
    -12 * x**2 * sp.sqrt(y)
    + 4 * x**2 * y
    + 9 * x**2
    - 6 * x**2 / y
    + x**2 / y**2
    + 4 * x**2 / sp.sqrt(y)
    - x * y
    + 6 * x
    - 3 * x / y
    + 2 * x / y**2
    - 4 * x / sp.sqrt(y)
)
q2 = x * (1 / y - 2 + y) + kappa * (1 - y) / 2
alternating = (7 * x + kappa) / (4 * y**2) - 7 * x / (2 * y) + (
    7 * x - kappa
) / 4
first = x / y - x + (1 - x) / sp.sqrt(y) + x * sp.sqrt(y)
first_on_l1 = q + (
    euler_ratio(2 * euler_ratio(q) - q + q11)
    - (2 * euler_ratio(q) - q + q11)
) / x

coefficients = {
    -2: (kappa + 4 * x**2 - 3 * x) / 8,
    -1: -x**2,
    0: (-kappa - 4 * x**2 + 21 * x) / 8,
    1: 2 * (x**2 - 1),
    2: (8 - kappa - 4 * x**2 - 33 * x) / 8,
    3: 1 - x**2,
    4: (kappa + 4 * x**2 + 15 * x) / 8,
}
normalized_second = sum(
    coefficient * y ** sp.Rational(-shift, 2)
    for shift, coefficient in coefficients.items()
)
second = normalized_second + first + 1

assert_zero(y * flow_derivative_ratio(q) - (x - 1) * q + 6 * flow * x / y)
assert_zero(
    y * flow_derivative_ratio(q11)
    - (x - 2) * q11
    - 12 * flow * x / y
    + 6 * (2 * euler_ratio(q) - q)
)
assert_zero(y * flow_derivative_ratio(q2) - (x - 2) * q2 - 8 * flow * x / y - kappa)
assert_zero(
    y * flow_derivative_ratio(alternating)
    - (x + 4) * alternating
    - 14 * flow * x / y
    - kappa
)
assert_zero(y * flow_derivative_ratio(first) - (x + 1) * first - 4 * flow * x / y - q)
assert_zero(
    y * flow_derivative_ratio(second)
    - (x + 2) * second
    - 4 * euler_ratio(first)
    - first_on_l1
    - 12 * flow * x / y
    - 4 * q
    - q2
    - alternating
)

for expression in (q, q11, q2, alternating):
    assert_zero(expression.subs(y, 1))
assert_zero(first.subs(y, 1) - 1)
assert_zero(second.subs(y, 1) - 2)


def shift_operator(polynomial):
    return sp.expand(
        sum(
            coefficient * polynomial.subs(x, x + shift)
            for shift, coefficient in coefficients.items()
        )
    )


assert_zero(shift_operator(sp.Integer(1)))
assert_zero(shift_operator(x) - 3)
assert_zero(shift_operator(x * (x + 2) / 2) - 9 * x - kappa - sp.Rational(17, 2))
print("All formal differential identities and operator normalizations passed.")
