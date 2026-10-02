def gen(rng, size):
    p = rng.choice([0.0, 0.3, 0.5, 0.7, 1.0])
    return {"nums": [1 if rng.random() < p else 0 for _ in range(size)]}
