def gen(rng, size):
    n = size
    adj = [[] for _ in range(n)]
    seen = set()
    if n >= 2:
        for _ in range(rng.randint(0, 2 * n)):
            u, v = rng.randrange(n), rng.randrange(n)
            if u == v or (min(u, v), max(u, v)) in seen:
                continue
            seen.add((min(u, v), max(u, v)))
            adj[u].append(v)
            adj[v].append(u)
    for nbrs in adj:
        rng.shuffle(nbrs)
    return {"adj": adj}
