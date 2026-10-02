def gen(rng, size):
    vals = list(range(1, size + 1))
    rng.shuffle(vals)
    d = rng.randint(0, size // 2)
    nums = vals[:size - d] + vals[:d]       # the first d values appear twice
    rng.shuffle(nums)
    return {"nums": nums}
