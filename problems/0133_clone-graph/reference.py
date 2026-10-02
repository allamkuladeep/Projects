from typing import List, Optional
from core.structures import ListNode, TreeNode, Node

from core.structures import Node
class Solution:
    def cloneGraph(self, node):
        if not node: return None
        m = {node: Node(node.val)}; st = [node]
        while st:
            n = st.pop()
            for nb in n.neighbors:
                if nb not in m: m[nb] = Node(nb.val); st.append(nb)
                m[n].neighbors.append(m[nb])
        return m[node]
