def gen(rng, size):
    return {"nums": [rng.randint(1, 10**4) for _ in range(size)]}
