from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_path_sum(grid: List[List[int]]) -> int:
    cols = len(grid[0])
    row = [0] * cols
    row[0] = grid[0][0]
    for c in range(1, cols):
        row[c] = row[c - 1] + grid[0][c]       # first row: only from the left
    for r in range(1, len(grid)):
        row[0] += grid[r][0]                   # first column: only from above
        for c in range(1, cols):
            # TODO: row[c] (from above) vs row[c-1] (from the left), plus grid[r][c]
            raise NotImplementedError("TODO: fill row[c] for cell (r, c)")
    return row[-1]
