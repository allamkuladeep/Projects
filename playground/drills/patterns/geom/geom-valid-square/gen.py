def gen(rng, size):
    B = max(2, size)
    kind = rng.choice(["square", "square", "rhombus", "rect", "perturb", "random", "same"])
    x, y = rng.randint(-B, B), rng.randint(-B, B)
    u, v = rng.randint(-B, B), rng.randint(-B, B)
    if u == 0 and v == 0:
        u = 1
    if kind == "square" or kind == "perturb":
        pts = [[x, y], [x + u, y + v], [x + u - v, y + v + u], [x - v, y + u]]
        if kind == "perturb":
            pts[rng.randint(0, 3)][rng.randint(0, 1)] += rng.choice([-1, 1])
    elif kind == "rhombus":
        pts = [[x, y], [x + 2, y + 1], [x + 4, y], [x + 2, y - 1]]
    elif kind == "rect":
        pts = [[x, y], [x + 2, y], [x + 2, y + 1], [x, y + 1]]
    elif kind == "same":
        pts = [[x, y]] * 2 + [[x + 1, y]] * 2
    else:
        pts = [[rng.randint(-B, B), rng.randint(-B, B)] for _ in range(4)]
    pts = [[max(-10**4, min(10**4, a)), max(-10**4, min(10**4, b))] for a, b in pts]
    rng.shuffle(pts)
    return {"p1": pts[0], "p2": pts[1], "p3": pts[2], "p4": pts[3]}
