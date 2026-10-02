def _tree_edges(rng, n):
    """Edges [u, v] (u < v, nodes 1..n) of a random tree, shuffled."""
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    edges = []
    for i in range(1, n):
        a, b = perm[i], perm[rng.randrange(i)]
        edges.append([min(a, b), max(a, b)])
    rng.shuffle(edges)
    return edges


def gen(rng, size):
    n = max(3, size)
    edges = _tree_edges(rng, n)
    have = {tuple(e) for e in edges}
    while True:
        a, b = sorted(rng.sample(range(1, n + 1), 2))
        if (a, b) not in have:
            break
    edges.insert(rng.randrange(n), [a, b])
    return {"edges": edges}
