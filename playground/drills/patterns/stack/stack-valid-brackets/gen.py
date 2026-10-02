PAIRS = {"(": ")", "[": "]", "{": "}"}


def gen(rng, size):
    n = size - (size % 2)
    out, stack = [], []
    for i in range(n):
        left = n - i
        if stack and (left == len(stack) or rng.random() < 0.5):
            out.append(PAIRS[stack.pop()])
        else:
            ch = rng.choice("([{")
            stack.append(ch)
            out.append(ch)
    if size % 2 == 1:
        out.insert(rng.randint(0, len(out)), rng.choice("()[]{}"))
    elif out and rng.random() < 0.5:
        # break it: replace one character with a random bracket
        out[rng.randrange(len(out))] = rng.choice("()[]{}")
    return {"s": "".join(out)}
