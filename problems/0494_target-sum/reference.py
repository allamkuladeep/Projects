from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def findTargetSumWays(self, nums, target):
        S = sum(nums)
        if (S + target) % 2 or abs(target) > S: return 0
        P = (S + target)//2; dp = [0]*(P+1); dp[0] = 1
        for x in nums:
            for a in range(P, x-1, -1): dp[a] += dp[a-x]
        return dp[P]
