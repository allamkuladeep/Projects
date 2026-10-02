def gen(rng, size):
    alpha = rng.choice(["a", "ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    if rng.random() < 0.5 and size:
        unit = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 5)))
        s = (unit * (size // len(unit) + 1))[:size]
    else:
        s = "".join(rng.choice(alpha) for _ in range(size))
    return {"s": s}
