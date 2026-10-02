def gen(rng, size):
    n = max(1, size)
    m = min(n * (n - 1), rng.randint(0, 4 * n))
    seen = set()
    while len(seen) < m:
        u, v = rng.sample(range(1, n + 1), 2)
        seen.add((u, v))
    times = [[u, v, rng.randint(0, 100)] for u, v in sorted(seen)]
    rng.shuffle(times)
    return {"times": times, "n": n, "k": rng.randint(1, n)}
