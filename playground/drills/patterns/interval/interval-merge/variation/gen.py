def gen(rng, size):
    span = rng.choice([30, 1000, 10**6])
    pts = sorted(rng.sample(range(span + 1), min(span + 1, 2 * size)))
    intervals = [[pts[i], pts[i + 1]] for i in range(0, len(pts) - 1, 2)]
    a = rng.randint(0, span)
    b = min(span, a + rng.randint(0, span // rng.choice([1, 4, 50])))
    return {"intervals": intervals, "new_interval": [a, b]}
