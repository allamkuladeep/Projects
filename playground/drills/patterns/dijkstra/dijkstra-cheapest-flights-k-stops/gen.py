def gen(rng, size):
    n = max(2, size)
    m = min(n * (n - 1), rng.randint(0, 5 * n), 300)
    seen = set()
    while len(seen) < m:
        u, v = rng.sample(range(n), 2)
        seen.add((u, v))
    flights = [[u, v, rng.randint(1, 1000)] for u, v in sorted(seen)]
    rng.shuffle(flights)
    src, dst = rng.sample(range(n), 2)
    return {"n": n, "flights": flights, "src": src, "dst": dst, "k": rng.randint(0, min(n - 1, 10))}
