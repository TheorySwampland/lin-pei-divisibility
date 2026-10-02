"""Replay the twelve-octad integral-momentum obstruction.

Run with ``uv run code_octad_fusion_obstruction_check.py``.
The certificate is checked by direct XOR, without linear-system elimination.
"""

import json
from collections import Counter
from pathlib import Path

from code_triangle_sector_counterexample_check import rank, span


def main():
    generator = sum(1 << index for index in (0, 1, 5, 6, 7, 9, 11))
    rows = [generator << index for index in range(12)]
    rows = [word | ((word.bit_count() & 1) << 23) for word in rows]
    golay = span(rows)
    assert rank(rows) == 12
    assert all((x & y).bit_count() % 2 == 0 for x in rows for y in rows)
    assert Counter(word.bit_count() for word in golay) == {
        0: 1, 8: 759, 12: 2576, 16: 759, 24: 1
    }
    data_path = Path(__file__).with_name("code-octad-fusion-obstruction.json")
    data = json.loads(data_path.read_text())
    octads = [int(word, 16) for word in data["octads"]]
    assert len(octads) == len(set(octads)) == 12
    assert all(word in golay and word.bit_count() == 8 for word in octads)
    print("PASS: all twelve distinct witness words are Golay octads.")

    pairs = [tuple(pair) for pair in data["pairs"]]
    assert len(pairs) == len(set(pairs)) == 33
    assert all(0 <= i < j < len(octads) for i, j in pairs)
    variable_parity = [0] * len(octads)
    intersections = Counter()
    right_sum = 0
    for i, j in pairs:
        shared = octads[i] & octads[j]
        size = shared.bit_count()
        assert size in (2, 4)
        variable_parity[i] ^= shared
        variable_parity[j] ^= shared
        intersections[size] += 1
        right_sum += size // 2
    assert variable_parity == [0] * 12
    assert intersections == {2: 7, 4: 26}
    assert right_sum == 59 and right_sum % 2 == 1
    print("PASS: all sign variables cancel; the 33 right sides sum to 59, hence one.")
    print("Conclusion: no simultaneous integral norm-two momenta have these octad supports.")


if __name__ == "__main__":
    main()
