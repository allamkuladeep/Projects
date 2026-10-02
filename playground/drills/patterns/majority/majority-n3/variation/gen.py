def gen(rng, size):
    k = rng.randint(2, 10)
    spread = rng.choice([3, 20, 10**9])
    nums = []
    for _ in range(rng.randint(0, k - 1)):
        nums += [rng.randint(-spread, spread)] * rng.randint(size // (k + 1), size // k + 1)
    nums = nums[:size]
    while len(nums) < size:
        nums.append(rng.randint(-spread, spread))
    rng.shuffle(nums)
    return {"nums": nums, "k": k}
