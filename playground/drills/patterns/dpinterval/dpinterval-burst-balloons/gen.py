def gen(rng, size):
    top = rng.choice([1, 10, 100])
    return {"nums": [rng.randint(0, top) for _ in range(size)]}
