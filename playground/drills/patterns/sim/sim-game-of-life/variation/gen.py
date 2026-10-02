def gen(rng, size):
    m, n = rng.randint(3, size), rng.randint(3, size)
    p = rng.choice([0.0, 0.2, 0.5])
    return {"board": [[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(m)]}
