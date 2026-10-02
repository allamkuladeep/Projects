def gen(rng, size):
    hi = rng.choice([3, 20, size + 1, 10**9])
    nums = sorted(rng.choices(range(-hi, hi + 1), k=size))
    if nums and rng.random() < 0.7:
        target = rng.choice(nums)
    else:
        target = rng.randint(-hi - 2, hi + 2)
    return {"nums": nums, "target": target}
