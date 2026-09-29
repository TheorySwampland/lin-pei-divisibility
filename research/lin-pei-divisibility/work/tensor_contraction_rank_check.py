# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy"]
# ///
"""Exact low-weight torus recursion for tensor-primary contractions."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path

from sympy import Rational, bernoulli, binomial, factorial, sinh, symbols


with redirect_stdout(StringIO()):
    data = run_path(str(Path(__file__).with_name("redistribution_check.py")))
multiply, add, scale = (data[key] for key in ("multiply", "add", "scale"))
J, j, delta = (data[key] for key in ("J", "j", "delta"))
e4 = dict(enumerate(data["e4"]))
e6 = {0: 1, **{n: -504 * sum(d**5 for d in range(1, n+1) if n % d == 0)
               for n in range(1, 31)}}
eisenstein = {0: {0: 1}, 4: e4, 6: e6, 8: multiply(e4, e4),
              10: multiply(e4, e6)}
derivative_j = {power: power * coefficient for power, coefficient in j.items()}
z = symbols("z")


def g_series(weight):
    """Eisenstein normalization G_k=-B_k/k!+2/(k-1)! sum sigma q^n."""
    output = {0: -bernoulli(weight) / factorial(weight)}
    for n in range(1, 16):
        output[n] = Rational(2, factorial(weight - 1)) * sum(
            d ** (weight - 1) for d in range(1, n + 1) if n % d == 0
        )
    return output


def primary_trace(weight, vacuum):
    if weight == 0:
        return scale(J, vacuum)
    if weight == 2:
        return scale(derivative_j, -vacuum)
    e = eisenstein[weight]
    return scale(multiply(e, add(J, {0: -e.get(1, 0)})), vacuum)


def bracket_traces(h, lowest_mode):
    vacuum = ((z / (2 * sinh(z / 2))) ** (2 * h)).series(z, 0, 2*h+1).removeO()
    positive = {}
    for m in range(1, 2*h, 2):
        coefficient = (-1) ** h * vacuum.coeff(z, 2*h-m-1)
        positive[m] = primary_trace(2*h-m-1, coefficient)
    all_modes = dict(positive)
    all_modes[-1] = primary_trace(2*h, (-1)**h * vacuum.coeff(z, 2*h))
    for n in range(3, -lowest_mode+1, 2):
        result = {}
        for m, trace in positive.items():
            result = add(result, scale(multiply(g_series(n+m), trace),
                                       binomial(n+m-1, m)))
        all_modes[-n] = result
    return all_modes


def tensor_contraction(h, k):
    left, right = bracket_traces(h, -(2*k-1)), bracket_traces(k, -(2*h-1))
    result = {}
    for m in range(-(2*k-1), 2*h, 2):
        result = add(result, multiply(left[m], right[-m]))
    return result


base = multiply(delta, add(multiply(multiply(j, j), j), scale(multiply(j, j), -2208)))
alpha = Rational(-1, 12012)
answer = {}
for h, k in ((2, 5), (3, 4)):
    contraction = tensor_contraction(h, k)
    assert contraction[-2] == alpha
    assert contraction.get(-1, 0) == 0
    gamma = contraction[0] - alpha*base[0]
    constant = 711624960*alpha - 720*gamma
    expected = add(add(scale(base, alpha), scale(multiply(delta, j), gamma)),
                   scale(delta, constant))
    assert all(contraction.get(p, 0) == expected.get(p, 0) for p in range(-2, 7))
    answer[h, k] = gamma
    print(f"Tensor weights {(h,k)}: alpha={alpha}; gamma={gamma}; gamma/alpha={gamma/alpha}")

print("Difference of normalized gamma:", (answer[2, 5] - answer[3, 4]) / alpha)
assert (answer[2, 5] - answer[3, 4]) / alpha == Rational(13156, 15)
assert answer[2, 5] - answer[3, 4] == Rational(-23, 315)
character = {power+1: coefficient for power, coefficient in J.items()}
euler = {0: 1}
for n in range(1, 6):
    euler = multiply(euler, {0: 1, n: -1})
primary = multiply(character, euler)
assert [primary[h] for h in range(2, 6)] == [196883, 21296876, 842609326, 19360062527]
print("Both tensor primaries exist and their contraction image has rank two.")
