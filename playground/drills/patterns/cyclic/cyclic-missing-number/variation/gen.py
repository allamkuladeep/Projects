def gen(rng, size):
    return {"nums": [rng.randint(1, size) for _ in range(size)]}
