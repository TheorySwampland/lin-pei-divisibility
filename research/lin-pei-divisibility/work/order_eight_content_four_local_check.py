"""Exact bounded ring certificates for the content-four completion.

Run: uv run python research/lin-pei-divisibility/work/order_eight_content_four_local_check.py

The lattice splitting, orbit argument, and current identity are proved in
order-eight-content-four-completion.md. This script checks their finite
rank-seven ring calculations; it does not enumerate a high-rank theta series.
"""

from fractions import Fraction


def reduce_polynomial(coefficients):
    result = list(coefficients)
    result += [0] * max(0, 7-len(result))
    for degree in range(len(result)-1, 6, -1):
        coefficient = result[degree]
        for lower in range(degree-7, degree):
            result[lower] -= coefficient
    return result[:7]


def multiply(left, right):
    result = [0] * (len(left)+len(right)-1)
    for degree_a, coefficient_a in enumerate(left):
        for degree_b, coefficient_b in enumerate(right):
            result[degree_a+degree_b] += coefficient_a*coefficient_b
    return reduce_polynomial(result)


def power(element, exponent):
    result = [1] + [0]*6
    for _ in range(exponent):
        result = multiply(result, element)
    return result


def multiplication_matrix(element):
    columns = [multiply(element, [0]*degree+[1]) for degree in range(7)]
    return [list(row) for row in zip(*columns)]


def determinant(matrix):
    result = Fraction(1)
    matrix = [[Fraction(entry) for entry in row] for row in matrix]
    for column in range(len(matrix)):
        pivot = next(row for row in range(column, len(matrix))
                     if matrix[row][column])
        if pivot != column:
            matrix[pivot], matrix[column] = matrix[column], matrix[pivot]
            result = -result
        diagonal = matrix[column][column]
        result *= diagonal
        for row in range(column+1, len(matrix)):
            multiplier = matrix[row][column]/diagonal
            for position in range(column, len(matrix)):
                matrix[row][position] -= multiplier*matrix[column][position]
    return result


def main():
    one = [1]+[0]*6
    x = [0, 1]+[0]*5
    assert power(x, 8) == one
    assert reduce_polynomial([1]*8) == [0]*7
    traces = []
    for exponent in range(1, 8):
        matrix = multiplication_matrix(power(x, exponent))
        traces.append(sum(matrix[index][index] for index in range(7)))
    assert traces == [-1]*7
    assert -traces[1] == 1  # P = -nu^2 on one free coordinate.

    beta = [[int((row-column+1) % 8 == 0)
             - int((row-column) % 8 == 0)
             for column in range(7)] for row in range(7)]
    expected = [[-int(row == column)+int(column == row+1)
                 for column in range(7)] for row in range(7)]
    assert beta == expected
    assert determinant(beta) == -1

    b = [1, 1, 0, 0, 1, 1, 0]
    phi_four = [1, 0, 1]
    assert multiply(b, phi_four) == [0]*7
    b_star = multiply(power(x, 3), b)  # b*=x^{-5}b.
    direct_star = [0]*7
    for degree, coefficient in enumerate(b):
        inverse_power = power(x, (-degree) % 8)
        direct_star = [old+coefficient*value
                       for old, value in zip(direct_star, inverse_power)]
    assert b_star == direct_star
    expected_square = [2*value for value in multiply([1, 1], b)]
    assert multiply(b, b) == expected_square
    bb_star = multiply(b, b_star)
    assert bb_star == multiply(power(x, 3), expected_square)
    assert all(coefficient % 2 == 0 for coefficient in bb_star)

    print("PASS: R' has rank seven, nu^8=1, and trace(-nu^2)=1")
    print("PASS: coefficient pairing is perfect with determinant -1")
    print(f"PASS: Phi4 annihilator generator and even b*b*: {bb_star}")


if __name__ == "__main__":
    main()
