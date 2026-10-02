from typing import List, Optional
from core.structures import ListNode, TreeNode


def calculate_minimum_hp(dungeon: List[List[int]]) -> int:
    R, C = len(dungeon), len(dungeon[0])
    INF = float("inf")
    below = [INF] * (C + 1)          # need[] of the row below; column C is a sentinel
    below[C - 1] = 1                 # leaving through the exit cell needs health 1
    for r in range(R - 1, -1, -1):
        row = [INF] * (C + 1)
        for c in range(C - 1, -1, -1):
            # TODO: best = min(below[c], row[c + 1]); row[c] = max(1, best - dungeon[r][c])
            raise NotImplementedError("TODO: health needed when entering (r, c)")
        below = row
    return int(below[0])
