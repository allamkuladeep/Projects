def gen(rng, size):
    n = max(1, size)
    hi = rng.choice([3, 100, 10**4])
    return {"nums": [rng.randint(-hi, hi) for _ in range(n)]}
