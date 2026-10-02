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
    n = max(1, int(size ** 0.5))
    a = _stair(rng, n, n, rng.choice([0, 1, 3, 1000]))
    k = rng.choice([1, n * n, rng.randint(1, n * n)])
    return {"matrix": a, "k": k}
