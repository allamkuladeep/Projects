def gen(rng, size):
    hi = rng.choice([0, 9, 999, 10**6 - 1])
    return {"nums": [rng.randint(0, hi) for _ in range(size)]}
