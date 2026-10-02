def gen(rng, size):
    n = max(1, size)
    base = rng.choice([1, 6, 30, 210])        # a shared factor so many ranges have gcd > 1
    nums = [base * rng.randint(1, 10**9 // base) for _ in range(n)]
    queries = []
    for _ in range(rng.randint(0, n)):
        l = rng.randrange(n)
        r = rng.randrange(l, min(n, l + rng.choice([1, 4, 64, n])))
        queries.append([l, r])
    return {"nums": nums, "queries": queries}
