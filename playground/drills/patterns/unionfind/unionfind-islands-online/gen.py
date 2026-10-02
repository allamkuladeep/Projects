def gen(rng, size):
    m, n = rng.randint(1, 50), rng.randint(1, 50)
    k = max(1, size)
    return {"m": m, "n": n, "positions": [[rng.randrange(m), rng.randrange(n)] for _ in range(k)]}
