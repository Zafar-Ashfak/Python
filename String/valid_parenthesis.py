def is_valid(s: str) -> bool:
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False

    return not stack


if __name__ == "__main__":
    tests = ["()", "()[]{}", "(]", "([)]", "{[]}", "((", ""]
    for t in tests:
        print(f"{t!r:10} -> {is_valid(t)}")
