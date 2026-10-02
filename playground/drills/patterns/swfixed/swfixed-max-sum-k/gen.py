def gen(rng, size):
    n = max(1, size)
    nums = [rng.randint(-10**4, 10**4) for _ in range(n)]
    k = rng.choice([1, n, rng.randint(1, n), rng.randint(1, n)])
    return {"nums": nums, "k": k}
