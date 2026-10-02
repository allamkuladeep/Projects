def gen(rng, size):
    rows = size
    cols = rng.randint(max(1, size // 2), size)
    p = rng.choice([0.0, 0.05, 0.2])
    grid = [[1 if rng.random() < p else 0 for _ in range(cols)] for _ in range(rows)]
    if rng.random() < 0.7:
        grid[0][0] = 0
        grid[-1][-1] = 0
    return {"grid": grid}
