def gen(rng, size):
    n = max(1, size)
    span = rng.choice([50, 10**4])
    pts = set()
    while len(pts) < n:
        pts.add((rng.randint(-span, span), rng.randint(-span, span)))
    points = [list(p) for p in sorted(pts)]
    rng.shuffle(points)
    return {"points": points}
