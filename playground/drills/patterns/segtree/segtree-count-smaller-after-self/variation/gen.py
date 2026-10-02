def gen(rng, size):
    n = max(1, size)
    hi = rng.choice([3, 1000, 2**31 - 1])
    lo_v = -2**31 if hi == 2**31 - 1 else -hi
    nums = [rng.randint(lo_v, hi) for _ in range(n)]
    width = 5 if hi == 3 else 10**5
    lower = rng.randint(-width, width)
    upper = min(10**5, lower + rng.randint(0, rng.choice([0, 5, width])))
    return {"nums": nums, "lower": lower, "upper": upper}
