from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from collections import Counter
class Solution:
    def topKFrequent(self, nums, k):
        cnt = Counter(nums); buckets = [[] for _ in range(len(nums)+1)]
        for x, c in cnt.items(): buckets[c].append(x)
        out = []
        for c in range(len(buckets)-1, 0, -1):
            out.extend(buckets[c])
            if len(out) >= k: return out[:k]
        return out
