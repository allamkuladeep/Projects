def gen(rng, size):
    n = size
    shape = rng.random()
    label = list(range(n))
    rng.shuffle(label)
    edges = []
    for v in range(1, n):
        if shape < 0.15:
            p = v - 1
        elif shape < 0.3:
            p = 0
        else:
            p = int(rng.random() * v)
        a, b = label[v], label[p]
        edges.append([a, b] if rng.random() < 0.5 else [b, a])
    rng.shuffle(edges)
    return {"n": n, "edges": edges}
