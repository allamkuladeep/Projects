def gen(rng, size):
    n = size
    perm = list(range(n))
    rng.shuffle(perm)
    edges = []
    if n >= 2:
        for _ in range(rng.randint(0, 2 * n)):
            i, j = sorted(rng.sample(range(n), 2))
            edges.append([perm[i], perm[j]])
    return {"n": n, "edges": edges}
