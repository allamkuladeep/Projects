def _rand_parent(rng, n):
    """Parent array of a random rooted tree on 0..n-1 (root has parent -1)."""
    chain = rng.random() < 0.3
    p0 = [-1] + [(i - 1 if chain and rng.random() < 0.9 else rng.randrange(i)) for i in range(1, n)]
    perm = list(range(n))
    rng.shuffle(perm)
    parent = [0] * n
    for i in range(n):
        parent[perm[i]] = -1 if p0[i] == -1 else perm[p0[i]]
    return parent


def gen(rng, size):
    n = max(1, size)
    parent = _rand_parent(rng, n)
    queries = [[rng.randrange(n), rng.randint(0, n)] for _ in range(n)]
    return {"parent": parent, "queries": queries}
