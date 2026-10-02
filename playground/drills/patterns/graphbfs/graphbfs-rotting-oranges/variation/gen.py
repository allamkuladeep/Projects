def gen(rng, size):
    R, C = rng.randint(1, max(1, size)), rng.randint(1, max(1, size))
    p0 = rng.choice([0.02, 0.1, 0.5])
    mat = [[0 if rng.random() < p0 else 1 for _ in range(C)] for _ in range(R)]
    mat[rng.randrange(R)][rng.randrange(C)] = 0
    return {"mat": mat}
