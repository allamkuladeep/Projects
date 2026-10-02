from typing import List, Optional
from core.structures import ListNode, TreeNode
def array_rank_transform(arr: List[int]) -> List[int]:
    rank = {v: i + 1 for i, v in enumerate(sorted(set(arr)))}
    return [rank[x] for x in arr]
