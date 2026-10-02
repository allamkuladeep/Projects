def gen(rng, size):
    hi = rng.choice([1, 10, 10**4])
    return {"nums": rng.choices(range(hi + 1), k=size)}
