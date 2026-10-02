def gen(rng, size):
    top = rng.choice([5, 50, 100])
    nums = [rng.randint(1, top) for _ in range(size)]
    r = rng.random()
    if size >= 2 and r < 0.2:
        nums[-1] = min(100, sum(nums[:-1]) + rng.randint(1, 3) * 2)
    elif r < 0.6 and sum(nums) % 2:
        i = rng.randrange(size)
        nums[i] += 1 if nums[i] < 100 else -1
    while sum(nums) > 3000:
        nums[rng.randrange(size)] = 1
    return {"nums": nums}
