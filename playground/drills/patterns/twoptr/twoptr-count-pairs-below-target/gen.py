def gen(rng, size):
    nums = sorted(rng.randint(-10**6, 10**6) for _ in range(size))
    target = rng.randint(-2 * 10**6, 2 * 10**6)
    return {"nums": nums, "target": target}
