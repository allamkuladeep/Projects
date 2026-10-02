# Problem bank: Graphs, Heap, Backtracking, Dynamic Programming, Math/Bits, Design
P = []

P.append(dict(id=200, entry="numIslands", params="grid: List[List[str]]", ret="int",
statement="""`grid` holds `'1'` (land) and `'0'` (water). Return the number of islands (4-directionally connected land).

**Example**
```
[["1","1","0","0","0"],["1","1","0","0","0"],["0","0","1","0","0"],["0","0","0","1","1"]] -> 3
```""",
hints=["For each unvisited land cell, run DFS/BFS to sink the whole island; count starts.", "Follow-ups: count island *sizes*, or Union-Find for a streaming version."],
complexity="O(mn)",
ref="""class Solution:
    def numIslands(self, grid):
        m, n = len(grid), len(grid[0]); cnt = 0
        def sink(i, j):
            st = [(i, j)]; grid[i][j] = '0'
            while st:
                x, y = st.pop()
                for a, b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                    if 0 <= a < m and 0 <= b < n and grid[a][b] == '1':
                        grid[a][b] = '0'; st.append((a, b))
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1': cnt += 1; sink(i, j)
        return cnt
""",
tests=[dict(input=dict(grid=[["1","1","1","1","0"],["1","1","0","1","0"],["1","1","0","0","0"],["0","0","0","0","0"]]),output=1),
       dict(input=dict(grid=[["1","1","0","0","0"],["1","1","0","0","0"],["0","0","1","0","0"],["0","0","0","1","1"]]),output=3),
       dict(input=dict(grid=[["0"]]),output=0),dict(input=dict(grid=[["1","0","1"],["0","1","0"],["1","0","1"]]),output=5,hidden=True)]))

P.append(dict(id=994, entry="orangesRotting", params="grid: List[List[int]]", ret="int",
statement="""Cells: 0 empty, 1 fresh orange, 2 rotten. Every minute, rotten oranges rot their 4 neighbours. Return the minutes until no fresh orange remains, or -1 if impossible.

**Example**
```
[[2,1,1],[1,1,0],[0,1,1]] -> 4
[[2,1,1],[0,1,1],[1,0,1]] -> -1
[[0,2]] -> 0
```""",
hints=["Multi-source BFS: enqueue all rotten cells at t=0; count fresh; the answer is the last level reached."],
complexity="O(mn)",
ref="""from collections import deque
class Solution:
    def orangesRotting(self, grid):
        m, n = len(grid), len(grid[0]); q = deque(); fresh = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2: q.append((i, j))
                elif grid[i][j] == 1: fresh += 1
        t = 0
        while q and fresh:
            for _ in range(len(q)):
                x, y = q.popleft()
                for a, b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                    if 0 <= a < m and 0 <= b < n and grid[a][b] == 1:
                        grid[a][b] = 2; fresh -= 1; q.append((a, b))
            t += 1
        return -1 if fresh else t
""",
tests=[dict(input=dict(grid=[[2,1,1],[1,1,0],[0,1,1]]),output=4),dict(input=dict(grid=[[2,1,1],[0,1,1],[1,0,1]]),output=-1),
       dict(input=dict(grid=[[0,2]]),output=0),dict(input=dict(grid=[[1]]),output=-1,hidden=True),dict(input=dict(grid=[[2,2],[1,1],[0,0],[2,0]]),output=1,hidden=True)]))

P.append(dict(id=133, entry="cloneGraph", params="node: Optional[Node]", ret="Optional[Node]", arg_types=dict(node="graph"), return_type="graph",
statement="""Return a deep copy of a connected undirected graph given a reference to one node. Each `Node` has `val` and `neighbors`. Encoding: adjacency list, 1-indexed (`[[2,4],[1,3],[2,4],[1,3]]`).

Use `from core.structures import Node`.""",
hints=["Hash map original -> clone; BFS/DFS; when visiting, create clones for neighbours before linking."],
complexity="O(V+E)",
ref="""from core.structures import Node
class Solution:
    def cloneGraph(self, node):
        if not node: return None
        m = {node: Node(node.val)}; st = [node]
        while st:
            n = st.pop()
            for nb in n.neighbors:
                if nb not in m: m[nb] = Node(nb.val); st.append(nb)
                m[n].neighbors.append(m[nb])
        return m[node]
""",
tests=[dict(input=dict(node=[[2,4],[1,3],[2,4],[1,3]]),output=[[2,4],[1,3],[2,4],[1,3]]),dict(input=dict(node=[[]]),output=[[]]),
       dict(input=dict(node=[]),output=[]),dict(input=dict(node=[[2],[1,3],[2]]),output=[[2],[1,3],[2]],hidden=True)]))

P.append(dict(id=207, entry="canFinish", params="numCourses: int, prerequisites: List[List[int]]", ret="bool",
statement="""There are `numCourses` courses labelled 0..n-1 and prerequisite pairs `[a, b]` meaning "take b before a". Return whether it is possible to finish all courses (i.e. the graph is acyclic).

**Example**
```
numCourses=2, prerequisites=[[1,0]] -> True
numCourses=2, prerequisites=[[1,0],[0,1]] -> False
```
*Microsoft (2026): "topological sort variations". Apple 6-mo 62.5% (Course Schedule II at 75%).*""",
hints=["Kahn's algorithm: indegree array + queue of zero-indegree nodes; finished == numCourses iff no cycle.", "Or DFS with 3 colours (white/grey/black); a grey neighbour = cycle."],
complexity="O(V+E)",
ref="""from collections import deque
class Solution:
    def canFinish(self, numCourses, prerequisites):
        adj = [[] for _ in range(numCourses)]; indeg = [0]*numCourses
        for a, b in prerequisites: adj[b].append(a); indeg[a] += 1
        q = deque(i for i in range(numCourses) if indeg[i] == 0); done = 0
        while q:
            u = q.popleft(); done += 1
            for v in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0: q.append(v)
        return done == numCourses
""",
tests=[dict(input=dict(numCourses=2,prerequisites=[[1,0]]),output=True),dict(input=dict(numCourses=2,prerequisites=[[1,0],[0,1]]),output=False),
       dict(input=dict(numCourses=1,prerequisites=[]),output=True),dict(input=dict(numCourses=4,prerequisites=[[1,0],[2,1],[3,2],[1,3]]),output=False,hidden=True),
       dict(input=dict(numCourses=5,prerequisites=[[1,0],[2,0],[3,1],[3,2],[4,3]]),output=True,hidden=True)]))

