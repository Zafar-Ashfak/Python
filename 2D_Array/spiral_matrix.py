def generate_spiral(n : int):
    """Generate an n x n matrix filled with 1.n^2 in clockwise spiral order."""
    matrix = [[0] * n for _ in range(n)]
    top, bottom, left, right = 0, n - 1, 0, n - 1
    num = 1

    while top <= bottom and left <= right:
        for col in range(left, right + 1):      # left -> right
            matrix[top][col] = num
            num += 1
        top += 1

        for row in range(top, bottom + 1):      # top -> bottom
            matrix[row][right] = num
            num += 1
        right -= 1

        if top <= bottom:
            for col in range(right, left - 1, -1):  # right -> left
                matrix[bottom][col] = num
                num += 1
            bottom -= 1

        if left <= right:
            for row in range(bottom, top - 1, -1):  # bottom -> top
                matrix[row][left] = num
                num += 1
            left += 1

    return matrix


def spiral_order(matrix):
    """Return the elements of any m x n matrix in clockwise spiral order."""
    if not matrix:
        return []

    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    while top <= bottom and left <= right:
        for col in range(left, right + 1):
            result.append(matrix[top][col])
        top += 1

        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1

        if top <= bottom:
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])
            bottom -= 1

        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1

    return result


if __name__ == "__main__":
    # Generate a 4x4 spiral matrix
    for row in generate_spiral(4):
        print(" ".join(f"{x:2}" for x in row))

    # Read a matrix in spiral order
    print(spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
    # [1, 2, 3, 6, 9, 8, 7, 4, 5]
