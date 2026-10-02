def gen(rng, size):
    n = size
    top = rng.choice([10, 1000])
    d = [[0 if i == j else rng.randint(0, top) for j in range(n)] for i in range(n)]
    return {"dist": d}
