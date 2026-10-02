def gen(rng, size):
    n = max(1, size)
    side = [rng.randrange(2) for _ in range(n)]
    adj = [set() for _ in range(n)]
    if n >= 2:
        for _ in range(rng.randint(0, 2 * n)):
            u, v = rng.sample(range(n), 2)
            if side[u] != side[v]:
                adj[u].add(v)
                adj[v].add(u)
        if rng.random() < 0.5:
            u, v = rng.sample(range(n), 2)
            adj[u].add(v)
            adj[v].add(u)
    return {"graph": [sorted(s) for s in adj]}
