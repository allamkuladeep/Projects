from collections import deque

from core.structures import TreeNode, to_tree_list


def _bst(rng, n, lo, hi):
    """Root of a BST with n distinct keys from [lo, hi], inserted in random (sometimes sorted) order."""
    keys = rng.sample(range(lo, hi + 1), n)
    if n <= 300 and rng.random() < 0.15:
        keys.sort(reverse=rng.random() < 0.5)       # skewed chain
    root = None
    for k in keys:
        node = TreeNode(k)
        if root is None:
            root = node
            continue
        cur = root
        while True:
            if k < cur.val:
                if cur.left is None:
                    cur.left = node
                    break
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = node
                    break
                cur = cur.right
    return root, keys


def _nodes_with_parent(root):
    """[(node, parent, side_of_root)] in BFS order; side_of_root is 'left'/'right'/None for the root."""
    out, q = [], deque([(root, None, None)])
    while q:
        node, parent, side = q.popleft()
        out.append((node, parent, side))
        for child, s in ((node.left, "left"), (node.right, "right")):
            if child is not None:
                q.append((child, node, side if parent is not None else s))
    return out


def gen(rng, size):
    hi = rng.choice([size + 5, 10**6])
    root, keys = _bst(rng, size, -hi, hi)
    if size >= 2 and rng.random() < 0.55:
        info = _nodes_with_parent(root)
        kind = rng.choice(("swap", "nudge", "dup_parent", "cross_root"))
        if kind == "swap":
            a, b = rng.sample(range(len(info)), 2)
            info[a][0].val, info[b][0].val = info[b][0].val, info[a][0].val
        elif kind == "nudge":
            rng.choice(info)[0].val = rng.randint(-hi, hi)
        elif kind == "dup_parent":
            node, parent, _ = rng.choice(info[1:])
            node.val = parent.val
        else:
            # a node deep in one root subtree takes a value on the wrong side of the root
            side = rng.choice(("left", "right"))
            cands = [x for x in info[1:] if x[2] == side] or info[1:]
            node, _, s = rng.choice(cands)
            d = rng.randint(0, 3)
            node.val = root.val + d if s == "left" else root.val - d
    return {"root": to_tree_list(root)}
