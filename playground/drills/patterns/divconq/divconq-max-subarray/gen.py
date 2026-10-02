def gen(rng, size):
    n = max(1, size)
    lo = rng.choice([-10**4, -100, -1])
    hi = rng.choice([-1, 100, 10**4])
    if lo > hi:
        lo, hi = hi, lo
    return {"nums": [rng.randint(lo, hi) for _ in range(n)]}
