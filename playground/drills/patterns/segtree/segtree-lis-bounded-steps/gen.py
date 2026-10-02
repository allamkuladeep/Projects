def gen(rng, size):
    n = max(1, size)
    hi = rng.choice([10, 1000, 10**4])
    nums = [rng.randint(1, hi) for _ in range(n)]
    return {"nums": nums, "k": rng.randint(1, rng.choice([3, hi]))}
