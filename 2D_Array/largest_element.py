def get_largest(matrix: list[list[int]]) -> int:
    largest = matrix[0][0]

    for row in matrix:
        for num in row:

            if num > largest:
                largest = num

    return largest

def main():
    matrix = [
        [10, 25, 30],
        [45, 15, 60],
        [20, 80, 35]
    ]

    res = get_largest(matrix)
    print(f"The largest element in the matrix is: {res}")

if __name__ == '__main__':
    main()
