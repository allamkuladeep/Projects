from typing import List, Optional
from core.structures import ListNode, TreeNode


def min_path_sum(grid: List[List[int]]) -> int:
    cols = len(grid[0])
    row = [0] * cols
    row[0] = grid[0][0]
    for c in range(1, cols):
        row[c] = row[c - 1] + grid[0][c]
    for r in range(1, len(grid)):
        g = grid[r]
        row[0] += g[0]
        for c in range(1, cols):
            a, b = row[c], row[c - 1]
            row[c] = (a if a < b else b) + g[c]
    return row[-1]
