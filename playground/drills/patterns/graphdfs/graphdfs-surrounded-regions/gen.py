def gen(rng, size):
    R, C = rng.randint(1, max(1, size)), rng.randint(1, max(1, size))
    p = rng.uniform(0.2, 0.6)
    return {"board": [["O" if rng.random() < p else "X" for _ in range(C)] for _ in range(R)]}
