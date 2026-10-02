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


def _rand_bst(rng, n, lo, hi):
    """Random-shaped BST with n distinct values in [lo, hi]."""
    root = _rand_tree(rng, n, 0, 0)
    vals = sorted(rng.sample(range(lo, hi + 1), n))
    st, cur, i = [], root, 0
    while st or cur is not None:
        while cur is not None:
            st.append(cur)
            cur = cur.left
        cur = st.pop()
        cur.val = vals[i]
        i += 1
        cur = cur.right
    return root


def gen(rng, size):
    n = max(2, size)
    root = _rand_bst(rng, n, -10**5, 10**5)
    nodes, st = [], [root]
    while st:
        x = st.pop()
        if x is not None:
            nodes.append(x)
            st.append(x.left)
            st.append(x.right)
    if rng.random() < 0.3:
        nodes.sort(key=lambda x: x.val)
        i = rng.randrange(n - 1)
        a, b = nodes[i], nodes[i + 1]          # adjacent in inorder
    else:
        a, b = rng.sample(nodes, 2)
    a.val, b.val = b.val, a.val
    return {"root": to_tree_list(root)}
