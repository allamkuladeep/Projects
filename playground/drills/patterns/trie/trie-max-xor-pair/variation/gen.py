def gen(rng, size):
    hi = rng.choice([2**4, 2**10, 2**16]) - 1
    n = max(1, size)
    nums = [rng.randint(0, hi) for _ in range(n)]
    queries = [[rng.randint(0, hi), rng.randint(0, hi)] for _ in range(n)]
    return {"nums": nums, "queries": queries}
