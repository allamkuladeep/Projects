def gen(rng, size):
    n = max(1, size)
    hi = rng.choice([5, 1000, 10**5])
    return {"instructions": [rng.randint(1, hi) for _ in range(n)]}
