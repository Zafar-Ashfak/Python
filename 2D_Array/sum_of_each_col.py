# Write a Python method to calculate the sum of every column in a matrix.

def sum_of_each_col(matrix : list[list[int]]):
    rows = len(matrix)
    cols = len(matrix[0])

    for j in range(cols):
        total = 0

        for i in range(rows):
            total += matrix[i][j]

        print(total)


def main():
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    sum_of_each_col(matrix)

if __name__ == '__main__':
    main()