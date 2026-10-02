def gen(rng, size):
    n = max(1, size)
    spread = rng.choice([1, 5, max(1, n // 2), 10**6])
    nums = [rng.randint(0, spread) for _ in range(n)]
    k = rng.choice([1, n, rng.randint(1, n), rng.randint(1, min(n, 50))])
    return {"nums": nums, "k": k}
