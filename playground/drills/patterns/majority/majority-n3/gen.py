def gen(rng, size):
    spread = rng.choice([2, 5, 10**9])
    heavy = [rng.randint(-spread, spread) for _ in range(rng.randint(0, 2))]
    nums = []
    for h in heavy:
        nums += [h] * rng.randint(size // 4, size // 3 + 1)
    nums = nums[:size]
    while len(nums) < size:
        nums.append(rng.randint(-spread, spread))
    rng.shuffle(nums)
    return {"nums": nums}
