from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from collections import Counter
class Solution:
    def leastInterval(self, tasks, n):
        cnt = Counter(tasks); f = max(cnt.values()); m = sum(1 for v in cnt.values() if v == f)
        return max(len(tasks), (f-1)*(n+1) + m)
