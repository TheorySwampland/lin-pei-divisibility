"""Check the exact elliptic label-orbit formulas, including ramified boundaries.

The all-order proof is in cyclic-elliptic-congruence.md.  This finite check
includes composite orders and both excluded prime-power boundaries.
Run: uv run research/lin-pei-divisibility/work/cyclic_elliptic_check.py
"""

from collections import Counter


def cycle_count(order, transform):
    remaining = {(a, b) for a in range(order) for b in range(order)}
    counts = Counter()
    for start in ((a, b) for a in range(order) for b in range(order)):
        if start not in remaining:
            continue
        label = start
        length = 0
        while True:
            assert label in remaining
            remaining.remove(label)
            length += 1
            a, b = transform(*label)
            label = a % order, b % order
            if label == start:
                break
        counts[length] += 1
    return counts


def main():
    for order in range(1, 129):
        even = int(order % 2 == 0)
        triple = int(order % 3 == 0)
        s = cycle_count(order, lambda a, b: (b, -a))
        a = cycle_count(order, lambda a, b: (b, b-a))
        expected_s = Counter({1: 1+even, 2: even,
                              4: (order*order-1-3*even)//4})
        expected_a = Counter({1: 1, 2: triple, 3: even,
                              6: (order*order-1-2*triple-3*even)//6})
        assert s == +expected_s, (order, s, expected_s)
        assert a == +expected_a, (order, a, expected_a)
        assert sum(length*number for length, number in s.items()) == order**2
        assert sum(length*number for length, number in a.items()) == order**2
        if not even:
            assert s[1] == 1 and s[2] == 0
        if not triple:
            assert a[1] == 1 and a[2] == 0
    print("PASS: exact S and ST label-cycle counts for all orders 1 through 128")
    print("PASS: nonzero short-orbit boundaries occur exactly at 2 and 3 torsion")


if __name__ == "__main__":
    main()
