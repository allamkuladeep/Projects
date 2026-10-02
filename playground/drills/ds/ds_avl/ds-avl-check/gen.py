from core.structures import TreeNode, to_tree_list


def _h(n):
    return n.height if n is not None else 0


def _fix(n):
    n.height = 1 + max(_h(n.left), _h(n.right))


def _rot_right(y):
    x = y.left
    y.left, x.right = x.right, y
    _fix(y)
    _fix(x)
    return x


def _rot_left(x):
    y = x.right
    x.right, y.left = y.left, x
    _fix(x)
    _fix(y)
    return y


def _avl_insert(n, k):
    if n is None:
        t = TreeNode(k)
        t.height = 1
        return t
    if k < n.val:
        n.left = _avl_insert(n.left, k)
    elif k > n.val:
        n.right = _avl_insert(n.right, k)
    else:
        return n
    _fix(n)
    b = _h(n.left) - _h(n.right)
    if b > 1:
        if _h(n.left.left) < _h(n.left.right):
            n.left = _rot_left(n.left)
        return _rot_right(n)
    if b < -1:
        if _h(n.right.right) < _h(n.right.left):
            n.right = _rot_right(n.right)
        return _rot_left(n)
    return n


def _bst_insert(root, k):
    node = TreeNode(k)
    if root is None:
        return node
    cur = root
    while True:
        if k < cur.val:
            if cur.left is None:
                cur.left = node
                return root
            cur = cur.left
        else:
            if cur.right is None:
                cur.right = node
                return root
            cur = cur.right


def _nodes(root):
    out, st = [], [root]
    while st:
        n = st.pop()
        if n is not None:
            out.append(n)
            st.append(n.right)
            st.append(n.left)
    return out


def gen(rng, size):
    hi = rng.choice([size + 5, 10**6])
    keys = rng.sample(range(-hi, hi + 1), size)
    kind = rng.choice(("avl", "avl", "avl", "plain_bst", "chain_tail", "bad_value", "swap"))
    root = None
    if kind == "plain_bst":
        if size <= 300 and rng.random() < 0.3:
            keys.sort()
        for k in keys:
            root = _bst_insert(root, k)
        return {"root": to_tree_list(root)}
    for k in keys:
        root = _avl_insert(root, k)
    if root is None or size < 2:
        return {"root": to_tree_list(root)}
    nodes = _nodes(root)
    if kind == "chain_tail":
        cur = root
        while cur.right is not None:        # rightmost node, then hang two larger keys below it
            cur = cur.right
        cur.right = TreeNode(cur.val + 1)
        cur.right.right = TreeNode(cur.val + 2)
    elif kind == "bad_value":
        rng.choice(nodes).val = rng.randint(-hi, hi)
    elif kind == "swap":
        a, b = rng.sample(nodes, 2)
        a.val, b.val = b.val, a.val
    return {"root": to_tree_list(root)}
