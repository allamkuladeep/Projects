def gen(rng, size):
    hi = rng.choice([3, 50, 10**4])
    nums = [rng.randint(1, hi) for _ in range(size)]
    return {"nums": nums, "limit": rng.randint(0, hi)}
