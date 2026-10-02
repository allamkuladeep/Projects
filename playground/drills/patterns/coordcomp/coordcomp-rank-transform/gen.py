def gen(rng, size):
    spread = rng.choice([3, max(1, size), 10**9])
    return {"arr": [rng.randint(-spread, spread) for _ in range(size)]}