P.append(dict(id=210, entry="findOrder", params="numCourses: int, prerequisites: List[List[int]]", ret="List[int]",
statement="""Same setup as Course Schedule; return **any** valid order to take all courses, or `[]` if impossible.

**Example**
```
numCourses=4, prerequisites=[[1,0],[2,0],[3,1],[3,2]] -> [0,1,2,3] or [0,2,1,3]
```
The checker validates any topological order.""",
hints=["Kahn's algorithm; the pop order is the answer."],
complexity="O(V+E)",
ref="""from collections import deque
class Solution:
    def findOrder(self, numCourses, prerequisites):
        adj = [[] for _ in range(numCourses)]; indeg = [0]*numCourses
        for a, b in prerequisites: adj[b].append(a); indeg[a] += 1
        q = deque(i for i in range(numCourses) if indeg[i] == 0); out = []
        while q:
            u = q.popleft(); out.append(u)
            for v in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0: q.append(v)
        return out if len(out) == numCourses else []
""",
wrapper="""def _wrap(fn):
    def inner(self, numCourses, prerequisites):
        order = fn(self, numCourses, prerequisites)
        if not order: return []
        pos = {c: i for i, c in enumerate(order)}
        if len(order) != numCourses or set(order) != set(range(numCourses)): return "INVALID: not a permutation"
        for a, b in prerequisites:
            if pos[b] > pos[a]: return f"INVALID: {b} must come before {a}"
        return "VALID_ORDER"
    return inner
Solution.findOrder = _wrap(Solution.findOrder)
""",
tests=[dict(input=dict(numCourses=4,prerequisites=[[1,0],[2,0],[3,1],[3,2]]),output="VALID_ORDER"),dict(input=dict(numCourses=2,prerequisites=[[1,0],[0,1]]),output=[]),
       dict(input=dict(numCourses=1,prerequisites=[]),output="VALID_ORDER"),dict(input=dict(numCourses=3,prerequisites=[[0,1],[0,2],[1,2]]),output="VALID_ORDER",hidden=True)]))

P.append(dict(id=127, entry="ladderLength", params="beginWord: str, endWord: str, wordList: List[str]", ret="int",
statement="""Transform `beginWord` into `endWord` one letter at a time, where every intermediate word must be in `wordList`. Return the number of words in the shortest sequence (including both ends), or 0.

**Example**
```
"hit" -> "cog", ["hot","dot","dog","lot","log","cog"] -> 5   (hit-hot-dot-dog-cog)
"hit" -> "cog", ["hot","dot","dog","lot","log"] -> 0
```""",
hints=["BFS over words; generate neighbours by substituting each position with a-z and checking the set (remove visited from the set).", "Bidirectional BFS is the follow-up."],
complexity="O(N * L * 26)",
ref="""from collections import deque
class Solution:
    def ladderLength(self, beginWord, endWord, wordList):
        words = set(wordList)
        if endWord not in words: return 0
        q = deque([(beginWord, 1)])
        while q:
            w, d = q.popleft()
            if w == endWord: return d
            for i in range(len(w)):
                for c in 'abcdefghijklmnopqrstuvwxyz':
                    nw = w[:i] + c + w[i+1:]
                    if nw in words: words.remove(nw); q.append((nw, d+1))
        return 0
""",
tests=[dict(input=dict(beginWord="hit",endWord="cog",wordList=["hot","dot","dog","lot","log","cog"]),output=5),
       dict(input=dict(beginWord="hit",endWord="cog",wordList=["hot","dot","dog","lot","log"]),output=0),
       dict(input=dict(beginWord="a",endWord="c",wordList=["a","b","c"]),output=2,hidden=True)]))

