def check(inp, got, expected):
    grid, start, goal = inp["grid"], inp["start"], inp["goal"]
    if not isinstance(got, list):
        return "expected a list of [r, c] cells"
    if expected == []:
        return True if got == [] else "the goal is unreachable, so the answer is []"
    if len(got) != len(expected):
        return f"a shortest path has {len(expected)} cells, got {len(got)}"
    R, C = len(grid), len(grid[0])
    for cell in got:
        if not (isinstance(cell, list) and len(cell) == 2 and all(type(x) is int for x in cell)):
            return "every cell must be a pair [r, c] of integers"
        if not (0 <= cell[0] < R and 0 <= cell[1] < C) or grid[cell[0]][cell[1]] != 0:
            return f"cell {cell} is outside the grid or a wall"
    if got[0] != start or got[-1] != goal:
        return "the path must start at start and end at goal"
    for a, b in zip(got, got[1:]):
        if abs(a[0] - b[0]) + abs(a[1] - b[1]) != 1:
            return f"cells {a} and {b} are not 4-neighbours"
    return True
