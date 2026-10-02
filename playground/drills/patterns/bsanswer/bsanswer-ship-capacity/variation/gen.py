def gen(rng, size):
    n = max(2, size)
    top = rng.choice([2 * n, 100 * n, 10**9])
    position = rng.sample(range(1, top + 1), n)
    m = rng.choice([2, n, rng.randint(2, n)])
    return {"position": position, "m": m}
