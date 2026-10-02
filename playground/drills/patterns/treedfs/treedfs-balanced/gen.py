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


from core.structures import to_tree


def gen(rng, size):
    mode = rng.randrange(3)
    if mode == 0:
        return {"root": to_tree_list(_rand_tree(rng, size, -100, 100))}
    vals = [rng.randint(-100, 100) for _ in range(size)]
    if mode == 1 or size == 0:
        return {"root": vals}             # complete tree: always balanced
    root = to_tree(vals)
    node = root
    while node.left is not None or node.right is not None:
        node = node.left if (node.right is None or (node.left is not None and rng.random() < 0.5)) else node.right
    node.left = TreeNode(rng.randint(-100, 100))
    node.left.right = TreeNode(rng.randint(-100, 100))
    return {"root": to_tree_list(root)}
