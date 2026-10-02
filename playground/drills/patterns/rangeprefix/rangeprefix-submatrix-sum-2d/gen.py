def gen(rng, size):
    m, n = rng.randint(1, size), rng.randint(1, size)
    matrix = [[rng.randint(-1000, 1000) for _ in range(n)] for _ in range(m)]
    qs = []
    for _ in range(rng.randint(0, 20 * size)):
        r1, r2 = sorted((rng.randint(0, m - 1), rng.randint(0, m - 1)))
        c1, c2 = sorted((rng.randint(0, n - 1), rng.randint(0, n - 1)))
        qs.append([r1, c1, r2, c2])
    return {"matrix": matrix, "queries": qs}
