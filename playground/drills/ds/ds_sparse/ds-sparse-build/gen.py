def gen(rng, size):
    span = rng.choice([3, 1000, 10**9])
    return {"nums": [rng.randint(-span, span) for _ in range(size)]}
