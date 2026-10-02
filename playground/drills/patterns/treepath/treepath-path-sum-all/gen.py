from core.structures import TreeNode, to_tree_list


def _rand_tree(rng, n, lo, hi, unique=False):
    """Random binary tree with n nodes, values in [lo, hi] (distinct if unique), as a TreeNode root."""
    if n == 0:
        return None
    if unique:
        vals = rng.sample(range(lo, hi + 1), n)
    else:
        vals = [rng.randint(lo, hi) for _ in range(n)]
    nodes = [TreeNode(v) for v in vals]
    slots = [(nodes[0], 0), (nodes[0], 1)]
    deep = rng.random() < 0.15
    for node in nodes[1:]:
        k = len(slots) - 1 if deep and rng.random() < 0.7 else rng.randrange(len(slots))
        slots[k], slots[-1] = slots[-1], slots[k]
        parent, side = slots.pop()
        if side == 0:
            parent.left = node
        else:
            parent.right = node
        slots.append((node, 0))
        slots.append((node, 1))
    return nodes[0]


def gen(rng, size):
    root = _rand_tree(rng, size, -5, 5)
    if root is not None and rng.random() < 0.7:
        total, node = 0, root
        while node is not None:
            total += node.val
            kids = [c for c in (node.left, node.right) if c is not None]
            node = rng.choice(kids) if kids else None
        target = total
    else:
        target = rng.randint(-20, 20)
    return {"root": to_tree_list(root), "target": max(-100, min(100, target))}
