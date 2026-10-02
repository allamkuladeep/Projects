def gen(rng, size):
    R, C = rng.randint(1, max(1, size)), rng.randint(1, max(1, size))
    hi = rng.choice([10, 1000, 10**6])
    return {"heights": [[rng.randint(1, hi) for _ in range(C)] for _ in range(R)]}
