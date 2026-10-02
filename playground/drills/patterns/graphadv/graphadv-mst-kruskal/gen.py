def _connected_edges(rng, n, extra):
    """Distinct undirected edges [u, v] (u < v) of a connected graph on 0..n-1: a random tree plus `extra` edges."""
    perm = list(range(n))
    rng.shuffle(perm)
    seen = set()
    for i in range(1, n):
        a, b = perm[i], perm[rng.randrange(i)]
        seen.add((min(a, b), max(a, b)))
    extra = min(extra, n * (n - 1) // 2 - len(seen))
    target = len(seen) + extra
    while len(seen) < target:
        a, b = sorted(rng.sample(range(n), 2))
        seen.add((a, b))
    edges = [list(e) for e in sorted(seen)]
    rng.shuffle(edges)
    return edges


def gen(rng, size):
    n = max(1, size)
    hi = rng.choice([5, 1000])
    edges = [[u, v, rng.randint(1, hi)] for u, v in _connected_edges(rng, n, rng.randint(0, 2 * n))]
    return {"n": n, "edges": edges}
