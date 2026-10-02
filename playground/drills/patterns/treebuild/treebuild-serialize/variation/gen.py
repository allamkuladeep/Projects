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


def _serialize(root):
    out, st = [], [root]
    while st:
        node = st.pop()
        if node is None:
            out.append("#")
            continue
        out.append(str(node.val))
        st.append(node.right)
        st.append(node.left)
    return ",".join(out)


def gen(rng, size):
    return {"data": _serialize(_rand_tree(rng, size, -1000, 1000))}
