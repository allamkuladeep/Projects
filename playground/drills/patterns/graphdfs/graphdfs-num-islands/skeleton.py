from typing import List, Optional
from core.structures import ListNode, TreeNode
def num_islands(grid: List[List[str]]) -> int:
    R, C = len(grid), len(grid[0])
    count = 0
    for r in range(R):
        for c in range(C):
            if grid[r][c] != "1":
                continue
            count += 1
            grid[r][c] = "0"            # mark visited when pushed
            stack = [(r, c)]
            while stack:
                i, j = stack.pop()
                # TODO: push every in-bounds land neighbour, marking it visited
                raise NotImplementedError("TODO: expand (i, j) to its 4 neighbours")
    return count