P.append(dict(id=721, entry="accountsMerge", params="accounts: List[List[str]]", ret="List[List[str]]", compare="unordered",
statement="""Each account is `[name, email1, email2, ...]`. Two accounts belong to the same person if they share an email (names may repeat for different people). Merge accounts; return each as `[name, sorted emails...]` in any order.

**Example**
```
[["John","johnsmith@mail.com","john_newyork@mail.com"],["John","johnsmith@mail.com","john00@mail.com"],["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]]
-> [["John","john00@mail.com","john_newyork@mail.com","johnsmith@mail.com"],["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]]
```""",
hints=["Union-Find over account indices keyed by email (email -> first account index seen). Then group emails by root."],
complexity="O(N log N) for sorting emails",
ref="""from collections import defaultdict
class Solution:
    def accountsMerge(self, accounts):
        par = list(range(len(accounts)))
        def find(x):
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        owner = {}
        for i, acc in enumerate(accounts):
            for e in acc[1:]:
                if e in owner: par[find(i)] = find(owner[e])
                else: owner[e] = i
        groups = defaultdict(set)
        for e, i in owner.items(): groups[find(i)].add(e)
        return [[accounts[r][0]] + sorted(es) for r, es in groups.items()]
""",
tests=[dict(input=dict(accounts=[["John","johnsmith@mail.com","john_newyork@mail.com"],["John","johnsmith@mail.com","john00@mail.com"],["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]]),
            output=[["John","john00@mail.com","john_newyork@mail.com","johnsmith@mail.com"],["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]]),
       dict(input=dict(accounts=[["A","a@x.com"],["B","b@x.com"],["A","a@x.com","c@x.com"]]),output=[["A","a@x.com","c@x.com"],["B","b@x.com"]],hidden=True)]))

P.append(dict(id=787, entry="findCheapestPrice", params="n: int, flights: List[List[int]], src: int, dst: int, k: int", ret="int",
statement="""`flights[i] = [from, to, price]`. Return the cheapest price from `src` to `dst` using **at most k stops** (k+1 edges), or -1.

**Example**
```
n=4, flights=[[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src=0, dst=3, k=1 -> 700
n=3, flights=[[0,1,100],[1,2,100],[0,2,500]], src=0, dst=2, k=1 -> 200
n=3, flights=[[0,1,100],[1,2,100],[0,2,500]], src=0, dst=2, k=0 -> 500
```""",
hints=["Bellman-Ford limited to k+1 rounds using a copy of the distance array each round.", "Plain Dijkstra fails because a cheaper path may use too many stops; Dijkstra on (node, stops) state also works."],
complexity="O(k * E)",
ref="""class Solution:
    def findCheapestPrice(self, n, flights, src, dst, k):
        INF = float('inf'); dist = [INF]*n; dist[src] = 0
        for _ in range(k+1):
            nd = dist[:]
            for u, v, w in flights:
                if dist[u] + w < nd[v]: nd[v] = dist[u] + w
            dist = nd
        return -1 if dist[dst] == INF else dist[dst]
""",
tests=[dict(input=dict(n=4,flights=[[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]],src=0,dst=3,k=1),output=700),
       dict(input=dict(n=3,flights=[[0,1,100],[1,2,100],[0,2,500]],src=0,dst=2,k=1),output=200),
       dict(input=dict(n=3,flights=[[0,1,100],[1,2,100],[0,2,500]],src=0,dst=2,k=0),output=500),
       dict(input=dict(n=2,flights=[[0,1,5]],src=1,dst=0,k=1),output=-1,hidden=True)]))

P.append(dict(id=1631, entry="minimumEffortPath", params="heights: List[List[int]]", ret="int",
statement="""Move 4-directionally from the top-left to the bottom-right of `heights`. A route's effort is the **maximum** absolute height difference between consecutive cells. Return the minimum possible effort.

**Example**
```
[[1,2,2],[3,8,2],[5,3,5]] -> 2
[[1,2,3],[3,8,4],[5,3,5]] -> 1
```
*Microsoft (2026): "shortest path in a weighted grid with constraints".*""",
hints=["Dijkstra where the path cost is max(edge) instead of sum.", "Alternative: binary search the answer + BFS feasibility."],
complexity="O(mn log(mn))",
ref="""import heapq
class Solution:
    def minimumEffortPath(self, heights):
        m, n = len(heights), len(heights[0]); INF = float('inf')
        dist = [[INF]*n for _ in range(m)]; dist[0][0] = 0; h = [(0, 0, 0)]
        while h:
            d, x, y = heapq.heappop(h)
            if (x, y) == (m-1, n-1): return d
            if d > dist[x][y]: continue
            for a, b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if 0 <= a < m and 0 <= b < n:
                    nd = max(d, abs(heights[a][b]-heights[x][y]))
                    if nd < dist[a][b]: dist[a][b] = nd; heapq.heappush(h, (nd, a, b))
        return 0
""",
tests=[dict(input=dict(heights=[[1,2,2],[3,8,2],[5,3,5]]),output=2),dict(input=dict(heights=[[1,2,3],[3,8,4],[5,3,5]]),output=1),
       dict(input=dict(heights=[[1,2,1,1,1],[1,2,1,2,1],[1,2,1,2,1],[1,2,1,2,1],[1,1,1,2,1]]),output=0),dict(input=dict(heights=[[3]]),output=0,hidden=True)]))

P.append(dict(id=269, entry="alienOrder", params="words: List[str]", ret="str",
statement="""`words` is sorted lexicographically in an unknown alphabet. Return a string of the unique letters in a valid order (any valid order accepted), or `""` if the ordering is inconsistent (cycle, or a prefix appearing after its extension).

**Example**
```
["wrt","wrf","er","ett","rftt"] -> "wertf"
["z","x"] -> "zx"
["z","x","z"] -> ""
["abc","ab"] -> ""
```""",
hints=["Compare adjacent words; the first differing letters give an edge. Then Kahn's algorithm over all letters that appear."],
complexity="O(total letters)",
ref="""from collections import deque
class Solution:
    def alienOrder(self, words):
        adj = {c: set() for w in words for c in w}; indeg = {c: 0 for c in adj}
        for a, b in zip(words, words[1:]):
            for x, y in zip(a, b):
                if x != y:
                    if y not in adj[x]: adj[x].add(y); indeg[y] += 1
                    break
            else:
                if len(a) > len(b): return ""
        q = deque(c for c in indeg if indeg[c] == 0); out = []
        while q:
            c = q.popleft(); out.append(c)
            for d in adj[c]:
                indeg[d] -= 1
                if indeg[d] == 0: q.append(d)
        return ''.join(out) if len(out) == len(adj) else ""
""",
wrapper="""def _wrap(fn):
    def inner(self, words):
        res = fn(self, words)
        if res == "": return ""
        letters = {c for w in words for c in w}
        if set(res) != letters or len(res) != len(letters): return "INVALID"
        pos = {c: i for i, c in enumerate(res)}
        for a, b in zip(words, words[1:]):
            for x, y in zip(a, b):
                if x != y:
                    if pos[x] > pos[y]: return "INVALID"
                    break
        return "VALID_ORDER"
    return inner
Solution.alienOrder = _wrap(Solution.alienOrder)
""",
tests=[dict(input=dict(words=["wrt","wrf","er","ett","rftt"]),output="VALID_ORDER"),dict(input=dict(words=["z","x"]),output="VALID_ORDER"),
       dict(input=dict(words=["z","x","z"]),output=""),dict(input=dict(words=["abc","ab"]),output="",hidden=True),dict(input=dict(words=["ab","adc"]),output="VALID_ORDER",hidden=True)]))

# ---------------- Heap ----------------
P.append(dict(id=295, entry="MedianFinder", kind="class",
statement="""Design `MedianFinder` with `addNum(num)` and `findMedian()` over a growing stream of integers.

**Example**
```
addNum(1); addNum(2); findMedian() -> 1.5; addNum(3); findMedian() -> 2.0
```
*Google (2026, round 2) asked a twist: an infinite stream, return any value between the nearest powers of two of the median in O(1) space (bucket by power-of-two ranges).*""",
hints=["Max-heap for the lower half, min-heap for the upper half; keep sizes balanced (lower has n//2 or n//2+1)."],
complexity="O(log n) add, O(1) median",
template="""class MedianFinder:
    def __init__(self):
        pass

    def addNum(self, num: int) -> None:
        pass

    def findMedian(self) -> float:
        pass
""",
ref="""import heapq
class MedianFinder:
    def __init__(self): self.lo = []; self.hi = []   # lo is a max-heap via negation
    def addNum(self, num):
        heapq.heappush(self.lo, -num)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        if len(self.hi) > len(self.lo): heapq.heappush(self.lo, -heapq.heappop(self.hi))
    def findMedian(self):
        if len(self.lo) > len(self.hi): return float(-self.lo[0])
        return (-self.lo[0] + self.hi[0]) / 2
""",
tests=[dict(input=dict(ops=["MedianFinder","addNum","addNum","findMedian","addNum","findMedian"],args=[[],[1],[2],[],[3],[]]),output=[None,None,None,1.5,None,2.0]),
       dict(input=dict(ops=["MedianFinder","addNum","findMedian","addNum","findMedian","addNum","findMedian"],args=[[],[-1],[],[-2],[],[-3],[]]),output=[None,None,-1.0,None,-1.5,None,-2.0],hidden=True)]))

P.append(dict(id=973, entry="kClosest", params="points: List[List[int]], k: int", ret="List[List[int]]", compare="unordered",
statement="""Return the `k` points closest to the origin (Euclidean distance; answer is unique up to order).

**Example**
```
points=[[1,3],[-2,2]], k=1 -> [[-2,2]]
points=[[3,3],[5,-1],[-2,4]], k=2 -> [[3,3],[-2,4]]
```""",
hints=["Max-heap of size k keyed by -(x^2+y^2); or quickselect for average O(n)."],
complexity="O(n log k)",
ref="""import heapq
class Solution:
    def kClosest(self, points, k):
        return [p for _, p in heapq.nsmallest(k, ((x*x+y*y, [x, y]) for x, y in points))]
""",
tests=[dict(input=dict(points=[[1,3],[-2,2]],k=1),output=[[-2,2]]),dict(input=dict(points=[[3,3],[5,-1],[-2,4]],k=2),output=[[3,3],[-2,4]]),
       dict(input=dict(points=[[0,1],[1,0]],k=2),output=[[0,1],[1,0]],hidden=True)]))

# ---------------- Backtracking ----------------
P.append(dict(id=78, entry="subsets", params="nums: List[int]", ret="List[List[int]]", compare="unordered_deep",
statement="""Return all subsets (the power set) of an array of unique integers, in any order.

**Example**
```
[1,2,3] -> [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
```""",
hints=["Backtrack with a start index: for i in range(start, n): choose, recurse(i+1), unchoose.", "Or iterate bitmasks 0..2^n-1."],
complexity="O(n * 2^n)",
ref="""class Solution:
    def subsets(self, nums):
        out = []; cur = []
        def bt(i):
            out.append(cur[:])
            for j in range(i, len(nums)):
                cur.append(nums[j]); bt(j+1); cur.pop()
        bt(0); return out
""",
tests=[dict(input=dict(nums=[1,2,3]),output=[[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]),dict(input=dict(nums=[0]),output=[[],[0]]),
       dict(input=dict(nums=[1,2]),output=[[],[1],[2],[1,2]],hidden=True)]))

P.append(dict(id=46, entry="permute", params="nums: List[int]", ret="List[List[int]]", compare="unordered",
statement="""Return all permutations of an array of distinct integers, in any order.

**Example**
```
[1,2,3] -> [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
```""",
hints=["Backtrack with a used[] array, or swap-in-place at position i."],
complexity="O(n * n!)",
ref="""class Solution:
    def permute(self, nums):
        out = []
        def bt(i):
            if i == len(nums): out.append(nums[:]); return
            for j in range(i, len(nums)):
                nums[i], nums[j] = nums[j], nums[i]; bt(i+1); nums[i], nums[j] = nums[j], nums[i]
        bt(0); return out
""",
tests=[dict(input=dict(nums=[1,2,3]),output=[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]),dict(input=dict(nums=[0,1]),output=[[0,1],[1,0]]),dict(input=dict(nums=[1]),output=[[1]],hidden=True)]))

P.append(dict(id=39, entry="combinationSum", params="candidates: List[int], target: int", ret="List[List[int]]", compare="unordered_deep",
statement="""Return all unique combinations of `candidates` (distinct positive ints, unlimited reuse) that sum to `target`. Any order.

**Example**
```
candidates=[2,3,6,7], target=7 -> [[2,2,3],[7]]
candidates=[2,3,5], target=8 -> [[2,2,2,2],[2,3,3],[3,5]]
```""",
hints=["Backtrack with start index (allow re-picking index i); prune when remaining < candidate (sort first)."],
complexity="Exponential; O(target/min) depth",
ref="""class Solution:
    def combinationSum(self, candidates, target):
        candidates.sort(); out = []; cur = []
        def bt(i, rem):
            if rem == 0: out.append(cur[:]); return
            for j in range(i, len(candidates)):
                if candidates[j] > rem: break
                cur.append(candidates[j]); bt(j, rem - candidates[j]); cur.pop()
        bt(0, target); return out
""",
tests=[dict(input=dict(candidates=[2,3,6,7],target=7),output=[[2,2,3],[7]]),dict(input=dict(candidates=[2,3,5],target=8),output=[[2,2,2,2],[2,3,3],[3,5]]),
       dict(input=dict(candidates=[2],target=1),output=[]),dict(input=dict(candidates=[1],target=2),output=[[1,1]],hidden=True)]))

P.append(dict(id=22, entry="generateParenthesis", params="n: int", ret="List[str]", compare="unordered",
statement="""Return all combinations of `n` pairs of well-formed parentheses.

**Example**
```
3 -> ["((()))","(()())","(())()","()(())","()()()"]
1 -> ["()"]
```""",
hints=["Backtrack with counts open/close: add '(' if open < n; add ')' if close < open."],
complexity="Catalan(n)",
ref="""class Solution:
    def generateParenthesis(self, n):
        out = []
        def bt(s, o, c):
            if len(s) == 2*n: out.append(s); return
            if o < n: bt(s+'(', o+1, c)
            if c < o: bt(s+')', o, c+1)
        bt('', 0, 0); return out
""",
tests=[dict(input=dict(n=3),output=["((()))","(()())","(())()","()(())","()()()"]),dict(input=dict(n=1),output=["()"]),dict(input=dict(n=2),output=["(())","()()"],hidden=True)]))

P.append(dict(id=17, entry="letterCombinations", params="digits: str", ret="List[str]", compare="unordered",
statement="""Given digits 2-9, return all letter combinations the number could represent on a phone keypad. Any order; empty input -> `[]`.

**Example**
```
"23" -> ["ad","ae","af","bd","be","bf","cd","ce","cf"]
```""",
hints=["Backtrack digit by digit; or iterative cartesian product."],
complexity="O(4^n * n)",
ref="""class Solution:
    def letterCombinations(self, digits):
        if not digits: return []
        m = {'2':'abc','3':'def','4':'ghi','5':'jkl','6':'mno','7':'pqrs','8':'tuv','9':'wxyz'}
        out = ['']
        for d in digits: out = [p + c for p in out for c in m[d]]
        return out
""",
tests=[dict(input=dict(digits="23"),output=["ad","ae","af","bd","be","bf","cd","ce","cf"]),dict(input=dict(digits=""),output=[]),dict(input=dict(digits="2"),output=["a","b","c"]),
       dict(input=dict(digits="79"),output=[a+b for a in "pqrs" for b in "wxyz"],hidden=True)]))

P.append(dict(id=79, entry="exist", params="board: List[List[str]], word: str", ret="bool",
statement="""Return whether `word` can be formed by a path of 4-directionally adjacent cells in `board`, each cell used at most once.

**Example**
```
board=[["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word="ABCCED" -> True
same board, word="ABCB" -> False
```""",
hints=["DFS from every cell matching word[0]; mark visited by temporarily overwriting the cell; restore on backtrack."],
complexity="O(mn * 3^L)",
ref="""class Solution:
    def exist(self, board, word):
        m, n = len(board), len(board[0])
        def dfs(i, j, k):
            if k == len(word): return True
            if not (0 <= i < m and 0 <= j < n) or board[i][j] != word[k]: return False
            tmp, board[i][j] = board[i][j], '#'
            ok = dfs(i+1,j,k+1) or dfs(i-1,j,k+1) or dfs(i,j+1,k+1) or dfs(i,j-1,k+1)
            board[i][j] = tmp
            return ok
        return any(dfs(i, j, 0) for i in range(m) for j in range(n))
""",
tests=[dict(input=dict(board=[["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]],word="ABCCED"),output=True),
       dict(input=dict(board=[["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]],word="SEE"),output=True),
       dict(input=dict(board=[["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]],word="ABCB"),output=False),
       dict(input=dict(board=[["a"]],word="a"),output=True,hidden=True),dict(input=dict(board=[["a","a"]],word="aaa"),output=False,hidden=True)]))

P.append(dict(id=51, entry="solveNQueens", params="n: int", ret="List[List[str]]", compare="unordered",
statement="""Place `n` queens on an `n x n` board so none attack each other. Return all distinct boards as lists of strings (`'Q'` / `'.'`), any order.

**Example**
```
4 -> [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
1 -> [["Q"]]
```""",
hints=["Row by row; track used columns, diagonals (r-c) and anti-diagonals (r+c) in sets."],
complexity="O(n!)",
ref="""class Solution:
    def solveNQueens(self, n):
        out = []; cols = set(); d1 = set(); d2 = set(); pos = []
        def bt(r):
            if r == n:
                out.append(['.'*c + 'Q' + '.'*(n-c-1) for c in pos]); return
            for c in range(n):
                if c in cols or r-c in d1 or r+c in d2: continue
                cols.add(c); d1.add(r-c); d2.add(r+c); pos.append(c)
                bt(r+1)
                cols.remove(c); d1.remove(r-c); d2.remove(r+c); pos.pop()
        bt(0); return out
""",
tests=[dict(input=dict(n=4),output=[[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]),dict(input=dict(n=1),output=[["Q"]]),
       dict(input=dict(n=3),output=[],hidden=True)]))

# ---------------- Dynamic programming ----------------
P.append(dict(id=70, entry="climbStairs", params="n: int", ret="int",
statement="""You climb 1 or 2 steps at a time. How many distinct ways to reach step `n`?

**Example**
```
2 -> 2, 3 -> 3, 5 -> 8
```""",
hints=["ways(n) = ways(n-1) + ways(n-2); two rolling variables."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def climbStairs(self, n):
        a, b = 1, 1
        for _ in range(n): a, b = b, a + b
        return a
""",
tests=[dict(input=dict(n=2),output=2),dict(input=dict(n=3),output=3),dict(input=dict(n=1),output=1),dict(input=dict(n=45),output=1836311903,hidden=True)]))

P.append(dict(id=198, entry="rob", params="nums: List[int]", ret="int",
statement="""Houses in a row hold `nums[i]` money; you cannot rob two adjacent houses. Return the maximum you can rob.

**Example**
```
[1,2,3,1] -> 4
[2,7,9,3,1] -> 12
```""",
hints=["dp[i] = max(dp[i-1], dp[i-2] + nums[i]); rolling variables."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def rob(self, nums):
        prev = cur = 0
        for x in nums: prev, cur = cur, max(cur, prev + x)
        return cur
""",
tests=[dict(input=dict(nums=[1,2,3,1]),output=4),dict(input=dict(nums=[2,7,9,3,1]),output=12),dict(input=dict(nums=[5]),output=5),dict(input=dict(nums=[2,1,1,2]),output=4,hidden=True)]))

P.append(dict(id=213, entry="rob", params="nums: List[int]", ret="int",
statement="""Same as House Robber but the houses form a **circle** (first and last are adjacent). Return the maximum loot.

**Example**
```
[2,3,2] -> 3
[1,2,3,1] -> 4
[1,2,3] -> 3
```
*Apple (2026) asked the "stickler thief in a circular array" variant with modifications.*""",
hints=["Answer = max(rob(nums[:-1]), rob(nums[1:])); handle n == 1."],
complexity="O(n)",
ref="""class Solution:
    def rob(self, nums):
        def lin(a):
            p = c = 0
            for x in a: p, c = c, max(c, p + x)
            return c
        return nums[0] if len(nums) == 1 else max(lin(nums[1:]), lin(nums[:-1]))
""",
tests=[dict(input=dict(nums=[2,3,2]),output=3),dict(input=dict(nums=[1,2,3,1]),output=4),dict(input=dict(nums=[1,2,3]),output=3),
       dict(input=dict(nums=[1]),output=1,hidden=True),dict(input=dict(nums=[200,3,140,20,10]),output=340,hidden=True)]))

P.append(dict(id=322, entry="coinChange", params="coins: List[int], amount: int", ret="int",
statement="""Return the fewest coins (unlimited supply of each denomination) that sum to `amount`, or -1 if impossible.

**Example**
```
coins=[1,2,5], amount=11 -> 3
coins=[2], amount=3 -> -1
coins=[1], amount=0 -> 0
```""",
hints=["Unbounded knapsack: dp[a] = min(dp[a-c] + 1) over coins; dp[0] = 0."],
complexity="O(amount * coins)",
ref="""class Solution:
    def coinChange(self, coins, amount):
        INF = amount + 1; dp = [0] + [INF]*amount
        for a in range(1, amount+1):
            for c in coins:
                if c <= a and dp[a-c] + 1 < dp[a]: dp[a] = dp[a-c] + 1
        return -1 if dp[amount] == INF else dp[amount]
""",
tests=[dict(input=dict(coins=[1,2,5],amount=11),output=3),dict(input=dict(coins=[2],amount=3),output=-1),dict(input=dict(coins=[1],amount=0),output=0),
       dict(input=dict(coins=[186,419,83,408],amount=6249),output=20,hidden=True)]))

P.append(dict(id=416, entry="canPartition", params="nums: List[int]", ret="bool",
statement="""Return whether `nums` (positive ints) can be split into two subsets with equal sum.

**Example**
```
[1,5,11,5] -> True
[1,2,3,5] -> False
```
*Apple (2026) asked "double knapsack / maximum weight in two bags" - the same 0/1-knapsack DP with two capacities.*""",
hints=["Target = total/2 (total must be even). 0/1 knapsack over a boolean dp array iterated in reverse; or a bitset (`bits |= bits << x`)."],
complexity="O(n * sum)",
ref="""class Solution:
    def canPartition(self, nums):
        s = sum(nums)
        if s % 2: return False
        bits = 1
        for x in nums: bits |= bits << x
        return bool(bits >> (s//2) & 1)
""",
tests=[dict(input=dict(nums=[1,5,11,5]),output=True),dict(input=dict(nums=[1,2,3,5]),output=False),dict(input=dict(nums=[1,1]),output=True),
       dict(input=dict(nums=[100]),output=False,hidden=True),dict(input=dict(nums=[2,2,3,5]),output=False,hidden=True)]))

P.append(dict(id=300, entry="lengthOfLIS", params="nums: List[int]", ret="int",
statement="""Return the length of the longest strictly increasing subsequence.

**Example**
```
[10,9,2,5,3,7,101,18] -> 4
[0,1,0,3,2,3] -> 4
[7,7,7,7] -> 1
```
Aim for O(n log n).""",
hints=["Patience sorting: keep `tails`; for each x, bisect_left and replace (or append)."],
complexity="O(n log n)",
ref="""import bisect
class Solution:
    def lengthOfLIS(self, nums):
        tails = []
        for x in nums:
            i = bisect.bisect_left(tails, x)
            if i == len(tails): tails.append(x)
            else: tails[i] = x
        return len(tails)
""",
tests=[dict(input=dict(nums=[10,9,2,5,3,7,101,18]),output=4),dict(input=dict(nums=[0,1,0,3,2,3]),output=4),dict(input=dict(nums=[7,7,7,7]),output=1),
       dict(input=dict(nums=[4,10,4,3,8,9]),output=3,hidden=True)]))

P.append(dict(id=72, entry="minDistance", params="word1: str, word2: str", ret="int",
statement="""Return the minimum number of single-character insertions, deletions or replacements to turn `word1` into `word2`.

**Example**
```
"horse" -> "ros" : 3
"intention" -> "execution" : 5
```
*Apple 6-month frequency 62.5%.*""",
hints=["dp[i][j] over prefixes; if chars match take dp[i-1][j-1], else 1 + min(insert, delete, replace). One row is enough."],
complexity="O(mn) time, O(n) space",
ref="""class Solution:
    def minDistance(self, word1, word2):
        m, n = len(word1), len(word2); prev = list(range(n+1))
        for i in range(1, m+1):
            cur = [i] + [0]*n
            for j in range(1, n+1):
                cur[j] = prev[j-1] if word1[i-1] == word2[j-1] else 1 + min(prev[j-1], prev[j], cur[j-1])
            prev = cur
        return prev[n]
""",
tests=[dict(input=dict(word1="horse",word2="ros"),output=3),dict(input=dict(word1="intention",word2="execution"),output=5),
       dict(input=dict(word1="",word2="abc"),output=3),dict(input=dict(word1="abc",word2="abc"),output=0,hidden=True)]))

P.append(dict(id=1143, entry="longestCommonSubsequence", params="text1: str, text2: str", ret="int",
statement="""Return the length of the longest common subsequence of two strings (0 if none).

**Example**
```
"abcde","ace" -> 3
"abc","def" -> 0
```""",
hints=["dp[i][j] = dp[i-1][j-1]+1 if match else max(dp[i-1][j], dp[i][j-1])."],
complexity="O(mn)",
ref="""class Solution:
    def longestCommonSubsequence(self, text1, text2):
        n = len(text2); prev = [0]*(n+1)
        for a in text1:
            cur = [0]*(n+1)
            for j in range(1, n+1):
                cur[j] = prev[j-1]+1 if a == text2[j-1] else max(prev[j], cur[j-1])
            prev = cur
        return prev[n]
""",
tests=[dict(input=dict(text1="abcde",text2="ace"),output=3),dict(input=dict(text1="abc",text2="abc"),output=3),dict(input=dict(text1="abc",text2="def"),output=0),
       dict(input=dict(text1="bsbininm",text2="jmjkbkjkv"),output=1,hidden=True)]))

P.append(dict(id=62, entry="uniquePaths", params="m: int, n: int", ret="int",
statement="""A robot starts top-left of an `m x n` grid and moves only right or down. How many distinct paths reach the bottom-right?

**Example**
```
m=3, n=7 -> 28
m=3, n=2 -> 3
```""",
hints=["dp[r][c] = dp[r-1][c] + dp[r][c-1]; or the binomial C(m+n-2, m-1)."],
complexity="O(mn) or O(m+n)",
ref="""class Solution:
    def uniquePaths(self, m, n):
        row = [1]*n
        for _ in range(m-1):
            for j in range(1, n): row[j] += row[j-1]
        return row[-1]
""",
tests=[dict(input=dict(m=3,n=7),output=28),dict(input=dict(m=3,n=2),output=3),dict(input=dict(m=1,n=1),output=1),dict(input=dict(m=10,n=10),output=48620,hidden=True)]))

P.append(dict(id=139, entry="wordBreak", params="s: str, wordDict: List[str]", ret="bool",
statement="""Return whether `s` can be segmented into a space-separated sequence of dictionary words (words may be reused).

**Example**
```
s="leetcode", wordDict=["leet","code"] -> True
s="applepenapple", wordDict=["apple","pen"] -> True
s="catsandog", wordDict=["cats","dog","sand","and","cat"] -> False
```""",
hints=["dp[i] = any(dp[j] and s[j:i] in words); bound j by the max word length."],
complexity="O(n * maxLen)",
ref="""class Solution:
    def wordBreak(self, s, wordDict):
        words = set(wordDict); L = max(map(len, wordDict)); dp = [True] + [False]*len(s)
        for i in range(1, len(s)+1):
            for j in range(max(0, i-L), i):
                if dp[j] and s[j:i] in words: dp[i] = True; break
        return dp[-1]
""",
tests=[dict(input=dict(s="leetcode",wordDict=["leet","code"]),output=True),dict(input=dict(s="applepenapple",wordDict=["apple","pen"]),output=True),
       dict(input=dict(s="catsandog",wordDict=["cats","dog","sand","and","cat"]),output=False),dict(input=dict(s="aaaaaaa",wordDict=["aaaa","aaa"]),output=True,hidden=True)]))

P.append(dict(id=5, entry="longestPalindrome", params="s: str", ret="str",
statement="""Return the longest palindromic substring of `s`. If several, return any.

**Example**
```
"babad" -> "bab" or "aba"
"cbbd" -> "bb"
```""",
hints=["Expand around each center (2n-1 centers). O(n^2) time, O(1) space - fine for interviews; mention Manacher's as O(n)."],
complexity="O(n^2)",
ref="""class Solution:
    def longestPalindrome(self, s):
        best = (0, 0)
        for c in range(len(s)):
            for l, r in ((c, c), (c, c+1)):
                while l >= 0 and r < len(s) and s[l] == s[r]: l -= 1; r += 1
                if r - l - 1 > best[1] - best[0]: best = (l+1, r)
        return s[best[0]:best[1]]
""",
tests=[dict(input=dict(s="babad"),output=["bab","aba"],compare="any_of"),dict(input=dict(s="cbbd"),output="bb"),dict(input=dict(s="a"),output="a"),
       dict(input=dict(s="forgeeksskeegfor"),output="geeksskeeg",hidden=True),dict(input=dict(s="ac"),output=["a","c"],compare="any_of",hidden=True)]))

P.append(dict(id=494, entry="findTargetSumWays", params="nums: List[int], target: int", ret="int",
statement="""Assign `+` or `-` to every element of `nums` (non-negative ints). Return how many assignments make the expression equal `target`.

**Example**
```
nums=[1,1,1,1,1], target=3 -> 5
nums=[1], target=1 -> 1
```
*Microsoft (2026): "Target Sum variations".*""",
hints=["Let P = sum of positives; need P - (S - P) = target -> P = (S+target)/2 -> count subsets with that sum (0/1 knapsack counting).", "Or memoised recursion on (index, running sum)."],
complexity="O(n * sum)",
ref="""class Solution:
    def findTargetSumWays(self, nums, target):
        S = sum(nums)
        if (S + target) % 2 or abs(target) > S: return 0
        P = (S + target)//2; dp = [0]*(P+1); dp[0] = 1
        for x in nums:
            for a in range(P, x-1, -1): dp[a] += dp[a-x]
        return dp[P]
""",
tests=[dict(input=dict(nums=[1,1,1,1,1],target=3),output=5),dict(input=dict(nums=[1],target=1),output=1),dict(input=dict(nums=[1],target=2),output=0),
       dict(input=dict(nums=[0,0,0,0,0,0,0,0,1],target=1),output=256,hidden=True)]))

# ---------------- Math / bits ----------------
P.append(dict(id=7, entry="reverse", params="x: int", ret="int",
statement="""Reverse the digits of a signed 32-bit integer. If the result overflows `[-2^31, 2^31-1]`, return 0. Assume you cannot store 64-bit integers (i.e. check overflow before it happens).

**Example**
```
123 -> 321, -123 -> -321, 120 -> 21, 1534236469 -> 0
```""",
hints=["Pop digits with divmod on abs(x); before appending check rev > (INT_MAX - digit)//10."],
complexity="O(log x)",
ref="""class Solution:
    def reverse(self, x):
        sign = -1 if x < 0 else 1; x = abs(x); rev = 0; LIMIT = 2**31 - 1
        while x:
            x, d = divmod(x, 10)
            if rev > (LIMIT - d)//10: return 0
            rev = rev*10 + d
        rev *= sign
        return rev if -2**31 <= rev <= LIMIT else 0
""",
tests=[dict(input=dict(x=123),output=321),dict(input=dict(x=-123),output=-321),dict(input=dict(x=120),output=21),dict(input=dict(x=1534236469),output=0),
       dict(input=dict(x=-2147483648),output=0,hidden=True),dict(input=dict(x=0),output=0,hidden=True)]))

P.append(dict(id=50, entry="myPow", params="x: float, n: int", ret="float", compare="float",
statement="""Compute `x^n` (n may be negative) in O(log n).

**Example**
```
x=2.0, n=10 -> 1024.0
x=2.1, n=3 -> 9.261
x=2.0, n=-2 -> 0.25
```""",
hints=["Exponentiation by squaring; for negative n use 1/x and -n."],
complexity="O(log n)",
ref="""class Solution:
    def myPow(self, x, n):
        if n < 0: x, n = 1/x, -n
        r = 1.0
        while n:
            if n & 1: r *= x
            x *= x; n >>= 1
        return r
""",
tests=[dict(input=dict(x=2.0,n=10),output=1024.0),dict(input=dict(x=2.1,n=3),output=9.261),dict(input=dict(x=2.0,n=-2),output=0.25),
       dict(input=dict(x=1.0,n=2147483647),output=1.0,hidden=True),dict(input=dict(x=0.5,n=3),output=0.125,hidden=True)]))

P.append(dict(id=136, entry="singleNumber", params="nums: List[int]", ret="int",
statement="""Every element appears twice except one. Find it in O(n) time and O(1) extra space.

**Example**
```
[2,2,1] -> 1
[4,1,2,1,2] -> 4
```""",
hints=["XOR of all elements: pairs cancel."],
complexity="O(n) time, O(1) space",
ref="""from functools import reduce
from operator import xor
class Solution:
    def singleNumber(self, nums): return reduce(xor, nums)
""",
tests=[dict(input=dict(nums=[2,2,1]),output=1),dict(input=dict(nums=[4,1,2,1,2]),output=4),dict(input=dict(nums=[1]),output=1),dict(input=dict(nums=[-3,5,5]),output=-3,hidden=True)]))

P.append(dict(id=191, entry="hammingWeight", params="n: int", ret="int",
statement="""Return the number of 1 bits in the binary representation of a non-negative integer.

**Example**
```
11 -> 3, 128 -> 1, 2147483645 -> 30
```""",
hints=["n & (n-1) clears the lowest set bit; count iterations."],
complexity="O(number of set bits)",
ref="""class Solution:
    def hammingWeight(self, n):
        c = 0
        while n: n &= n-1; c += 1
        return c
""",
tests=[dict(input=dict(n=11),output=3),dict(input=dict(n=128),output=1),dict(input=dict(n=2147483645),output=30),dict(input=dict(n=0),output=0,hidden=True)]))

# ---------------- Design ----------------
P.append(dict(id=981, entry="TimeMap", kind="class",
statement="""Design a time-based key-value store: `set(key, value, timestamp)` (timestamps strictly increase per key) and `get(key, timestamp)` returning the value with the largest `timestamp_prev <= timestamp`, or `""`.

**Example**
```
set("foo","bar",1); get("foo",1)->"bar"; get("foo",3)->"bar"; set("foo","bar2",4); get("foo",4)->"bar2"; get("foo",5)->"bar2"
```
*Apple 6-mo 50%; Amazon (2026 intern loop) asked to build a custom time-keyed structure with eviction.*""",
hints=["dict key -> list of (timestamp, value) (already sorted since timestamps increase); bisect_right on timestamps for get."],
complexity="O(1) set, O(log n) get",
template="""class TimeMap:
    def __init__(self):
        pass

    def set(self, key: str, value: str, timestamp: int) -> None:
        pass

    def get(self, key: str, timestamp: int) -> str:
        pass
""",
ref="""import bisect
from collections import defaultdict
class TimeMap:
    def __init__(self): self.ts = defaultdict(list); self.vals = defaultdict(list)
    def set(self, key, value, timestamp):
        self.ts[key].append(timestamp); self.vals[key].append(value)
    def get(self, key, timestamp):
        i = bisect.bisect_right(self.ts[key], timestamp)
        return self.vals[key][i-1] if i else ""
""",
tests=[dict(input=dict(ops=["TimeMap","set","get","get","set","get","get"],args=[[],["foo","bar",1],["foo",1],["foo",3],["foo","bar2",4],["foo",4],["foo",5]]),output=[None,None,"bar","bar",None,"bar2","bar2"]),
       dict(input=dict(ops=["TimeMap","get","set","get"],args=[[],["x",5],["x","a",10],["x",9]]),output=[None,"",None,""],hidden=True)]))

P.append(dict(id=362, entry="HitCounter", kind="class",
statement="""Design a hit counter that counts hits in the **past 5 minutes (300 seconds)**: `hit(timestamp)` and `getHits(timestamp)` (timestamps in seconds, non-decreasing).

**Example**
```
hit(1); hit(2); hit(3); getHits(4) -> 3; hit(300); getHits(300) -> 4; getHits(301) -> 3
```
*Apple 6-month frequency 87.5%.* Follow-up: what if hits per second are huge? (bucket by second: two arrays of 300).""",
hints=["Deque of timestamps; pop from the left while <= timestamp - 300.", "Scalable version: times[300], hits[300] indexed by t % 300."],
complexity="O(1) amortised",
template="""class HitCounter:
    def __init__(self):
        pass

    def hit(self, timestamp: int) -> None:
        pass

    def getHits(self, timestamp: int) -> int:
        pass
""",
ref="""class HitCounter:
    def __init__(self): self.t = [0]*300; self.h = [0]*300
    def hit(self, timestamp):
        i = timestamp % 300
        if self.t[i] != timestamp: self.t[i] = timestamp; self.h[i] = 0
        self.h[i] += 1
    def getHits(self, timestamp):
        return sum(h for t, h in zip(self.t, self.h) if timestamp - t < 300)
""",
tests=[dict(input=dict(ops=["HitCounter","hit","hit","hit","getHits","hit","getHits","getHits"],args=[[],[1],[2],[3],[4],[300],[300],[301]]),output=[None,None,None,None,3,None,4,3]),
       dict(input=dict(ops=["HitCounter","hit","hit","getHits","getHits"],args=[[],[1],[1],[1],[301]]),output=[None,None,None,2,0],hidden=True)]))

P.append(dict(id=380, entry="RandomizedSet", kind="class",
statement="""Design a set with `insert(val) -> bool`, `remove(val) -> bool` and `getRandom()` (uniform over current elements), each **average O(1)**.

The harness checks insert/remove results and that `getRandom` returns a current member (it calls it as `getRandomCheck`).

*Apple 6-month frequency 75%.*""",
hints=["List for values + dict value -> index. Remove by swapping with the last element and popping."],
complexity="O(1) average",
template="""class RandomizedSet:
    def __init__(self):
        pass

    def insert(self, val: int) -> bool:
        pass

    def remove(self, val: int) -> bool:
        pass

    def getRandom(self) -> int:
        pass
""",
ref="""import random
class RandomizedSet:
    def __init__(self): self.a = []; self.pos = {}
    def insert(self, val):
        if val in self.pos: return False
        self.pos[val] = len(self.a); self.a.append(val); return True
    def remove(self, val):
        if val not in self.pos: return False
        i = self.pos[val]; last = self.a[-1]
        self.a[i] = last; self.pos[last] = i
        self.a.pop(); del self.pos[val]; return True
    def getRandom(self): return random.choice(self.a)
""",
wrapper="""def _check(self):
    members = set()
    # discover members via public behaviour: try re-inserting known candidates is impossible; so rely on 20 samples being valid ints
    vals = [self.getRandom() for _ in range(20)]
    return all(not self.insert(v) for v in set(vals))   # insert returns False iff v already present
RandomizedSet.getRandomCheck = _check
""",
tests=[dict(input=dict(ops=["RandomizedSet","insert","remove","insert","getRandomCheck","remove","insert","getRandomCheck"],args=[[],[1],[2],[2],[],[1],[2],[]]),output=[None,True,False,True,True,True,False,True]),
       dict(input=dict(ops=["RandomizedSet","insert","insert","insert","remove","getRandomCheck"],args=[[],[5],[6],[7],[6],[]]),output=[None,True,True,True,True,True],hidden=True)]))

P.append(dict(id=528, entry="pickIndex", kind="class",
statement="""`Solution(w)` receives positive weights. `pickIndex()` returns index `i` with probability `w[i] / sum(w)`.

The harness calls `pickIndex` 20,000 times (as `pickCheck`) and verifies the empirical distribution is within tolerance.

**Example**
```
w=[1,3] -> index 1 about 75% of the time
```
*Meta 6-month frequency 75%.*""",
hints=["Prefix sums + random.uniform(0, total) + bisect_left (or bisect_right on random.random()*total)."],
complexity="O(n) init, O(log n) pick",
template="""class Solution:
    def __init__(self, w: List[int]):
        pass

    def pickIndex(self) -> int:
        pass
""",
ref="""import random, bisect
class Solution:
    def __init__(self, w):
        self.pre = []; s = 0
        for x in w: s += x; self.pre.append(s)
    def pickIndex(self):
        return bisect.bisect_left(self.pre, random.uniform(0, self.pre[-1]) if False else random.random()*self.pre[-1] + 1e-12)
""",
wrapper="""def _pickCheck(self, w):
    from collections import Counter
    N = 20000; c = Counter(self.pickIndex() for _ in range(N)); tot = sum(w)
    return all(abs(c[i]/N - x/tot) < 0.03 for i, x in enumerate(w))
Solution.pickCheck = _pickCheck
""",
tests=[dict(input=dict(ops=["Solution","pickCheck"],args=[[[1,3]],[[1,3]]]),output=[None,True]),
       dict(input=dict(ops=["Solution","pickCheck"],args=[[[1]],[[1]]]),output=[None,True]),
       dict(input=dict(ops=["Solution","pickCheck"],args=[[[5,1,1,3]],[[5,1,1,3]]]),output=[None,True],hidden=True)]))

P.append(dict(id=1146, entry="SnapshotArray", kind="class",
statement="""`SnapshotArray(length)` starts as zeros. `set(index, val)`, `snap() -> snap_id` (0-based, increments each call), `get(index, snap_id)` returns the value at that index as of that snapshot.

**Example**
```
SnapshotArray(3); set(0,5); snap()->0; set(0,6); get(0,0)->5
```
*Apple 6-month frequency 75%.*""",
hints=["Per index keep a list of (snap_id, value); bisect_right on snap ids for get. Don't copy the whole array on snap."],
complexity="O(log s) get",
template="""class SnapshotArray:
    def __init__(self, length: int):
        pass

    def set(self, index: int, val: int) -> None:
        pass

    def snap(self) -> int:
        pass

    def get(self, index: int, snap_id: int) -> int:
        pass
""",
ref="""import bisect
class SnapshotArray:
    def __init__(self, length):
        self.hist = [[(-1, 0)] for _ in range(length)]; self.sid = 0
    def set(self, index, val):
        h = self.hist[index]
        if h[-1][0] == self.sid: h[-1] = (self.sid, val)
        else: h.append((self.sid, val))
    def snap(self):
        self.sid += 1; return self.sid - 1
    def get(self, index, snap_id):
        h = self.hist[index]
        i = bisect.bisect_right(h, (snap_id, float('inf'))) - 1
        return h[i][1]
""",
tests=[dict(input=dict(ops=["SnapshotArray","set","snap","set","get"],args=[[3],[0,5],[],[0,6],[0,0]]),output=[None,None,0,None,5]),
       dict(input=dict(ops=["SnapshotArray","snap","snap","get","set","get","snap","get"],args=[[1],[],[],[0,1],[0,4],[0,1],[],[0,2]]),output=[None,0,1,0,None,0,2,4],hidden=True)]))
