from typing import List, Optional
from core.structures import ListNode, TreeNode
def array_rank_transform(arr: List[int]) -> List[int]:
    rank = {}
    for v in sorted(set(arr)):
        # TODO: give v the next rank (1 for the smallest distinct value, then 2, 3, ...)
        rank[v] = 0
    return [rank[x] for x in arr]
