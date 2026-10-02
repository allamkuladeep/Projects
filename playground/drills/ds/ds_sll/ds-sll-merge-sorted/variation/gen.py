def gen(rng, size):
    hi = rng.choice([2, 20, 10**9])
    return {"head": sorted(rng.randint(-hi, hi) for _ in range(size))}
