def _scc_edges(rng, n):
    """Directed edges with planted strongly connected groups joined by DAG edges, plus noise."""
    k = rng.randint(1, n)
    group = [rng.randrange(k) for _ in range(n)]
    members = [[] for _ in range(k)]
    for v in range(n):
        members[group[v]].append(v)
    rank = list(range(k))
    rng.shuffle(rank)
    seen = set()
    for mem in members:
        if len(mem) >= 2 and rng.random() < 0.8:
            rng.shuffle(mem)
            for i in range(len(mem)):
                seen.add((mem[i], mem[(i + 1) % len(mem)]))
    for _ in range(rng.randint(0, n)):
        u, v = rng.randrange(n), rng.randrange(n)
        if rank[group[u]] < rank[group[v]]:
            seen.add((u, v))
    for _ in range(rng.randint(0, 2)):
        seen.add((rng.randrange(n), rng.randrange(n)))
    edges = [list(e) for e in sorted(seen)]
    rng.shuffle(edges)
    return edges


def gen(rng, size):
    n = max(1, size)
    return {"n": n, "edges": _scc_edges(rng, n)}
