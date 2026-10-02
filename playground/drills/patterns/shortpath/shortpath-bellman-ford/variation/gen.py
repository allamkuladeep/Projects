def _pot_edges(rng, n, m, distinct=True):
    """Directed weighted edges with possibly negative weights but no negative cycle:
    w' = w + p[u] - p[v] with w >= 0, so every cycle keeps its non-negative base weight."""
    p = [rng.randint(-50, 50) for _ in range(n)]
    pairs = []
    if n >= 2:
        m = min(m, n * (n - 1)) if distinct else m
        seen = set()
        while len(pairs) < m:
            u, v = rng.sample(range(n), 2)
            if distinct and (u, v) in seen:
                continue
            seen.add((u, v))
            pairs.append((u, v))
    return [[u, v, rng.randint(0, 50) + p[u] - p[v]] for u, v in pairs]


def gen(rng, size):
    n = max(1, size)
    edges = _pot_edges(rng, n, rng.randint(0, 4 * n))
    if n >= 2 and rng.random() < 0.5:
        u, v = rng.sample(range(n), 2)
        edges.insert(rng.randrange(len(edges) + 1), [u, v, -rng.randint(1, 150)])
    return {"n": n, "edges": edges}
