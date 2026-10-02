def gen(rng, size):
    hi = rng.choice([3, 1000, 10**9])
    nums = [rng.randint(-hi, hi) for _ in range(size)]
    mode = rng.random()
    if mode < 0.15:
        nums.sort()
    elif mode < 0.3:
        nums.sort(reverse=True)
    return {"nums": nums}
