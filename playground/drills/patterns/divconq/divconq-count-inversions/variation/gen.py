def gen(rng, size):
    lo, hi = rng.choice([(-3, 3), (-1000, 1000), (-2**31, 2**31 - 1)])
    return {"nums": [rng.randint(lo, hi) for _ in range(size)]}
