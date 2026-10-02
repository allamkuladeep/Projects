def gen(rng, size):
    n = size
    directed = rng.random() < 0.5
    edges, seen = [], set()
    if n >= 2:
        for _ in range(rng.randint(0, 2 * n)):
            u, v = rng.randrange(n), rng.randrange(n)
            if u == v:
                continue
            key = (u, v) if directed else (min(u, v), max(u, v))
            if key in seen:
                continue
            seen.add(key)
            edges.append([u, v])
    return {"n": n, "edges": edges, "directed": directed}
