def _dag_edges(rng, n, m, back_p):
    """Distinct directed pairs (u, v) consistent with a hidden order, plus maybe one back edge."""
    perm = list(range(n))
    rng.shuffle(perm)
    m = min(m, n * (n - 1) // 2)
    seen = set()
    while len(seen) < m:
        i, j = sorted(rng.sample(range(n), 2))
        seen.add((perm[i], perm[j]))            # perm[i] comes before perm[j]
    edges = sorted(seen)
    rng.shuffle(edges)
    if n >= 2 and rng.random() < back_p:
        i, j = sorted(rng.sample(range(n), 2))
        if (perm[j], perm[i]) not in seen:
            edges.insert(rng.randrange(len(edges) + 1), (perm[j], perm[i]))
    return [list(e) for e in edges]


def gen(rng, size):
    n = max(1, size)
    edges = _dag_edges(rng, n, rng.randint(0, 2 * n), 0.5)
    if rng.random() < 0.1:
        x = rng.randrange(n)
        edges.append([x, x])
    return {"n": n, "edges": edges}
