def gen(rng, size):
    n = max(1, size)
    span = rng.choice([5, 100, 10**4])
    nums = [rng.randint(-span, span) for _ in range(n)]
    k = rng.choice([min(nums), rng.randint(min(nums), max(nums) + 1), rng.randint(min(nums), 10**5), 10**8])
    return {"nums": nums, "k": k}
