def gen(rng, size):
    m = rng.choice([1000000007, 998244353, rng.randint(2, 2 ** size + 2)])
    a = rng.choice([0, 1, m, rng.randint(0, 10**9), rng.randint(1, m) * rng.choice([1, 2, 3])])
    return {"a": min(a, 10**9), "m": min(m, 10**9 + 7)}
