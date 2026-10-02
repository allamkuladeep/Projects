def gen(rng, size):
    return {"head": [rng.randint(-10**6, 10**6) for _ in range(size)]}
