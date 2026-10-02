def gen(rng, size):
    n = max(1, size)
    hi = rng.choice([5, 100, 10**4])
    nums = [rng.randint(-hi, hi) for _ in range(n)]
    return {"nums": nums, "k": rng.randint(1, n)}
