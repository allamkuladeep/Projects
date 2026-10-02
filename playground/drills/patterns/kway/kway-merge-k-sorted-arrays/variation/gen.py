def gen(rng, size):
    n = max(1, size)
    step = rng.choice([0, 2, 1000])
    m = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            base = max(m[i - 1][j] if i else -10**6, m[i][j - 1] if j else -10**6)
            m[i][j] = base + rng.randint(0, step)
    return {"matrix": m, "k": rng.randint(1, n * n)}
