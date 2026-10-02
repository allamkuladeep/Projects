def gen(rng, size):
    alpha = rng.choice(["a", "ab", "abc"])
    unit = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 6)))
    if rng.random() < 0.6:
        s = (unit * (size // len(unit) + 1))[:size]
    else:
        s = "".join(rng.choice(alpha) for _ in range(size))
    return {"s": s}
