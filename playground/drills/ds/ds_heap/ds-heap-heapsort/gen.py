def gen(rng, size):
    hi = rng.choice([3, 100, 10**6])
    nums = [rng.randint(-hi, hi) for _ in range(size)]
    shape = rng.random()
    if shape < 0.1:
        nums.sort()
    elif shape < 0.2:
        nums.sort(reverse=True)
    return {"nums": nums}
