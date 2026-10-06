#!/usr/bin/env python3
"""Exact binary certificate for the dimension-ten reciprocal phase system.

Run from the repository root:
    uv run python research/lin-pei-divisibility/work/computation/extraspecial_thirty_two_reciprocity.py

This finite calculation concerns linear characters on v-perpendicular for
the 496 anisotropic vectors v. It makes no assumption about an actual VOA
phase. Every integer bit operation below is arithmetic over F_2.
"""

from __future__ import annotations

import hashlib
import json
from itertools import combinations


DIMENSION = 10
HALF_DIMENSION = 5
LOW_MASK = (1 << HALF_DIMENSION) - 1


def parity(value: int) -> int:
    return value.bit_count() & 1


def quadratic(vector: int) -> int:
    """q(x,z) = x dot z, with x in the five low bits."""
    return parity((vector & LOW_MASK) & (vector >> HALF_DIMENSION))


def interchange(vector: int) -> int:
    return ((vector & LOW_MASK) << HALF_DIMENSION) | (
        vector >> HALF_DIMENSION
    )


def polar(left: int, right: int) -> int:
    return parity(interchange(left) & right)


def insert_binary_row(row: int, pivots: dict[int, int]) -> bool:
    """Insert a row by exact Gaussian elimination, highest pivot first."""
    while row:
        pivot = row.bit_length() - 1
        previous = pivots.get(pivot)
        if previous is None:
            pivots[pivot] = row
            return True
        row ^= previous
    return False


class HyperplaneCoordinates:
    """A basis of v-perpendicular beginning with v, with exact coordinates."""

    def __init__(self, vector: int) -> None:
        self.vector = vector
        self.basis: list[int] = []
        self.pivots: dict[int, tuple[int, int]] = {}
        normal = interchange(vector)
        pivot = (normal & -normal).bit_length() - 1
        candidates = [vector] + [
            (1 << index) | (((normal >> index) & 1) << pivot)
            for index in range(DIMENSION)
            if index != pivot
        ]
        for candidate in candidates:
            row = candidate
            coordinates = 1 << len(self.basis)
            while row:
                leading = row.bit_length() - 1
                previous = self.pivots.get(leading)
                if previous is None:
                    self.pivots[leading] = (row, coordinates)
                    self.basis.append(candidate)
                    break
                old_row, old_coordinates = previous
                row ^= old_row
                coordinates ^= old_coordinates

        assert len(self.basis) == DIMENSION - 1
        assert self.basis[0] == vector
        assert all(polar(vector, item) == 0 for item in self.basis)
        for index, item in enumerate(self.basis):
            assert self.coordinates(item) == 1 << index

    def coordinates(self, vector: int) -> int:
        assert polar(self.vector, vector) == 0
        coordinates = 0
        while vector:
            leading = vector.bit_length() - 1
            row, old_coordinates = self.pivots[leading]
            vector ^= row
            coordinates ^= old_coordinates
        return coordinates

    def character_row(self, vector: int) -> int:
        """Eight coefficients for a functional whose value on v is zero."""
        return self.coordinates(vector) >> 1


def alternating_value(left: int, right: int, i: int, j: int) -> int:
    return (((left >> i) & 1) & ((right >> j) & 1)) ^ (
        ((left >> j) & 1) & ((right >> i) & 1)
    )


def calculate() -> dict[str, object]:
    vectors = [v for v in range(1 << DIMENSION) if quadratic(v) == 1]
    charts = [HyperplaneCoordinates(v) for v in vectors]
    local_dimension = DIMENSION - 2
    variables = local_dimension * len(vectors)
    width = (variables + 7) // 8

    generators: list[int] = []
    labels = list(combinations(range(DIMENSION), 2))
    for i, j in labels:
        image = 0
        for index, (v, chart) in enumerate(zip(vectors, charts)):
            local = sum(
                alternating_value(v, w, i, j) << k
                for k, w in enumerate(chart.basis[1:])
            )
            image |= local << (local_dimension * index)
        generators.append(image)

    equation_pivots: dict[int, int] = {}
    matrix_digest = hashlib.sha256()
    equation_count = 0
    for i, (v, chart_v) in enumerate(zip(vectors, charts)):
        for j in range(i):
            w = vectors[j]
            if polar(v, w):
                continue
            row = chart_v.character_row(w) << (local_dimension * i)
            row ^= charts[j].character_row(v) << (local_dimension * j)
            assert row != 0
            equation_count += 1
            matrix_digest.update(row.to_bytes(width, "little"))
            # These are actual vectors in the homogeneous solution space.
            assert all(parity(row & image) == 0 for image in generators)
            insert_binary_row(row, equation_pivots)

    image_pivots: dict[int, int] = {}
    for image in generators:
        insert_binary_row(image, image_pivots)

    # The polar form is the sum of these five coordinate alternating forms.
    polar_image = 0
    for index in range(HALF_DIMENSION):
        polar_image ^= generators[labels.index((index, index + HALF_DIMENSION))]
    assert polar_image == 0

    rank = len(equation_pivots)
    nullity = variables - rank
    image_rank = len(image_pivots)
    assert len(vectors) == 496
    assert equation_count == 63240
    assert variables == 3968
    assert rank == 3924
    assert nullity == image_rank == 44

    return {
        "scope": "finite reciprocal-character system only; no physical phase assertion",
        "quadratic_space_dimension": DIMENSION,
        "anisotropic_vector_count": len(vectors),
        "local_character_dimension": local_dimension,
        "variable_count": variables,
        "reciprocity_equation_count": equation_count,
        "reciprocity_matrix_rank": rank,
        "reciprocity_solution_dimension": nullity,
        "alternating_generator_count": len(generators),
        "alternating_image_dimension": image_rank,
        "all_alternating_images_satisfy_every_equation": True,
        "polar_form_has_zero_image": polar_image == 0,
        "matrix_row_order": "anisotropic vectors in integer order; i increasing, then j<i increasing",
        "matrix_row_encoding": f"{width} bytes, little-endian, eight variables per anisotropic vector",
        "reciprocity_matrix_sha256": matrix_digest.hexdigest(),
        "result": "every reciprocal homogeneous family is the restriction of an alternating form, unique modulo the polar form",
    }


if __name__ == "__main__":
    print(json.dumps(calculate(), indent=2))
