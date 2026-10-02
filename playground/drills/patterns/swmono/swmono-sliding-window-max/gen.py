def gen(rng, size):
    hi = rng.choice([2, 100, 10**4])
    nums = [rng.randint(-hi, hi) for _ in range(size)]
    if rng.random() < 0.2:
        nums.sort(reverse=rng.random() < 0.5)
    k = rng.choice([1, size, rng.randint(1, size), rng.randint(1, max(1, size // 10))])
    return {"nums": nums, "k": k}
