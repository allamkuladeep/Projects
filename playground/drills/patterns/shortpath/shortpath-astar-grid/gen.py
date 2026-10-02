def gen(rng, size):
    R, C = rng.randint(1, max(1, size)), rng.randint(1, max(1, size))
    p = rng.uniform(0.0, 0.4)
    grid = [[1 if rng.random() < p else 0 for _ in range(C)] for _ in range(R)]
    start = [rng.randrange(R), rng.randrange(C)]
    goal = [rng.randrange(R), rng.randrange(C)]
    grid[start[0]][start[1]] = 0
    grid[goal[0]][goal[1]] = 0
    return {"grid": grid, "start": start, "goal": goal}
