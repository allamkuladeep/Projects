def gen(rng, size):
    alpha = rng.choice(["a", "ab", "ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    if rng.random() < 0.4 and size:
        unit = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 5)))
        s = (unit * (size // len(unit) + 1))[:size]
        s = "".join(c if rng.random() > 0.02 else rng.choice(alpha) for c in s)
    else:
        s = "".join(rng.choice(alpha) for _ in range(size))
    return {"s": s}
