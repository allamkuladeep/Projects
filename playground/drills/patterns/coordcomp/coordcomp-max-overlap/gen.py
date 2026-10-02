def gen(rng, size):
    spread = rng.choice([10, 1000, 10**9])
    out = []
    for _ in range(size):
        l = rng.randint(0, spread)
        r = min(spread, l + rng.randint(0, max(1, spread // rng.choice([2, 10, 100]))))
        out.append([l, r])
    return {"intervals": out}
