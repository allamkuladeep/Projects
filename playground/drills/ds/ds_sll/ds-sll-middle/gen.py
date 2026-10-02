def gen(rng, size):
    hi = rng.choice([5, 100, 10**9])
    return {"head": [rng.randint(-hi, hi) for _ in range(size)]}
