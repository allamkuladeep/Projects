def gen(rng, size):
    k = rng.randint(0, size)
    nums = list(range(1, k + 1)) + [rng.randint(-5, 2 * size + 2) for _ in range(size - k)]
    rng.shuffle(nums)
    return {"nums": nums}
