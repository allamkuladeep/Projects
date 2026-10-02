def gen(rng, size):
    hi = rng.choice([1, 3, 1000])
    nums = [rng.randint(-hi, hi) for _ in range(size)]
    return {"nums": nums, "target": rng.choice(nums)}
