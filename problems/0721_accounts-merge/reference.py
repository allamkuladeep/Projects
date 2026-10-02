from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from collections import defaultdict
class Solution:
    def accountsMerge(self, accounts):
        par = list(range(len(accounts)))
        def find(x):
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        owner = {}
        for i, acc in enumerate(accounts):
            for e in acc[1:]:
                if e in owner: par[find(i)] = find(owner[e])
                else: owner[e] = i
        groups = defaultdict(set)
        for e, i in owner.items(): groups[find(i)].add(e)
        return [[accounts[r][0]] + sorted(es) for r, es in groups.items()]
