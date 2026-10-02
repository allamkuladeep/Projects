def gen(rng, size):
    return {"nums": sorted(rng.sample(range(-10**4, 10**4 + 1), size))}
