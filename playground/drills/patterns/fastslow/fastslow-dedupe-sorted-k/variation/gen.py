def gen(rng, size):
    spread = rng.choice([2, max(1, size // 3), 10**4])
    return {"nums": [rng.randint(-spread, spread) for _ in range(size)]}
