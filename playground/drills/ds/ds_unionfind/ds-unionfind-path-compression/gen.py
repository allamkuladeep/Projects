def gen(rng, size):
    n = size
    perm = list(range(n))
    rng.shuffle(perm)
    p_root = rng.choice([0.001, 0.02, 0.2])
    back = rng.choice([1, 2, 4])
    parent = [0] * n
    for i in range(n):
        if i == 0 or rng.random() < p_root:
            parent[perm[i]] = perm[i]
        else:
            parent[perm[i]] = perm[rng.randint(max(0, i - back), i - 1)]
    queries = [rng.randrange(n) for _ in range(rng.randint(0, n))] if n else []
    return {"parent": parent, "queries": queries}
