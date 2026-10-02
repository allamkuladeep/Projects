from typing import List, Optional
from core.structures import ListNode, TreeNode


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    candidates.sort()
    res, path = [], []

    def backtrack(start, remaining):
        if remaining == 0:
            res.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break                       # sorted: every later candidate is too big as well
            # TODO: choose candidates[i], recurse allowing it again (same i), then unchoose
            raise NotImplementedError("TODO: choose / explore with reuse / unchoose")

    backtrack(0, target)
    return res
