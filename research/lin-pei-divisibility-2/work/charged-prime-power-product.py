# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Exact checks for the new prime-power product and complete four-top expansion."""

from collections import defaultdict
from math import comb


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def add(*terms):
    result = defaultdict(int)
    for scale, values in terms:
        for key, value in values.items():
            result[key] += scale * value
    return {key: value for key, value in result.items() if value}


def kernel(h, weight, coeff):
    result = defaultdict(int)
    for s, value in enumerate(coeff):
        for j in range(weight + h + 1):
            result[j - h - s - 1] += value * comb(weight + h, j)
    return {key: value for key, value in result.items() if value}


def operation(name, left, right):
    result = defaultdict(int)
    for x, a in left.items():
        for y, b in right.items():
            result[(name, x, y)] += a * b
    return {key: value for key, value in result.items() if value}


def leaf(name):
    return {name: 1}


def dual_count(term):
    if isinstance(term, str):
        return int(term.startswith("v"))
    return dual_count(term[1]) + dual_count(term[2])


def check_kernel():
    count = 0
    excluded = 0
    for prime in (2, 3, 5, 7):
        for h in range(1, 41):
            q_power = prime
            while q_power <= h:
                q_power *= prime
            b = q_power - h - 1
            old = [(-1) ** s * comb(h + s, s) for s in range(h + 1)]
            if b > h:
                # The complete complementary polynomial has a missing unit top term.
                assert choose(b, b) % prime == 1
                excluded += 1
                continue
            quotient = []
            for s in range(h + 1):
                difference = old[s] - choose(b, s)
                assert difference % prime == 0
                quotient.append(difference // prime)
            assert quotient[0] == 0
            for weight in range(7):
                mu = kernel(h, weight, old)
                delta = kernel(h, weight, quotient)
                nu = {
                    j - q_power: comb(weight + q_power - 1, j)
                    for j in range(weight + q_power)
                }
                assert add((1, mu), (-1, nu)) == {
                    mode: prime * value for mode, value in delta.items()
                }
                assert all(-2 * h - 1 <= mode <= weight - 2 for mode in delta)
                # Independently recover the ordinary-weight coefficient polynomial.
                for k in range(weight + 2 * h + 1):
                    old_weight = sum(
                        old[s] * choose(weight + h, k - s)
                        for s in range(h + 1)
                    )
                    new_weight = choose(weight + q_power - 1, k)
                    delta_weight = sum(
                        quotient[s] * choose(weight + h, k - s)
                        for s in range(h + 1)
                    )
                    mode = weight - k - 1
                    assert mu.get(mode, 0) == old_weight
                    assert nu.get(mode, 0) == new_weight
                    assert delta.get(mode, 0) == delta_weight
                    assert old_weight == new_weight + prime * delta_weight
                count += 1
    return count, excluded


def check_complete_source():
    u = [leaf(f"u{i}") for i in range(2)]
    v = [leaf(f"v{i}") for i in range(2)]
    k_state = {
        (i, j): operation("K", u[i], v[j])
        for i in range(2)
        for j in range(2)
    }
    nu = lambda a, b: operation("nu", a, b)
    delta = lambda a, b: operation("Delta", a, b)
    count = 0
    for sign in (-1, 1):
        a_state = add(*[(sign, nu(v[i], u[i])) for i in range(2)])
        b_state = add(*[(sign, delta(v[i], u[i])) for i in range(2)])
        y0 = add(
            (1, nu(a_state, a_state)),
            *[
                (-1, nu(v[i], nu(k_state[i, j], u[j])))
                for i in range(2)
                for j in range(2)
            ],
        )
        y1 = add(
            (1, nu(b_state, a_state)),
            (1, nu(a_state, b_state)),
            (1, delta(a_state, a_state)),
            *[
                (-1, delta(v[i], nu(k_state[i, j], u[j])))
                for i in range(2)
                for j in range(2)
            ],
            *[
                (-1, nu(v[i], delta(k_state[i, j], u[j])))
                for i in range(2)
                for j in range(2)
            ],
        )
        y2 = add(
            (1, nu(b_state, b_state)),
            (1, delta(b_state, a_state)),
            (1, delta(a_state, b_state)),
            *[
                (-1, delta(v[i], delta(k_state[i, j], u[j])))
                for i in range(2)
                for j in range(2)
            ],
        )
        y3 = delta(b_state, b_state)
        for coefficient in (y0, y1, y2, y3):
            assert all(dual_count(term) == 2 for term in coefficient)
        for prime in (2, 3, 5):
            mu = lambda a, b: add((1, nu(a, b)), (prime, delta(a, b)))
            theta = add(*[(sign, mu(v[i], u[i])) for i in range(2)])
            direct = add(
                (1, mu(theta, theta)),
                *[
                    (-1, mu(v[i], mu(k_state[i, j], u[j])))
                    for i in range(2)
                    for j in range(2)
                ],
            )
            expanded = add(
                (1, y0), (prime, y1), (prime**2, y2), (prime**3, y3)
            )
            assert direct == expanded
            count += 1
    return count


if __name__ == "__main__":
    kernel_count, excluded_count = check_kernel()
    source_count = check_complete_source()
    print(
        f"PASS: {kernel_count} exact Laurent/weight kernel cases; "
        f"{excluded_count} excluded half-interval cases; "
        f"{source_count} complete nonassociative four-top expansions."
    )
