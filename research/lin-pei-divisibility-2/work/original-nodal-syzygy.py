# /// script
# dependencies = ["sympy"]
# ///
"""Actual simultaneous preimage using a new nodal commutator syzygy.

Run with: uv run research/lin-pei-divisibility-2/work/original-nodal-syzygy.py

The calculation reduces only the specified witness and its nine new inputs.
It imports construction functions without running earlier certificates.
"""

from collections import Counter
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import runpy

import sympy as sp


nodal = runpy.run_path(Path(__file__).with_name("nodal-pbw-preimage.py"))
base = nodal["base"]
kappa, n = nodal["kappa"], nodal["n"]
add = nodal["add"]
negative = nodal["negative"]
h_action = nodal["h_action"]
circle = nodal["circle"]
b_action = nodal["b_action"]


def simplify(vector):
    return {word: sp.expand(value) for word, value in vector.items() if sp.expand(value)}


def shifted_h(vector, shift):
    return add(h_action(vector), vector, shift)


def syzygy(vector):
    """The C7 presentation from [C3,C4], minus the H-recursive one."""
    quadratic = shifted_h(shifted_h(vector, -2), -1)
    cubic = shifted_h(quadratic, 1)
    a = circle(4, vector)
    add(a, shifted_h(circle(3, vector), 1), Q(1, 2))
    add(a, cubic, Q(-1, 40))
    b = add({}, quadratic, Q(-1, 20))
    t = add({}, circle(3, circle(3, vector)), Q(-1, 2))
    add(t, circle(6, vector), Q(-1, 5))
    add(t, circle(5, shifted_h(vector, -6)), Q(1, 20))
    add(t, circle(3, quadratic), Q(1, 40))
    return tuple(simplify(item) for item in (a, b, t))


def scaled_old_gauge(vector):
    """Old B-elimination gauge with its parameter equal to 6*vector."""
    a = add(add({}, h_action(h_action(vector)), -1), vector)
    b = add({}, vector, 6)
    t = add(h_action(circle(3, vector)), circle(3, h_action(vector)), -2)
    return simplify(a), simplify(b), simplify(add({}, t, -1))


def output(inputs):
    a, b, t = inputs
    result = circle(3, a)
    add(result, b_action(b))
    add(result, h_action(t))
    return simplify(result)


def radical_residue(vector):
    """Sufficient A/I residue using ordered coordinate multiplicities.

    Every coordinate word with some multiplicity prime to 3 lies in I.
    Only words with every multiplicity divisible by 3 need be retained.
    """
    coordinate = nodal["coordinate_expansion"](vector)
    assert nodal["parameter_order"](coordinate) >= 0
    residue = {}
    for word, coefficient in coordinate.items():
        if all(count % 3 == 0 for count in Counter(word).values()):
            value = nodal["reduced_parameter"](coefficient)
            if value:
                residue[word] = value
    return residue


def source_numerator(inputs):
    q = add(add({}, inputs[0], 2), inputs[1])
    return sp.factor(sum(
        (-1) ** (sum(word) + 1) * coefficient
        * base["action"](sum(word), word).get((), 0).subs(base["central_charge"], 2 * kappa)
        for word, coefficient in q.items() if sum(word) >= 3
    ))


def positive(mode, vector):
    result = {}
    for word, coefficient in vector.items():
        for target, value in base["action"](mode, word).items():
            add(result, {target: value.subs(base["central_charge"], 2 * kappa)}, coefficient)
    return simplify(result)


def p2_action(vector):
    result = add({}, positive(1, vector), 4)
    for mode in range(3, max(map(sum, vector), default=0) + 1):
        add(result, positive(mode, vector), (-1) ** (mode + 1))
    return simplify(result)


def string_numerator(power):
    result = {}
    for word, coefficient in nodal["state_r"].items():
        for target, multiplicity in nodal["ordered"]((2,) * power + word).items():
            add(result, {target: coefficient}, sp.Rational(multiplicity.numerator, multiplicity.denominator) / factorial(power))
    return simplify(result)


