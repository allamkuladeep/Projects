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


def gen(rng, size):
    hi = rng.choice([size + 5, 10**6])
    root, keys = _bst(rng, size, -hi, hi)
    r = rng.random()
    if keys and r < 0.5:
        a, b = rng.choice(keys), rng.choice(keys)       # endpoints on existing keys
    elif r < 0.6:
        a = b = rng.randint(-hi - 5, hi + 5)
    else:
        a, b = rng.randint(-hi - 5, hi + 5), rng.randint(-hi - 5, hi + 5)
    lo, top = min(a, b), max(a, b)
    return {"root": to_tree_list(root), "lo": lo, "hi": top}
