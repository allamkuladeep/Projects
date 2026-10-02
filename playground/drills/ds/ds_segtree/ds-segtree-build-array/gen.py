def gen(rng, size):
    return {"nums": [rng.randint(-10**4, 10**4) for _ in range(size)]}
