def gen(rng, size):
    hi = rng.choice([1, 5, 100, 10**4])
    return {"heights": rng.choices(range(0, hi + 1), k=size)}
