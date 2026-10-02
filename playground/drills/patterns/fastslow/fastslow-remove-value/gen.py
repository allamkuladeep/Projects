def gen(rng, size):
    hi = rng.choice([1, 2, 5])
    nums = [rng.randint(0, hi) for _ in range(size)]
    return {"nums": nums, "val": rng.randint(0, 5)}
