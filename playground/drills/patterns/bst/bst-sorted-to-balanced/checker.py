def _decode(vals):
    """Level-order list -> (val, left, right) arrays (child index or -1), or a reason string."""
    if not vals:
        return [], [], []
    for v in vals:
        if not (v is None or type(v) is int):
            return "tree values must be integers or null"
    if vals[0] is None:
        return "root must not be null"
    val, left, right = [vals[0]], [-1], [-1]
    q, qi, i = [0], 0, 1
    while i < len(vals):
        if qi >= len(q):
            return "level-order list has entries after the last node"
        node = q[qi]
        qi += 1
        for side in (left, right):
            if i >= len(vals):
                break
            v = vals[i]
            i += 1
            if v is not None:
                val.append(v)
                left.append(-1)
                right.append(-1)
                side[node] = len(val) - 1
                q.append(len(val) - 1)
    return val, left, right


def check(inp, got, expected):
    nums = inp["nums"]
    if not isinstance(got, list):
        return "expected a tree (level-order list)"
    d = _decode(got)
    if isinstance(d, str):
        return d
    val, left, right = d
    if not val:
        return True if not nums else "returned an empty tree"
    order, st, cur = [], [], 0
    while st or cur != -1:
        while cur != -1:
            st.append(cur)
            cur = left[cur]
        cur = st.pop()
        order.append(val[cur])
        cur = right[cur]
    if order != nums:
        return "inorder of the returned tree is not nums (not a BST of exactly these values)"
    h = [0] * len(val)
    for node in range(len(val) - 1, -1, -1):        # children have larger indices than parents
        lh = h[left[node]] if left[node] != -1 else 0
        rh = h[right[node]] if right[node] != -1 else 0
        if abs(lh - rh) > 1:
            return f"not height-balanced at the node with value {val[node]}"
        h[node] = 1 + max(lh, rh)
    return True
