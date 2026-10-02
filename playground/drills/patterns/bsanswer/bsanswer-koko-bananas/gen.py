def gen(rng, size):
    n = max(1, size)
    top = rng.choice([10, 1000, 10**9])
    piles = [rng.randint(1, top) for _ in range(n)]
    h = n + rng.choice([0, rng.randint(0, n), rng.randint(0, 10 * n), rng.randint(0, 10**9 - n)])
    return {"piles": piles, "h": h}
