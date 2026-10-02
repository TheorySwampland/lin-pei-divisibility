"""Exact checks for the actual Clifford phase construction.

Run with ``uv run python framed_clifford_phase_check.py``.
The general categorical proof is in framed-clifford-phase.md.
"""

from collections import Counter
from itertools import combinations, permutations

from code_partial_sign_barrier_check import multiply, power, substitute_x
from code_triangle_sector_counterexample_check import double, rank


def epsilon_exponent(left, right):
    """E(left,right)=sum_{i>j}left_i right_j modulo two."""
    prefix = right
    shift = 1
    while shift < max(left.bit_length(), right.bit_length()):
        prefix ^= prefix << shift
        shift *= 2
    return (left & (prefix << 1)).bit_count() & 1


def fusion_correction(beta, delta, word):
    triple = (beta & delta & word).bit_count()
    assert triple % 2 == 0
    return epsilon_exponent(beta & word, delta & word) ^ ((triple // 2) & 1)


def twist_equation(left, right, dimension):
    """Coefficients of B(left,right) in the allowed relative twist space."""
    # d_1=1, so B_ii=B_1i for i>1; B_11 is independent.
    row = (left & 1) * (right & 1)
    position = 1
    for i in range(dimension):
        for j in range(i + 1, dimension):
            value = (((left >> i) & 1) * ((right >> j) & 1)
                     ^ ((left >> j) & 1) * ((right >> i) & 1))
            if i == 0:
                value ^= ((left >> j) & 1) * ((right >> j) & 1)
            row |= value << position
            position += 1
    return row


class Section:
    def __init__(self, basis, length):
        self.basis = tuple(basis)
        self.length = length
        self.dimension = len(basis)
        self.full = (1 << length) - 1
        assert basis[0] == self.full and length % 16 == 0
        assert rank(basis) == self.dimension
        self.words = [0] * (1 << self.dimension)
        self.linear = [0] * len(self.words)
        self.generator_linear = []
        for i, beta in enumerate(basis):
            row = 0
            for j, delta in enumerate(basis):
                value = 0
                if j == i:
                    value = (beta.bit_count() // 8) & 1
                elif j < i:
                    value = ((beta & delta).bit_count() // 4) & 1
                row |= value << j
            self.generator_linear.append(row)
        # Store each quadratic row by its values on the code basis.
        # Its polarization is fixed independently by its support.
        for mask in range(1, len(self.words)):
            i = mask.bit_length() - 1
            previous = mask ^ (1 << i)
            beta, delta = self.words[previous], basis[i]
            self.words[mask] = beta ^ delta
            correction = sum(fusion_correction(beta, delta, word) << j
                             for j, word in enumerate(basis))
            self.linear[mask] = (self.linear[previous]
                                 ^ self.generator_linear[i] ^ correction)
        self.index = {word: mask for mask, word in enumerate(self.words)}
        assert len(self.index) == len(self.words)
        assert all(word.bit_count() % 8 == 0 for word in self.words)

    def row(self, beta_mask, word_mask):
        beta = self.words[beta_mask]
        value = (self.linear[beta_mask] & word_mask).bit_count() & 1
        previous = 0
        while word_mask:
            bit = word_mask & -word_mask
            j = bit.bit_length() - 1
            part = beta & self.basis[j]
            value ^= epsilon_exponent(previous, part)
            previous ^= part
            word_mask ^= bit
        return value

    def closed_row(self, beta_mask, word_mask):
        """Independent evaluation of the displayed degree-four formula."""
        chosen = [i for i in range(self.dimension) if beta_mask >> i & 1]
        word = self.words[word_mask]
        value = 0
        for i in chosen:
            value ^= self.row(1 << i, word_mask)
        for i, j in combinations(chosen, 2):
            value ^= fusion_correction(self.basis[i], self.basis[j], word)
        for i, j, k in combinations(chosen, 3):
            value ^= (self.basis[i] & self.basis[j]
                      & self.basis[k] & word).bit_count() & 1
        return value


def check_e8():
    basis = [(1 << 16) - 1]
    basis += [sum(1 << point for point in range(16) if point >> j & 1)
              for j in range(4)]
    section = Section(basis, 16)
    words = section.words
    values = [[section.row(i, j) for j in range(32)] for i in range(32)]
    for i, beta in enumerate(words):
        complement = section.index[section.full ^ beta]
        assert values[i][complement] == (beta.bit_count() // 8) & 1
        for j, delta in enumerate(words):
            assert values[i][j] == section.closed_row(i, j)
            assert values[i][j] ^ values[j][i] == ((beta & delta).bit_count() // 4) & 1
            for k, word in enumerate(words):
                assert (values[i][j ^ k] ^ values[i][j] ^ values[i][k]
                        == epsilon_exponent(beta & delta, beta & word))
                assert (values[i ^ j][k] ^ values[i][k] ^ values[j][k]
                        == fusion_correction(beta, delta, word))
    anf = [values[i][j] for j in range(32) for i in range(32)]
    for bit in range(10):
        for mask in range(1024):
            if mask >> bit & 1:
                anf[mask] ^= anf[mask ^ (1 << bit)]
    assert max(mask.bit_count() for mask, coefficient in enumerate(anf) if coefficient) == 4
    print("PASS: exhaustive E8 row, fusion, monodromy, grading and closed-form identities; degree exactly four.")


def golay_section():
    generator = sum(1 << index for index in (0, 1, 5, 6, 7, 9, 11))
    rows = [generator << index for index in range(12)]
    rows = [word | ((word.bit_count() & 1) << 23) for word in rows]
    alternate = sum(1 << (2 * index) for index in range(24))
    original = [double(word) for word in rows] + [alternate]
    basis = [(1 << 48) - 1]
    for word in original:
        if rank(basis + [word]) > len(basis):
            basis.append(word)
    assert len(basis) == 13
    return Section(basis, 48)


def check_golay():
    section = golay_section()
    counts = Counter(word.bit_count() for word in section.words)
    assert counts == {0: 1, 16: 759, 24: 6672, 32: 759, 48: 1}
    polynomial = Counter()
    ground_count = 0
    pair_count = 0
    twist_rows = []
    augmented_rows = []
    twist_dimension = 1 + section.dimension * (section.dimension - 1) // 2
    for i, beta in enumerate(section.words):
        beta_weight = beta.bit_count()
        outside_trivial = True
        for j, word in enumerate(section.words):
            if beta & word:
                continue
            exponent = section.row(i, j)
            assert exponent == section.row(j, i)
            outside_trivial &= exponent == 0
            pair_count += 1
            word_weight = word.bit_count()
            if beta_weight == word_weight == 16 and i < j:
                equation = twist_equation(i, j, section.dimension)
                twist_rows.append(equation)
                augmented_rows.append(equation | (exponent << twist_dimension))
            polynomial[((48 - beta_weight - word_weight) // 8,
                        word_weight // 8, beta_weight // 8)] += 1 - 2 * exponent
        complement = section.index[section.full ^ beta]
        assert section.row(i, complement) == (beta_weight // 8) & 1
        if beta_weight == 16 and outside_trivial:
            ground_count += 1
    assert pair_count == 47343 and ground_count == 48
    claimed = Counter({(6, 0, 0): 1, (0, 6, 0): 1, (0, 0, 6): 1,
                       (2, 2, 2): 18, (3, 3, 0): 6672,
                       (3, 0, 3): 6672, (0, 3, 3): -6672})
    for monomial in permutations((4, 2, 0)):
        claimed[monomial] = 759
    assert polynomial == claimed
    expanded = substitute_x(polynomial)
    rhs = {monomial: 8192 * value for monomial, value in
           power({(2, 0): 1, (1, 1): 1, (0, 2): 1}, 3).items()}
    correction = multiply(power({(1, 0): 1, (0, 1): 1}, 2), {(2, 2): 1})
    for monomial, value in correction.items():
        rhs[monomial] = rhs.get(monomial, 0) - 22272 * value
    assert expanded == rhs
    assert -22272 * 16 ** 2 == 8192 * (-696)
    assert 744 - 696 == ground_count
    print("PASS: all 47343 doubled-Golay disjoint pairs; 48 octad grounds; exact character j - 696.")
    assert len(twist_rows) == 11385
    assert rank(twist_rows) == 44 and rank(augmented_rows) == 45
    witness = [(0x2, 0x600), (0x4, 0x420),
               (0x6, 0x48b), (0x8, 0x3a0),
               (0xa, 0x300), (0xc, 0x126), (0xe, 0x180)]
    row_sum = 0
    phase_sum = 0
    for left, right in witness:
        beta, delta = section.words[left], section.words[right]
        assert beta.bit_count() == delta.bit_count() == 16 and beta & delta == 0
        row_sum ^= twist_equation(left, right, section.dimension)
        phase_sum ^= section.row(left, right)
    assert row_sum == 0 and phase_sum == 1
    print("PASS: twist coefficient rank 44, augmented rank 45; seven-equation XOR excludes the partial j + 15 model.")


def main():
    # Compare the optimized ordered-coordinate cocycle with its definition.
    for left in range(64):
        for right in range(64):
            direct = sum(((left >> i) & 1) * ((right >> j) & 1)
                         for i in range(6) for j in range(i)) & 1
            assert epsilon_exponent(left, right) == direct
    check_e8()
    check_golay()


if __name__ == "__main__":
    main()
