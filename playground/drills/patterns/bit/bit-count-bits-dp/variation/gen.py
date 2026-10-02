def gen(rng, size):
    hi = rng.choice([7, 1023, 2**30 - 1])
    return {"nums": [rng.randint(0, hi) for _ in range(size)]}
