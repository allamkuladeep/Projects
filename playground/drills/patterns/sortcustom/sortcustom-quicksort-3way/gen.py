def gen(rng, size):
    hi = rng.choice([0, 2, 10, 10**9])
    nums = [rng.randint(-hi, hi) for _ in range(size)]
    if rng.random() < 0.15:
        nums.sort()
    return {"nums": nums}
