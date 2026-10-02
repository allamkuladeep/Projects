def gen(rng, size):
    return {"head": [rng.randint(-1000, 1000) for _ in range(size)]}
