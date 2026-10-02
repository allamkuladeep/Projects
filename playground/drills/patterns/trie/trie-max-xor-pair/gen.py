def gen(rng, size):
    hi = rng.choice([2**4, 2**10, 2**16]) - 1
    return {"nums": [rng.randint(0, hi) for _ in range(max(1, size))]}
