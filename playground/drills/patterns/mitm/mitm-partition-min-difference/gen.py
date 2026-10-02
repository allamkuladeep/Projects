def gen(rng, size):
    top = rng.choice([10, 1000, 10**7])
    return {"nums": [rng.randint(-top, top) for _ in range(2 * size)]}
