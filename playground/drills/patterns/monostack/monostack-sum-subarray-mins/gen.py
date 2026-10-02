def gen(rng, size):
    hi = rng.choice([3, 50, 30000])
    return {"arr": rng.choices(range(1, hi + 1), k=size)}
