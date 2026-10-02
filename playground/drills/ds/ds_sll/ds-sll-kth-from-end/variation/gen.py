def gen(rng, size):
    n = max(1, size)
    vals = [rng.randint(-10**9, 10**9) for _ in range(n)]
    k = rng.choice([1, n, rng.randint(1, n)])
    return {"head": vals, "k": k}
