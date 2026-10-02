def gen(rng, size):
    alpha = rng.choice(["ab", "abc"])
    unit = "".join(rng.choice(alpha) for _ in range(rng.randint(1, max(1, min(8, size)))))
    if rng.random() < 0.7:
        s = (unit * (size // len(unit) + 1))[:size]
        if rng.random() < 0.2 and size > 1:
            i = rng.randint(0, size - 1)
            s = s[:i] + rng.choice(alpha) + s[i + 1:]
    else:
        s = "".join(rng.choice(alpha) for _ in range(size))
    return {"s": s}
