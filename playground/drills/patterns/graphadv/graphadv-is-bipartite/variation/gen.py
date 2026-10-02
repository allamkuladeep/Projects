def gen(rng, size):
    n = max(1, size)
    side = [rng.randrange(2) for _ in range(n)]
    seen = set()
    if n >= 2:
        for _ in range(rng.randint(0, 2 * n)):
            u, v = sorted(rng.sample(range(n), 2))
            if side[u] != side[v]:
                seen.add((u, v))
        if rng.random() < 0.5:
            seen.add(tuple(sorted(rng.sample(range(n), 2))))
    edges = [list(e) for e in sorted(seen)]
    rng.shuffle(edges)
    return {"n": n, "edges": edges}
