def gen(rng, size):
    n = max(1, size)
    return {"n": n, "k": rng.randint(1, n)}
