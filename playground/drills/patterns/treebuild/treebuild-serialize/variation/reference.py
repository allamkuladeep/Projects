from typing import List, Optional
from core.structures import ListNode, TreeNode
def deserialize(data: str) -> Optional[TreeNode]:
    tokens = iter(data.split(","))

    def build() -> Optional[TreeNode]:
        tok = next(tokens)
        if tok == "#":
            return None
        node = TreeNode(int(tok))
        node.left = build()
        node.right = build()
        return node

    return build()
