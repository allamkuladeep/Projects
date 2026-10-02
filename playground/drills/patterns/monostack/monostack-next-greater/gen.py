def gen(rng, size):
    hi = rng.choice([3, 10, 1000, 10**9])
    return {"nums": rng.choices(range(-hi, hi + 1), k=size)}
