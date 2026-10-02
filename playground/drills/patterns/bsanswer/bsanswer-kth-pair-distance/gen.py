def gen(rng, size):
    n = max(2, size)
    top = rng.choice([5, 1000, 10**6])
    nums = [rng.randint(0, top) for _ in range(n)]
    total = n * (n - 1) // 2
    k = rng.choice([1, total, rng.randint(1, total)])
    return {"nums": nums, "k": k}
