def gen(rng, size):
    return {"nums": [rng.randint(0, 1000) for _ in range(size)]}
