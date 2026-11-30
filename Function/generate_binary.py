def generate_binary(n : int) -> list[str]:
    """Return all n-bit binary numbers as a list of strings."""
    if n == 0:
        return [""]
    smaller = generate_binary(n - 1)
    return ["0" + s for s in smaller] + ["1" + s for s in smaller]


if __name__ == "__main__":
    n = int(input("How many bits? "))
    for number in generate_binary(n):
        print(number)
