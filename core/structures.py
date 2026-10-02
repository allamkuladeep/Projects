"""LeetCode-style data structures plus (de)serialisers used by the test runner.

Your solution files can `from core.structures import ListNode, TreeNode, Node`.
Inputs in tests.json are plain JSON; the runner converts them using the
`arg_types` / `return_type` declared in each problem's meta.json:

    "list"   -> ListNode chain            [1,2,3]          <-> 1->2->3
    "tree"   -> TreeNode (level order)     [1,null,2,3]     <-> LeetCode format
    "graph"  -> Node adjacency list        [[2,4],[1,3],[2,4],[1,3]]  (1-indexed, like LC 133)
    anything else is passed through unchanged.
"""
from collections import deque
from typing import Optional, List


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode({to_list(self)})"


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({to_tree_list(self)})"


class Node:
    """Undirected graph node (LC 133 Clone Graph)."""
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


# ----- linked list -----------------------------------------------------------
def to_linked(values: Optional[List]) -> Optional[ListNode]:
    dummy = cur = ListNode()
    for v in values or []:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(head: Optional[ListNode], limit=10_000) -> List:
    out = []
    while head is not None and len(out) < limit:
        out.append(head.val)
        head = head.next
    return out


# ----- binary tree -----------------------------------------------------------
def to_tree(values: Optional[List]) -> Optional[TreeNode]:
    if not values:
        return None
    it = iter(values)
    root = TreeNode(next(it))
    q = deque([root])
    for v in it:
        node = q[0]
        if node.left is None and not getattr(node, "_l", False):
            node._l = True
            if v is not None:
                node.left = TreeNode(v)
                q.append(node.left)
            continue
        node._r = True
        if v is not None:
            node.right = TreeNode(v)
            q.append(node.right)
        q.popleft()
    for n in _iter_nodes(root):
        for a in ("_l", "_r"):
            if hasattr(n, a):
                delattr(n, a)
    return root


def _iter_nodes(root):
    st = [root]
    while st:
        n = st.pop()
        if n:
            yield n
            st.extend([n.left, n.right])


def to_tree_list(root: Optional[TreeNode]) -> List:
    if root is None:
        return []
    out, q = [], deque([root])
    while q:
        n = q.popleft()
        if n is None:
            out.append(None)
            continue
        out.append(n.val)
        q.append(n.left)
        q.append(n.right)
    while out and out[-1] is None:
        out.pop()
    return out


# ----- graph -----------------------------------------------------------------
def to_graph(adj: Optional[List[List[int]]]) -> Optional[Node]:
    if not adj:
        return None
    nodes = [Node(i + 1) for i in range(len(adj))]
    for i, nbrs in enumerate(adj):
        nodes[i].neighbors = [nodes[j - 1] for j in nbrs]
    return nodes[0]


def graph_to_adj(node: Optional[Node]) -> List[List[int]]:
    if node is None:
        return []
    seen = {}
    q = deque([node])
    seen[node.val] = node
    while q:
        n = q.popleft()
        for m in n.neighbors:
            if m.val not in seen:
                seen[m.val] = m
                q.append(m)
    return [sorted(m.val for m in seen[k].neighbors) for k in sorted(seen)]


# ----- playground additions (existing converters above are unchanged) ---------
def to_linked_cycle(value) -> Optional[ListNode]:
    """{"values": [...], "pos": int} -> chain whose tail links to node `pos` (LeetCode convention; -1 = no cycle)."""
    values = list(value.get("values") or [])
    pos = value.get("pos", -1)
    nodes = [ListNode(v) for v in values]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if nodes and isinstance(pos, int) and not isinstance(pos, bool) and 0 <= pos < len(nodes):
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


SAFE_CAP = 1_000_000
_MISSING = object()


def to_list_safe(head, cap=SAFE_CAP):
    """Values of the chain. Returns {"__invalid_structure__": reason} on a revisited node or > cap nodes."""
    out, seen = [], set()
    while head is not None:
        if id(head) in seen:
            return {"__invalid_structure__": "list has a cycle"}
        if len(out) >= cap:
            return {"__invalid_structure__": f"list over {cap} nodes"}
        val = getattr(head, "val", _MISSING)
        nxt = getattr(head, "next", _MISSING)
        if val is _MISSING or nxt is _MISSING:
            return {"__invalid_structure__": f"non-node object in list: {type(head).__name__}"}
        seen.add(id(head))
        out.append(val)
        head = nxt
    return out


def to_tree_list_safe(root, cap=SAFE_CAP):
    """LeetCode level order like to_tree_list, but each non-None node may be enqueued once.
    A node reached twice -> {"__invalid_structure__": "tree has a cycle or shared node"};
    more than cap nodes -> {"__invalid_structure__": f"tree over {cap} nodes"}."""
    if root is None:
        return []
    out, q, seen, count = [], deque([root]), {id(root)}, 1
    while q:
        n = q.popleft()
        if n is None:
            out.append(None)
            continue
        val = getattr(n, "val", _MISSING)
        left = getattr(n, "left", _MISSING)
        right = getattr(n, "right", _MISSING)
        if val is _MISSING or left is _MISSING or right is _MISSING:
            return {"__invalid_structure__": f"non-node object in tree: {type(n).__name__}"}
        out.append(val)
        for c in (left, right):
            if c is not None:
                if id(c) in seen:
                    return {"__invalid_structure__": "tree has a cycle or shared node"}
                count += 1
                if count > cap:
                    return {"__invalid_structure__": f"tree over {cap} nodes"}
                seen.add(id(c))
            q.append(c)
    while out and out[-1] is None:
        out.pop()
    return out


CONVERT_IN = {"list": to_linked, "tree": to_tree, "graph": to_graph, "cycle_list": to_linked_cycle}
CONVERT_OUT = {"list": to_list, "tree": to_tree_list, "graph": graph_to_adj}
