def gen(rng, size):
    B = max(rng.choice([3, 10, 10**4]), int(size ** 0.5) + 2)
    seen = set()
    pts = []
    if size >= 4 and rng.random() < 0.6:
        x0, y0 = rng.randint(-B // 2, B // 2), rng.randint(-B // 2, B // 2)
        dx, dy = rng.randint(-3, 3), rng.randint(-3, 3)
        if dx == 0 and dy == 0:
            dx = 1
        for t in range(rng.randint(2, size // 2 + 1)):
            p = (x0 + t * dx, y0 + t * dy)
            if abs(p[0]) <= B and abs(p[1]) <= B and p not in seen:
                seen.add(p)
                pts.append(list(p))
    while len(pts) < size:
        p = (rng.randint(-B, B), rng.randint(-B, B))
        if p not in seen:
            seen.add(p)
            pts.append(list(p))
    rng.shuffle(pts)
    return {"points": pts}
