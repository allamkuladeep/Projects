def gen(rng, size):
    n = max(1, size)
    span = rng.choice([3, 1000, 10**9])
    nums = [rng.randint(-span, span) for _ in range(n)]
    queries = []
    for _ in range(rng.randint(0, n)):
        l = rng.randrange(n)
        queries.append([l, rng.randrange(l, n)])
    return {"nums": nums, "queries": queries}
