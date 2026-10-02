def gen(rng, size):
    return {"matrix": [[rng.randint(-1000, 1000) for _ in range(size)] for _ in range(size)]}
