def gen(rng, size):
    hi = max(1, size // 2)
    return {"nums": [rng.randint(0, hi) for _ in range(size)]}
