def gen(rng, size):
    top = rng.choice([10, 1000, 10**9])
    weights = [rng.randint(1, top) for _ in range(size)]
    total = sum(weights)
    limit = rng.randint(0, total) if rng.random() < 0.9 else rng.randint(0, 3 * 10**10)
    return {"weights": weights, "limit": limit}
