def gen(rng, size):
    n = rng.choice([size + 1 + rng.randint(0, 5), rng.randint(size + 1, 10**6)])
    n = max(n, 2)
    cuts = rng.sample(range(1, n), min(size, n - 1))
    return {"n": n, "cuts": cuts}
