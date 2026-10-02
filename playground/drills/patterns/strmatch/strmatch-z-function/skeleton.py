from typing import List, Optional
from core.structures import ListNode, TreeNode
def z_function(s: str) -> List[int]:
    n = len(s)
    z = [0] * n
    l = r = 0
    for i in range(1, n):
        if i < r:
            # TODO: start from what the box proves: z[i] = min(r - i, z[i - l])
            pass
        # TODO: extend z[i] while s[z[i]] == s[i + z[i]], then move the box if i + z[i] > r
        raise NotImplementedError("TODO: extend z[i] and update the box [l, r)")
    return z
