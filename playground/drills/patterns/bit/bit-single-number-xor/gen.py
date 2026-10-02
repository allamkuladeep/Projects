def gen(rng, size):
    vals = rng.sample(range(-10**9, 10**9 + 1), size + 1)
    nums = vals[:size] * 2 + [vals[size]]
    rng.shuffle(nums)
    return {"nums": nums}
