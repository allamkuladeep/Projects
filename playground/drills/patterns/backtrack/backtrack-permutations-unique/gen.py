def gen(rng, size):
    n = max(1, size)
    hi = rng.choice([1, 2, 10])
    return {"nums": [rng.randint(-hi, hi) for _ in range(n)]}
