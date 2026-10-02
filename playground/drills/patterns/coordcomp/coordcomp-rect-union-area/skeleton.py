from typing import List, Optional
from core.structures import ListNode, TreeNode
def union_area(rects: List[List[int]]) -> int:
    if not rects:
        return 0
    xs = sorted({v for r in rects for v in (r[0], r[2])})
    ys = sorted({v for r in rects for v in (r[1], r[3])})
    xi = {x: i for i, x in enumerate(xs)}
    yi = {y: j for j, y in enumerate(ys)}
    W, H = len(xs), len(ys)
    diff = [[0] * (H + 1) for _ in range(W + 1)]
    for x1, y1, x2, y2 in rects:
        a, b, c, d = xi[x1], yi[y1], xi[x2], yi[y2]
        # TODO: 2-D difference corners -- +1 at (a, b), -1 at (c, b) and (a, d), +1 at (c, d)
        pass
    area = 0
    for i in range(W):                  # 2-D prefix sum turns diff into cover counts
        row, prev = diff[i], diff[i - 1] if i else None
        for j in range(H):
            v = row[j]
            if i:
                v += prev[j]
            if j:
                v += row[j - 1]
            if i and j:
                v -= prev[j - 1]
            row[j] = v
            if v > 0 and i < W - 1 and j < H - 1:
                area += (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j])
    return area
