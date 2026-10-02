from typing import List, Optional
from core.structures import ListNode, TreeNode
def majority_k(nums: List[int], k: int) -> List[int]:
    cnt = {}
    for x in nums:
        if x in cnt:
            cnt[x] += 1
        elif len(cnt) < k - 1:
            cnt[x] = 1
        else:
            for key in list(cnt):
                cnt[key] -= 1
                if cnt[key] == 0:
                    del cnt[key]
    freq = dict.fromkeys(cnt, 0)
    for x in nums:
        if x in freq:
            freq[x] += 1
    limit = len(nums) // k
    return [c for c, f in freq.items() if f > limit]
