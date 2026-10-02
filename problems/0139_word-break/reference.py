from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def wordBreak(self, s, wordDict):
        words = set(wordDict); L = max(map(len, wordDict)); dp = [True] + [False]*len(s)
        for i in range(1, len(s)+1):
            for j in range(max(0, i-L), i):
                if dp[j] and s[j:i] in words: dp[i] = True; break
        return dp[-1]
