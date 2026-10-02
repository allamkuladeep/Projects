def gen(rng, size):
    k = rng.choice([0, 1, 2, rng.randint(1, 300)]) if size else rng.choice([0, 1, 3])
    lists = [[] for _ in range(k)]
    if k:
        for _ in range(size):
            lists[rng.randrange(k)].append(rng.randint(-10**4, 10**4))
    return {"lists": [sorted(x) for x in lists]}
