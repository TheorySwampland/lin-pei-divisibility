#!/usr/bin/env python3
"""Independent exact ambient-covector reconstruction of the reciprocal system.

Run from the repository root:
    uv run python research/lin-pei-divisibility/work/computation/extraspecial_thirty_two_reciprocity_independent.py

This program does not import the primary certificate. It retains ten ambient
covector coefficients per anisotropic vector, imposes the two local conditions
as matrix rows, and eliminates lowest bits first. It asserts no physical phase.
"""

from __future__ import annotations

from hashlib import sha256
from itertools import combinations
import json


DIMENSION = 10
HALF_DIMENSION = DIMENSION // 2
LOW_MASK = (1 << HALF_DIMENSION) - 1


def quadratic(vector: int) -> int:
    return (
        (vector & LOW_MASK) & (vector >> HALF_DIMENSION)
    ).bit_count() % 2


def normal(vector: int) -> int:
    return ((vector & LOW_MASK) << HALF_DIMENSION) ^ (
        vector >> HALF_DIMENSION
    )


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() % 2


def calculate() -> dict[str, object]:
    vertices = [
        vector
        for vector in range(1 << DIMENSION)
        if quadratic(vector)
    ]
    normals = [normal(vector) for vector in vertices]
    gauge_positions = [
        (covector & -covector).bit_length() - 1 for covector in normals
    ]
    width = DIMENSION * len(vertices)
    pivots = [0] * width
    rank = 0
    row_count = 0
    digest = sha256()

    def add(row: int) -> None:
        nonlocal rank, row_count
        row_count += 1
        digest.update(row.to_bytes((width + 7) // 8, "little"))
        while row:
            first = (row & -row).bit_length() - 1
            if pivots[first]:
                row ^= pivots[first]
            else:
                pivots[first] = row
                rank += 1
                return

    # h_v(w) = a_v dot w. Ambient extensions differ by the normal Jv.
    # The gauge a_v[p_v] = 0 is unique because (Jv)[p_v] = 1.
    # The condition a_v dot v = 0 is gauge invariant since B(v,v) = 0.
    for index, vector in enumerate(vertices):
        add(vector << (DIMENSION * index))
        add(1 << (DIMENSION * index + gauge_positions[index]))
    local_rank = rank

    reciprocity_count = 0
    for i, vector in enumerate(vertices):
        for j in range(i + 1, len(vertices)):
            other = vertices[j]
            if not dot(normals[i], other):
                add(
                    (other << (DIMENSION * i))
                    ^ (vector << (DIMENSION * j))
                )
                reciprocity_count += 1

    # Build all alternating forms in ambient coordinates, then fix the gauge.
    images: list[int] = []
    labels = list(combinations(range(DIMENSION), 2))
    for a, b in labels:
        image = 0
        for index, vector in enumerate(vertices):
            covector = (
                (((vector >> a) & 1) << b)
                ^ (((vector >> b) & 1) << a)
            )
            if (covector >> gauge_positions[index]) & 1:
                covector ^= normals[index]
            assert dot(covector, vector) == 0
            assert ((covector >> gauge_positions[index]) & 1) == 0
            image ^= covector << (DIMENSION * index)
        assert all(not dot(row, image) for row in pivots if row)
        images.append(image)

    # A separate high-pivot elimination computes the image dimension.
    image_pivots: dict[int, int] = {}
    for image in images:
        while image:
            last = image.bit_length() - 1
            if last in image_pivots:
                image ^= image_pivots[last]
            else:
                image_pivots[last] = image
                break

    polar_image = 0
    for index, (a, b) in enumerate(labels):
        if b == a + HALF_DIMENSION:
            polar_image ^= images[index]

    assert len(vertices) == 496
    assert reciprocity_count == 63240
    assert local_rank == 992
    assert rank == 4916
    assert width - rank == len(image_pivots) == 44
    assert polar_image == 0

    return {
        "scope": "finite reciprocal-character system only; no physical phase assertion",
        "ambient_variables": width,
        "independent_local_equations": local_rank,
        "reciprocity_equations": reciprocity_count,
        "total_rows": row_count,
        "total_rank": rank,
        "rank_increment_from_reciprocity": rank - local_rank,
        "solution_dimension": width - rank,
        "alternating_image_rank": len(image_pivots),
        "all_images_satisfy_reduced_equations": True,
        "polar_image_zero": polar_image == 0,
        "matrix_row_order": "all local vanishing and gauge rows, then i increasing and j>i increasing",
        "matrix_row_encoding": "620 bytes, little-endian, ten ambient variables per anisotropic vector",
        "independent_matrix_sha256": digest.hexdigest(),
    }


if __name__ == "__main__":
    print(json.dumps(calculate(), indent=2))
