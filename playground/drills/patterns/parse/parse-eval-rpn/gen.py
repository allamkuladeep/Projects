LIMIT = 10**9


def _apply(op, a, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b > 0) else -q


def gen(rng, size):
    n = max(1, (size + 1) // 2)        # number of operands; tokens = 2n - 1
    tokens, stack = [], []
    pushed = 0
    while pushed < n or len(stack) > 1:
        if pushed < n and (len(stack) < 2 or rng.random() < 0.5):
            v = rng.randint(-200, 200)
            tokens.append(str(v))
            stack.append(v)
            pushed += 1
            continue
        b = stack.pop()
        a = stack.pop()
        op = rng.choice("+-*/")
        if op == "/" and b == 0:
            op = "+"
        r = _apply(op, a, b)
        if abs(r) > LIMIT:
            op = "-" if (a > 0) == (b > 0) else "+"
            r = _apply(op, a, b)
        tokens.append(op)
        stack.append(r)
    return {"tokens": tokens}
