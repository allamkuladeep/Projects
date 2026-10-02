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
    n = max(1, size)
    edges = [[u - 1, v - 1] for u, v in _tree_edges(rng, n)]
    mode = rng.randrange(4)
    have = {tuple(e) for e in edges}
    if mode >= 2 and n >= 3:
        while True:
            a, b = sorted(rng.sample(range(n), 2))
            if (a, b) not in have:
                break
        edges.append([a, b])
        if mode == 3:
            edges.pop(rng.randrange(len(edges) - 1))
        rng.shuffle(edges)
    elif mode == 1 and edges:
        edges.pop(rng.randrange(len(edges)))
    return {"n": n, "edges": edges}
