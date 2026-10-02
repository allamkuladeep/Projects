def gen(rng, size):
    spread = rng.choice([5, max(1, size), 10**9])
    nums = [rng.randint(-spread, spread) for _ in range(size)]
    queries = [rng.randint(-spread - 1, spread + 1) for _ in range(rng.randint(0, size))]
    return {"nums": nums, "queries": queries}
