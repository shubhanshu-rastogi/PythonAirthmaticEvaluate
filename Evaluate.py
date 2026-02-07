from typing import Optional


def evaluate(expression: str) -> Optional[int]:
    """Returns the result, or None if there was an error."""

    # Remove whitespace
    expr = expression.replace(" ", "")
    if not expr:
        return None

    def apply_operator(a: int, operator: str, b: int) -> Optional[int]:
        if operator == "+":
            return a + b
        if operator == "-":
            return a - b
        if operator == "*":
            return a * b
        if operator == "/":
            if b == 0:
                return None
            return int(a / b)
        return None

    def eval_flat(s: str) -> Optional[int]:
        """Evaluate an expression with no parentheses."""

        if not s:
            return None

        i = 0
        n = len(s)

        def read_number() -> Optional[int]:
            nonlocal i

            if i >= n:
                return None

            sign = 1
            if s[i] in "+-":
                sign = -1 if s[i] == "-" else 1
                i += 1
                if i >= n:
                    return None

            if not s[i].isdigit():
                return None

            value = 0
            while i < n and s[i].isdigit():
                value = value * 10 + (ord(s[i]) - ord("0"))
                i += 1

            return sign * value

        # First number
        left = read_number()
        if left is None:
            return None

        # Repeated operator + number
        while i < n:
            op = s[i]
            if op not in "+-*/":
                return None
            i += 1

            right = read_number()
            if right is None:
                return None

            left = apply_operator(left, op, right)
            if left is None:
                return None

        return left

    # Stack-based parentheses handling
    stack: list[str] = []

    for ch in expr:
        if ch != ")":
            stack.append(ch)
            continue

        if "(" not in stack:
            return None

        inner = []
        while stack and stack[-1] != "(":
            inner.append(stack.pop())

        if not stack:
            return None

        stack.pop()

        inside_expr = "".join(reversed(inner))
        if inside_expr == "":
            return None

        value = eval_flat(inside_expr)
        if value is None:
            return None

        # Push computed value back onto stack
        for c in str(value):
            stack.append(c)

    # Unbalanced parentheses
    if "(" in stack:
        return None

    # Final flat evaluation
    return eval_flat("".join(stack))


print(evaluate("4 + (12 / (1 * 2))"))
print(evaluate("1+3"))
print(evaluate("(1 + 3) * 2"))
print(evaluate("(4 / 2) + 6"))
print(evaluate("(1 + (12 * 2)"))
