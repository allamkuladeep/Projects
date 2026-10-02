def gen(rng, size):
    spread = rng.choice([5, 100, 10**6])
    rects = []
    for _ in range(size):
        x1 = rng.randint(0, spread - 1)
        y1 = rng.randint(0, spread - 1)
        x2 = rng.randint(x1 + 1, min(spread, x1 + max(1, spread // rng.choice([1, 3, 10]))))
        y2 = rng.randint(y1 + 1, min(spread, y1 + max(1, spread // rng.choice([1, 3, 10]))))
        rects.append([x1, y1, x2, y2])
    return {"rects": rects}
