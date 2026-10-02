def gen(rng, size):
    n = max(2, size)
    m = min(n * (n - 1) // 2, rng.randint(0, 3 * n))
    seen = set()
    while len(seen) < m:
        a, b = sorted(rng.sample(range(n), 2))
        seen.add((a, b))
    edges = [list(e) for e in sorted(seen)]
    rng.shuffle(edges)
    probs = [round(rng.uniform(0, 1), 2) for _ in edges]
    start, end = rng.sample(range(n), 2)
    return {"n": n, "edges": edges, "succ_prob": probs, "start": start, "end": end}
