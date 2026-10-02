def gen(rng, size):
    n = max(1, size)
    lo, hi = rng.choice([(-3, 3), (-1000, 1000), (-2**31, 2**31 - 1)])
    nums = [rng.randint(lo, hi) for _ in range(n)]
    k = rng.choice([1, 2, rng.randint(1, n), n])
    return {"nums": nums, "k": min(k, n)}
