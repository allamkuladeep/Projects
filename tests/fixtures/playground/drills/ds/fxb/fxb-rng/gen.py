def gen(rng, size):
    return {"stream": [rng.randint(0, 100) for _ in range(size)], "k": rng.randint(1, 50)}
