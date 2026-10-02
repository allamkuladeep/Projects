def gen(rng, size):
    n = max(1, size)
    top = rng.choice([1, 10, 500])
    weights = [rng.randint(1, top) for _ in range(n)]
    days = rng.choice([1, n, rng.randint(1, n), rng.randint(1, max(1, n // 10))])
    return {"weights": weights, "days": days}
