"""A simple Matrix class with common operations (pure Python, no dependencies)."""

from fractions import Fraction


class Matrix:
    def __init__(self, data):
        if not data or not all(len(row) == len(data[0]) for row in data):
            raise ValueError("Matrix rows must be non-empty and of equal length")
        self.data = [list(row) for row in data]
        self.rows = len(data)
        self.cols = len(data[0])

    # ---------- construction helpers ----------
    @classmethod
    def identity(cls, n):
        return cls([[1 if i == j else 0 for j in range(n)] for i in range(n)])

    @classmethod
    def zeros(cls, rows, cols):
        return cls([[0] * cols for _ in range(rows)])

    # ---------- display ----------
    def __repr__(self):
        width = max(len(str(x)) for row in self.data for x in row)
        return "\n".join(
            "[ " + "  ".join(str(x).rjust(width) for x in row) + " ]"
            for row in self.data
        )

    def __eq__(self, other):
        return isinstance(other, Matrix) and self.data == other.data

    # ---------- arithmetic ----------
    def __add__(self, other):
        self._check_same_shape(other)
        return Matrix([[a + b for a, b in zip(r1, r2)]
                       for r1, r2 in zip(self.data, other.data)])

    def __sub__(self, other):
        self._check_same_shape(other)
        return Matrix([[a - b for a, b in zip(r1, r2)]
                       for r1, r2 in zip(self.data, other.data)])

    def __mul__(self, other):
        # Scalar multiplication
        if isinstance(other, (int, float, Fraction)):
            return Matrix([[x * other for x in row] for row in self.data])
        # Matrix multiplication
        if self.cols != other.rows:
            raise ValueError("Columns of A must equal rows of B")
        return Matrix([
            [sum(self.data[i][k] * other.data[k][j] for k in range(self.cols))
             for j in range(other.cols)]
            for i in range(self.rows)
        ])

    __rmul__ = __mul__

    # ---------- other operations ----------
    def transpose(self):
        return Matrix([list(col) for col in zip(*self.data)])

    def minor(self, i, j):
        return Matrix([row[:j] + row[j + 1:]
                       for r, row in enumerate(self.data) if r != i])

    def determinant(self):
        self._check_square()
        if self.rows == 1:
            return self.data[0][0]
        if self.rows == 2:
            a, b = self.data[0]
            c, d = self.data[1]
            return a * d - b * c
        # Cofactor expansion along the first row
        return sum((-1) ** j * self.data[0][j] * self.minor(0, j).determinant()
                   for j in range(self.cols))

    def inverse(self):
        """Gauss-Jordan elimination using exact fractions."""
        self._check_square()
        n = self.rows
        aug = [[Fraction(x) for x in row] + [Fraction(int(i == j)) for j in range(n)]
               for i, row in enumerate(self.data)]
        for col in range(n):
            pivot = next((r for r in range(col, n) if aug[r][col] != 0), None)
            if pivot is None:
                raise ValueError("Matrix is singular (no inverse)")
            aug[col], aug[pivot] = aug[pivot], aug[col]
            p = aug[col][col]
            aug[col] = [x / p for x in aug[col]]
            for r in range(n):
                if r != col:
                    factor = aug[r][col]
                    aug[r] = [a - factor * b for a, b in zip(aug[r], aug[col])]
        return Matrix([row[n:] for row in aug])

    def trace(self):
        self._check_square()
        return sum(self.data[i][i] for i in range(self.rows))

    # ---------- validation ----------
    def _check_same_shape(self, other):
        if (self.rows, self.cols) != (other.rows, other.cols):
            raise ValueError("Matrices must have the same dimensions")

    def _check_square(self):
        if self.rows != self.cols:
            raise ValueError("Matrix must be square")


if __name__ == "__main__":
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[5, 6], [7, 8]])

    print("A =", A, sep="\n")
    print("\nB =", B, sep="\n")
    print("\nA + B =", A + B, sep="\n")
    print("\nA - B =", A - B, sep="\n")
    print("\nA * B =", A * B, sep="\n")
    print("\n3 * A =", 3 * A, sep="\n")
    print("\nTranspose of A =", A.transpose(), sep="\n")
    print("\nDeterminant of A =", A.determinant())
    print("\nInverse of A =", A.inverse(), sep="\n")
    print("\nA * A^-1 =", A * A.inverse(), sep="\n")

    C = Matrix([[2, 0, 1], [1, 3, 2], [1, 1, 1]])
    print("\n3x3 determinant of C =", C.determinant())
    print("Trace of C =", C.trace())
