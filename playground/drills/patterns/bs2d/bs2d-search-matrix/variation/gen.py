def _stair(rng, m, n, step):
    base = rng.randint(-10**6, 10**6)
    inc = iter(rng.choices(range(0, step + 1), k=m * n))
    a = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            up = a[i - 1][j] if i else base
            left = a[i][j - 1] if j else base
            a[i][j] = max(up, left) + next(inc)
    return a


def gen(rng, size):
    cells = max(1, size)
    m = rng.randint(1, cells)
    n = max(1, cells // m)
    a = _stair(rng, m, n, rng.choice([1, 3, 20]))
    if rng.random() < 0.5:
        target = a[rng.randrange(m)][rng.randrange(n)]
    else:
        target = rng.randint(a[0][0] - 3, a[-1][-1] + 3)
    return {"matrix": a, "target": target}
