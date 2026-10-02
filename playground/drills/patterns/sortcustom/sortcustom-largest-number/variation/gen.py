def gen(rng, size):
    hi = rng.choice([3, 20, 100])
    return {"nums": [rng.randint(-hi, hi) for _ in range(size)]}