def reduce_state(vector):
    """Return a nodal preimage and the literal divided-flow section."""
    inputs = [{}, {}, {}]
    normal = {}
    for word, coefficient in vector.items():
        reduced = nodal["reduce_word"](word)
        for index in range(3):
            for target, multiplicity in reduced[index].items():
                add(inputs[index], {target: coefficient}, sp.Rational(multiplicity.numerator, multiplicity.denominator))
        for target, multiplicity in reduced[3].items():
            add(normal, {target: coefficient}, sp.Rational(multiplicity.numerator, multiplicity.denominator))
    inputs, normal = [simplify(item) for item in inputs], simplify(normal)
    reconstructed = add(output(inputs), normal)
    assert simplify(add(reconstructed, vector, -1)) == {}
    return inputs, normal


def repair(inputs, new_parameter, old_parameter):
    new_change, old_change = syzygy(new_parameter), scaled_old_gauge(old_parameter)
    assert output(new_change) == {}
    assert output(old_change) == {}
    result = []
    for index in range(3):
        result.append(simplify(add(add(dict(inputs[index]), new_change[index]), old_change[index])))
    return result


def construct_first():
    target, old = nodal["construct"]()
    w3 = {(2,) * 3: Q(1, factorial(3))}
    w6 = {(2,) * 6: Q(1, factorial(6))}
    repaired = repair(old, w3, w6)
    assert simplify(add(output(repaired), {w: p.as_expr() for w, p in target.items()}, -1)) == {}
    return old, repaired


def main():
    old0, column0 = construct_first()
    expected0 = [
        {(2,) * 6: -1, (2,) * 3: -1},
        {(2,) * 3: 1},
        {},
    ]
    assert [radical_residue(vector) for vector in old0] == expected0
    assert [radical_residue(vector) for vector in column0] == [{}, {}, {}]
    assert [max(map(sum, vector)) for vector in column0] == [17, 15, 19]
    print("Actual first-column preimage passed; support 17,15,19.", flush=True)

    vacuum = {(): Q(1)}
    w3 = {(2,) * 3: Q(1, factorial(3))}
    w6 = {(2,) * 6: Q(1, factorial(6))}
    q = string_numerator(4)
    old1, normal1 = reduce_state(simplify(add(dict(q), positive(1, column0[0]), -1)))
    expected1 = [
        {(2,) * 6: 1, (2,) * 3: -1, (): 1},
        {(2,) * 3: -1, (): -1},
        {},
    ]
    assert [radical_residue(vector) for vector in old1] == expected1
    parameter_new = add(add({}, w3, -1), vacuum, -1)
    parameter_old = add(add({}, w6, -1), w3, -1)
    column1 = repair(old1, parameter_new, parameter_old)
    assert [radical_residue(vector) for vector in column1] == [{}, {}, {}]
    assert [max(map(sum, vector)) for vector in column1] == [14, 12, 16]
    second_output = simplify(add(output(column1), positive(1, column0[0])))
    assert simplify(add(dict(second_output), add(dict(q), normal1, -1), -1)) == {}
    print("Actual second-column preimage passed; support 14,12,16.", flush=True)

    tail = positive(1, add(dict(column1[0]), column0[0]))
    add(tail, p2_action(add(add({}, column0[0], 2), column0[1])))
    a6 = string_numerator(6)
    old2, normal2 = reduce_state(simplify(add(add({}, a6, -1), tail, -1)))
    expected2 = [{(2,) * 6: 1}, {(): -1}, {}]
    assert [radical_residue(vector) for vector in old2] == expected2
    column2 = repair(old2, add({}, vacuum, -1), add(dict(vacuum), w6, -1))
    assert [radical_residue(vector) for vector in column2] == [{}, {}, {}]
    assert [max(map(sum, vector)) for vector in column2] == [17, 15, 19]
    third_output = simplify(add(output(column2), tail))
    assert simplify(add(dict(third_output), add(add({}, a6, -1), normal2, -1), -1)) == {}
    print("Actual third-column preimage passed; support 17,15,19.", flush=True)

    unit_polynomial = 108380124 * kappa**2 + 156555151 * kappa + 24898045
    assert sp.factor(source_numerator(column0) - 2 * kappa * unit_polynomial) == 0
    assert sp.factor(third_output.get((), 0) - 2 * kappa * unit_polynomial) == 0
    print("All nine coordinate numerators lie in I.")
    print("The literal third vacuum coefficient and original source numerator are 2*kappa*J.")


if __name__ == "__main__":
    main()
