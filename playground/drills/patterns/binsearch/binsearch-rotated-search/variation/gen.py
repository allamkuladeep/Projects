def gen(rng, size):
    n = max(1, size)
    vals, v = [], rng.randint(-10**9, -10**9 + 10**6)
    for d in rng.choices(range(1, 10**5), k=n):        # distinct, ascending, stays below 10^9
        v += d
        vals.append(v)
    k = rng.randint(0, n - 1)
    return {"nums": vals[k:] + vals[:k]}
