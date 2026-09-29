"""Exact dual marginal identity for the two specified balanced examples."""

from collections import defaultdict
import signal

from circulant_ground_count import build_example
from ground_cancellation_test import replacement_basis
from ground_count_exact import B_LABELS, linear_solver
from module_orbit_fourier_check import F16, ORDER16
from transverse_plane_check import module_orbit, q16


def all_b_marginal(basis):
    solve, kernel = linear_solver(basis, ((1 << 54) - 1) << 30)
    syndromes = [[solve(label << (30 + 18 * block))[0]
                  for label in B_LABELS] for block in range(3)]
    pairs = defaultdict(int)
    for first in syndromes[0]:
        for second in syndromes[1]:
            pairs[first ^ second] += 1
    return sum(pairs[third] for third in syndromes[2]) * len(kernel)


def main():
    signal.alarm(30)
    h = [row[2] // 32 for row in F16]
    assert all(row[2] % 32 == 0 for row in F16)
    assert h == [15, 15, 8, 3, 0, -1, 0, 0]
    singular_e = [1, 1, 0, 1, 0, 1, 0, 0]
    for i in range(8):
        assert singular_e[i] == 16 * (i in (0, 1)) + 8 * (i == 2) + 4 * (i == 3) - h[i]

    for name, basis, expected_n, expected_s in (
        ("circulant", build_example(), 27664, 450),
        ("swapped", replacement_basis(), 27408, 446),
    ):
        _, supported = linear_solver(basis, (1 << 30) - 1)
        weighted = 0
        singular_count = 0
        inside_count = 0
        for value in supported:
            locals_ = [(value >> (30 + 18 * block)) & ((1 << 18) - 1)
                       for block in range(3)]
            orbit = [ORDER16.index(module_orbit(local)) for local in locals_]
            weighted += h[orbit[0]] * h[orbit[1]] * h[orbit[2]]
            singular_count += all(index == 6 for index in orbit)
            inside_count += all(not (local >> 16) and not q16(local)
                                for local in locals_)
        marginal = all_b_marginal(basis)
        assert marginal == expected_n == 8 * weighted
        assert singular_count == expected_s
        assert (inside_count + weighted) % 4 == 0
        assert (singular_count - weighted) % 4 == 0
        assert marginal % 16 == 0
        print(f"PASS: {name}: N_B={marginal}, N_B/8={weighted}, C_S={singular_count}")
    signal.alarm(0)
    print("PASS: integral local Fourier identity and exact balanced dual marginal")


if __name__ == "__main__":
    main()
