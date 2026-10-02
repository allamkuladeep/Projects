def gen(rng, size):
    n = max(1, size)
    lo, hi = rng.choice([(0, 10), (-1000, 1000), (-5 * 10**4, 5 * 10**4)])
    longest = max(1, (hi - lo) // rng.choice([2, 20, 200]))
    out = []
    for _ in range(n):
        s = rng.randint(lo, hi - 1)
        out.append([s, min(hi, s + rng.randint(1, longest))])
    return {"intervals": out}
