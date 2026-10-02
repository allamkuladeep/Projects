def gen(rng, size):
    vals, v = [], rng.randint(-10**9, -10**9 + 10**6)
    for d in rng.choices(range(1, 10**5), k=size):     # distinct, ascending, stays below 10^9
        v += d
        vals.append(v)
    k = rng.randint(0, size) if size else 0
    nums = vals[k:] + vals[:k]
    if nums and rng.random() < 0.6:
        target = rng.choice(nums)
    else:
        target = rng.randint(-10**9, 10**9)
    return {"nums": nums, "target": target}
