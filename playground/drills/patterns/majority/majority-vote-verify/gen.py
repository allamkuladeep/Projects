def gen(rng, size):
    spread = rng.choice([1, 3, 10**9 - 1])
    m = rng.randint(0, spread)
    r = rng.random()
    if r < 0.4:
        k = rng.randint(size // 2 + 1, size) if size else 0     # a majority exists
    elif r < 0.6:
        k = size // 2                                           # exactly half (or just below)
    else:
        k = rng.randint(0, size // 2)
    others = [rng.randint(0, spread) for _ in range(size - k)]
    others = [x if x != m else m + 1 for x in others]
    nums = [m] * k + others
    rng.shuffle(nums)
    return {"nums": nums}
