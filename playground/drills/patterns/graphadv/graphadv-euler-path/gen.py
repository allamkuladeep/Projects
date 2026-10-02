def gen(rng, size):
    n = rng.randint(1, 300)
    m = max(1, size)
    cur = rng.randrange(n)
    edges = []
    for _ in range(m):
        nxt = rng.randrange(n)
        edges.append([cur, nxt])
        cur = nxt
    r = rng.random()
    if r < 0.2:
        edges[rng.randrange(m)][1] = rng.randrange(n)       # usually breaks the degrees
    elif r < 0.3 and n >= 4:
        a, b = rng.sample(range(n), 2)                      # add a separate 2-cycle: degrees stay balanced
        edges += [[a, b], [b, a]]
    rng.shuffle(edges)
    return {"n": n, "edges": edges[:2000]}
