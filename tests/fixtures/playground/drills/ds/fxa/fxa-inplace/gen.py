def gen(rng, size):
    return {"nums": [rng.randint(-1000, 1000) for _ in range(size)]}
