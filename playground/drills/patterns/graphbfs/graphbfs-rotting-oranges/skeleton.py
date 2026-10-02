from typing import List, Optional
from core.structures import ListNode, TreeNode
from collections import deque


def oranges_rotting(grid: List[List[int]]) -> int:
    R, C = len(grid), len(grid[0])
    q = deque()
    fresh = 0
    for r in range(R):
        for c in range(C):
            if grid[r][c] == 2:
                q.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1
    minutes = 0
    while q and fresh:
        minutes += 1
        for _ in range(len(q)):
            r, c = q.popleft()
            # TODO: rot every fresh neighbour (grid -> 2, fresh -= 1) and enqueue it
            raise NotImplementedError("TODO: spread to the 4 neighbours")
    return minutes if fresh == 0 else -1
