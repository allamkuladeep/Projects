def gen(rng, size):
    n = max(1, size)
    m = rng.randint(-10**9, 10**9 - 1)
    k = rng.randint(n // 2 + 1, n)
    spread = rng.choice([3, 10**9])
    others = [rng.randint(-spread, spread) for _ in range(n - k)]
    others = [x if x != m else x + 1 for x in others]
    nums = [m] * k + others
    rng.shuffle(nums)
    return {"nums": nums}
