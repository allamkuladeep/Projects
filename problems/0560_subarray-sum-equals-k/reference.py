from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from collections import defaultdict
class Solution:
    def subarraySum(self, nums, k):
        cnt = defaultdict(int); cnt[0] = 1
        s = ans = 0
        for x in nums:
            s += x
            ans += cnt[s-k]
            cnt[s] += 1
        return ans
