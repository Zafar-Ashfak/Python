# Write a Python method to convert rows into columns and columns into rows.

def transpose_matrix(matrix: list[list[int]]):
    rows = len(matrix)
    cols = len(matrix[0])

    transpose = []

    for j in range(cols):
        new_row = []

        for i in range(rows):
            new_row.append(matrix[i][j])

        transpose.append(new_row)

    print(transpose)


def main():
    matrix = [
        [1, 2, 3],
        [4, 5, 6]
    ]

    transpose_matrix(matrix)


if __name__ == '__main__':
    main()
