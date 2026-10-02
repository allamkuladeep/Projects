def gen(rng, size):
    alpha = rng.choice(["ab", "abcde", "abcdeABCDE"])
    s = "".join(rng.choice(alpha) for _ in range(size))
    m = rng.randint(1, 8)
    t = "".join(rng.choice(alpha) for _ in range(m))
    return {"s": s, "t": t}
