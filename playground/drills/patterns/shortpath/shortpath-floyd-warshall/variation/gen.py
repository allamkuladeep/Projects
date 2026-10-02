def gen(rng, size):
    n = max(2, size)
    m = rng.randint(0, min(3 * n, n * (n - 1) // 2))
    seen = set()
    while len(seen) < m:
        seen.add(tuple(sorted(rng.sample(range(n), 2))))
    edges = [[u, v, rng.randint(1, 100)] for u, v in sorted(seen)]
    rng.shuffle(edges)
    return {"n": n, "edges": edges, "threshold": rng.randint(1, 300)}
