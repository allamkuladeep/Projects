def gen(rng, size):
    top = rng.choice([5, 50, 1000, 10**4])
    qs = []
    for _ in range(size):
        n = rng.randint(0, top)
        qs.append([n, rng.randint(0, n + 2)])
    return {"queries": qs}
