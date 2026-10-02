def gen(rng, size):
    n = max(1, size)
    m = rng.randint(1, max(1, min(2000, n // 2)))
    pool = rng.sample(range(-10**4, 10**4 + 1), m)
    weights = [rng.randint(1, 20) for _ in range(m)]
    nums = rng.choices(pool, weights=weights, k=n)
    return {"nums": nums, "k": rng.randint(1, len(set(nums)))}
