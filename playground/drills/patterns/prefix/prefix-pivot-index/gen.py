def gen(rng, size):
    return {"nums": [rng.randint(-5, 5) for _ in range(size)]}
