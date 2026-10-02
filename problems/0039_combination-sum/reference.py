from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

class Solution:
    def combinationSum(self, candidates, target):
        candidates.sort(); out = []; cur = []
        def bt(i, rem):
            if rem == 0: out.append(cur[:]); return
            for j in range(i, len(candidates)):
                if candidates[j] > rem: break
                cur.append(candidates[j]); bt(j, rem - candidates[j]); cur.pop()
        bt(0, target); return out
