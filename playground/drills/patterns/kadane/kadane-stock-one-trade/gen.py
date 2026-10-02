def gen(rng, size):
    trend = rng.choice([-1, 0, 0, 1])
    prices = []
    p = rng.randint(0, 10**4)
    for _ in range(size):
        p = max(0, min(10**4, p + rng.randint(-50, 50) + trend * 5))
        prices.append(p)
    return {"prices": prices}
