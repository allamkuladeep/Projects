from typing import List, Optional
from core.structures import ListNode, TreeNode


MOD = 1_000_000_007


def unique_paths_with_obstacles(grid: List[List[int]]) -> int:
    cols = len(grid[0])
    ways = [0] * cols
    ways[0] = 1
    for g in grid:
        for c in range(cols):
            if g[c]:
                ways[c] = 0
            elif c:
                ways[c] = (ways[c] + ways[c - 1]) % MOD
    return ways[-1]
