def gen(rng, size):
    n = size
    edges = []
    if n >= 2:
        acyclic = rng.random() < 0.5
        perm = list(range(n))
        rng.shuffle(perm)
        for _ in range(rng.randint(0, 2 * n)):
            i, j = rng.sample(range(n), 2)
            if acyclic and i > j:
                i, j = j, i
            edges.append([perm[i], perm[j]])
    return {"n": n, "edges": edges}
