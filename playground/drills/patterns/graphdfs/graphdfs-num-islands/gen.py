def gen(rng, size):
    R, C = rng.randint(1, max(1, size)), rng.randint(1, max(1, size))
    p = rng.uniform(0.2, 0.7)
    return {"grid": [["1" if rng.random() < p else "0" for _ in range(C)] for _ in range(R)]}
