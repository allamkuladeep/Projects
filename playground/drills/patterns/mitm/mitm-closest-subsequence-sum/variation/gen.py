def gen(rng, size):
    top = rng.choice([1, 3, 20, 10**6])
    nums = [rng.randint(-top, top) for _ in range(size)]
    if rng.random() < 0.6:
        target = sum(x for x in nums if rng.random() < 0.5)
    else:
        target = rng.randint(-size * top, size * top)
    return {"nums": nums, "target": target}
