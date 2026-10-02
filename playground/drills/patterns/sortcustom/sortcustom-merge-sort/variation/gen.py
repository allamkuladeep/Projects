def gen(rng, size):
    hi = rng.choice([3, 100, 10**9])
    return {"nums": [rng.randint(-hi, hi) for _ in range(size)]}
