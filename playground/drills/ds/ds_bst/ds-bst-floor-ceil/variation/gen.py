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
    hi = rng.choice([size + 5, 3 * size + 10, 10**6])
    root, keys = _bst(rng, size, -hi, hi)
    kmin, kmax = (min(keys), max(keys)) if keys else (0, 0)
    queries = []
    for _ in range(max(1, size)):
        r = rng.random()
        if keys and r < 0.4:
            queries.append(rng.choice(keys))                    # present key
        elif keys and r < 0.5:
            queries.append(kmin - rng.randint(1, 5))       # below everything
        elif keys and r < 0.6:
            queries.append(kmax + rng.randint(1, 5))       # above everything
        else:
            queries.append(rng.randint(-hi - 5, hi + 5))
    return {"root": to_tree_list(root), "queries": queries}
