def gen(rng, size):
    hi = rng.choice([1, 2, 10])
    return {"nums": [rng.randint(-hi, hi) for _ in range(size)]}
