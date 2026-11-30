def fibonacci(n : int):
    """Return the nth Fibonacci number (0-indexed)."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def fibonacci_series(count):
    """Return the first `count` Fibonacci numbers as a list."""
    return [fibonacci(i) for i in range(count)]


if __name__ == "__main__":
    n = int(input("How many terms? "))
    print(fibonacci_series(n))
