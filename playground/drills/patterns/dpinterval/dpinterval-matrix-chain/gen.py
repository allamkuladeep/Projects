def gen(rng, size):
    top = rng.choice([5, 50, 500])
    return {"dims": [rng.randint(1, top) for _ in range(size + 1)]}
