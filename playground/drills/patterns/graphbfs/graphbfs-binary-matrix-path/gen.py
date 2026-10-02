def gen(rng, size):
    n = rng.randint(1, max(1, size))
    p = rng.uniform(0.05, 0.45)
    grid = [[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(n)]
    if rng.random() < 0.85:
        grid[0][0] = grid[n - 1][n - 1] = 0
    return {"grid": grid}
