def gen(rng, size):
    n = size
    top = rng.choice([10, 1000])
    sym = rng.random() < 0.5
    d = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and (not sym or i < j):
                d[i][j] = rng.randint(0, top)
                if sym:
                    d[j][i] = d[i][j]
    return {"dist": d}
