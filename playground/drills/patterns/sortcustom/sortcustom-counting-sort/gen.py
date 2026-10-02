def gen(rng, size):
    hi = rng.choice([1, 10, 1000])
    return {"nums": [rng.randint(-hi, hi) for _ in range(size)]}
