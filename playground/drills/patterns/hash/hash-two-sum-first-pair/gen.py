def gen(rng, size):
    bound = max(5, size)
    nums = [rng.randint(-bound, bound) for _ in range(size)]
    r = rng.random()
    if size >= 2 and r < 0.6:
        i, j = rng.sample(range(size), 2)
        target = nums[i] + nums[j]
    elif r < 0.8:
        target = 2 * bound + 1          # larger than any pair sum: no answer
    else:
        target = rng.randint(-2 * bound, 2 * bound)
    return {"nums": nums, "target": target}
