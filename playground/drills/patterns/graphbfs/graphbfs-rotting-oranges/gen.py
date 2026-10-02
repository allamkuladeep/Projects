def gen(rng, size):
    R, C = rng.randint(1, max(1, size)), rng.randint(1, max(1, size))
    p_empty = rng.choice([0.0, 0.05, 0.2])
    p_rot = rng.choice([0.01, 0.05, 0.2])
    grid = []
    for _ in range(R):
        row = []
        for _ in range(C):
            x = rng.random()
            row.append(0 if x < p_empty else (2 if x < p_empty + p_rot else 1))
        grid.append(row)
    return {"grid": grid}
