def gen(rng, size):
    m, n = rng.randint(1, size), rng.randint(1, size)
    ups = []
    for _ in range(rng.randint(0, 20 * size)):
        r1, r2 = sorted((rng.randint(0, m - 1), rng.randint(0, m - 1)))
        c1, c2 = sorted((rng.randint(0, n - 1), rng.randint(0, n - 1)))
        ups.append([r1, c1, r2, c2, rng.randint(-1000, 1000)])
    return {"m": m, "n": n, "updates": ups}
