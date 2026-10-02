# Problem bank: Stack, Binary Search, Linked List, Trees, Trie
P = []

P.append(dict(id=20, entry="isValid", params="s: str", ret="bool",
statement="""`s` contains only `()[]{}`. Return whether every bracket is closed by the same type in the correct order.

**Example**
```
"()[]{}" -> True
"(]" -> False
"([)]" -> False
"{[]}" -> True
```""",
hints=["Stack: push opens; on a close, the top must be the matching open. Empty stack at the end."],
complexity="O(n) time, O(n) space",
ref="""class Solution:
    def isValid(self, s):
        m = {')':'(', ']':'[', '}':'{'}; st = []
        for ch in s:
            if ch in m:
                if not st or st.pop() != m[ch]: return False
            else: st.append(ch)
        return not st
""",
tests=[dict(input=dict(s="()[]{}"),output=True),dict(input=dict(s="(]"),output=False),dict(input=dict(s="([)]"),output=False),
       dict(input=dict(s="{[]}"),output=True),dict(input=dict(s="(("),output=False,hidden=True),dict(input=dict(s="))"),output=False,hidden=True)]))

P.append(dict(id=155, entry="MinStack", kind="class",
statement="""Design a stack supporting `push(val)`, `pop()`, `top()` and `getMin()` - all in **O(1)**.

**Example**
```
MinStack(); push(-2); push(0); push(-3); getMin() -> -3; pop(); top() -> 0; getMin() -> -2
```""",
hints=["Store (value, current_min) pairs, or keep a second stack of minimums."],
complexity="O(1) per operation",
template="""class MinStack:
    def __init__(self):
        pass

    def push(self, val: int) -> None:
        pass

    def pop(self) -> None:
        pass

    def top(self) -> int:
        pass

    def getMin(self) -> int:
        pass
""",
ref="""class MinStack:
    def __init__(self): self.st = []
    def push(self, val):
        self.st.append((val, min(val, self.st[-1][1]) if self.st else val))
    def pop(self): self.st.pop()
    def top(self): return self.st[-1][0]
    def getMin(self): return self.st[-1][1]
""",
tests=[dict(input=dict(ops=["MinStack","push","push","push","getMin","pop","top","getMin"],args=[[],[-2],[0],[-3],[],[],[],[]]),output=[None,None,None,None,-3,None,0,-2]),
       dict(input=dict(ops=["MinStack","push","push","getMin","pop","getMin"],args=[[],[5],[5],[],[],[]]),output=[None,None,None,5,None,5],hidden=True)]))

P.append(dict(id=739, entry="dailyTemperatures", params="temperatures: List[int]", ret="List[int]",
statement="""For each day return how many days you must wait for a strictly warmer temperature (0 if never).

**Example**
```
[73,74,75,71,69,72,76,73] -> [1,1,4,2,1,1,0,0]
```""",
hints=["Monotonic decreasing stack of indices; when a warmer day arrives, pop and fill answers."],
complexity="O(n) time",
ref="""class Solution:
    def dailyTemperatures(self, temperatures):
        ans = [0]*len(temperatures); st = []
        for i, t in enumerate(temperatures):
            while st and temperatures[st[-1]] < t:
                j = st.pop(); ans[j] = i - j
            st.append(i)
        return ans
""",
tests=[dict(input=dict(temperatures=[73,74,75,71,69,72,76,73]),output=[1,1,4,2,1,1,0,0]),dict(input=dict(temperatures=[30,40,50,60]),output=[1,1,1,0]),
       dict(input=dict(temperatures=[30,60,90]),output=[1,1,0]),dict(input=dict(temperatures=[5,5,5]),output=[0,0,0],hidden=True)]))

P.append(dict(id=84, entry="largestRectangleArea", params="heights: List[int]", ret="int",
statement="""Given bar heights of a histogram (width 1 each), return the area of the largest rectangle that fits inside it.

**Example**
```
[2,1,5,6,2,3] -> 10
[2,4] -> 4
```""",
hints=["Monotonic increasing stack; when a shorter bar arrives, pop and compute area with the popped height and width = i - (new top) - 1. Append a sentinel 0 to flush."],
complexity="O(n) time",
ref="""class Solution:
    def largestRectangleArea(self, heights):
        st = []; best = 0
        for i, h in enumerate(heights + [0]):
            while st and heights[st[-1]] >= h:
                top = heights[st.pop()]
                w = i if not st else i - st[-1] - 1
                best = max(best, top * w)
            st.append(i)
        return best
""",
tests=[dict(input=dict(heights=[2,1,5,6,2,3]),output=10),dict(input=dict(heights=[2,4]),output=4),dict(input=dict(heights=[1]),output=1),
       dict(input=dict(heights=[4,4,4,4]),output=16,hidden=True),dict(input=dict(heights=[6,2,5,4,5,1,6]),output=12,hidden=True)]))

P.append(dict(id=227, entry="calculate", params="s: str", ret="int",
statement="""Evaluate an arithmetic expression string containing non-negative integers, spaces and `+ - * /` (integer division truncating toward zero). No parentheses. Do **not** use `eval`.

**Example**
```
"3+2*2" -> 7
" 3/2 " -> 1
" 3+5 / 2 " -> 5
```
*Apple 6-month frequency 75%; Meta 62.5%.*""",
hints=["Keep a stack of terms; on + push num, on - push -num, on * or / pop and combine with num. Sum at the end.", "Watch Python's // with negatives: use int(a / b)."],
complexity="O(n) time, O(n) space",
ref="""class Solution:
    def calculate(self, s):
        st = []; num = 0; op = '+'
        for i, ch in enumerate(s):
            if ch.isdigit(): num = num*10 + int(ch)
            if (not ch.isdigit() and ch != ' ') or i == len(s)-1:
                if op == '+': st.append(num)
                elif op == '-': st.append(-num)
                elif op == '*': st.append(st.pop()*num)
                else: st.append(int(st.pop()/num))
                op = ch; num = 0
        return sum(st)
""",
tests=[dict(input=dict(s="3+2*2"),output=7),dict(input=dict(s=" 3/2 "),output=1),dict(input=dict(s=" 3+5 / 2 "),output=5),
       dict(input=dict(s="14-3/2"),output=13,hidden=True),dict(input=dict(s="0-2*3"),output=-6,hidden=True),dict(input=dict(s="1-7/3"),output=-1,hidden=True)]))

P.append(dict(id=394, entry="decodeString", params="s: str", ret="str",
statement="""Decode strings of the form `k[encoded]` where the bracketed part repeats `k` times; nesting is allowed. Input is always valid.

**Example**
```
"3[a]2[bc]" -> "aaabcbc"
"3[a2[c]]" -> "accaccacc"
"2[abc]3[cd]ef" -> "abcabccdcdcdef"
```
*Apple phone screen (2026).*""",
hints=["Stack of (previous_string, repeat_count) pushed at '['; on ']' pop and build prev + cur*count."],
complexity="O(output length)",
ref="""class Solution:
    def decodeString(self, s):
        st = []; cur = ''; k = 0
        for ch in s:
            if ch.isdigit(): k = k*10 + int(ch)
            elif ch == '[': st.append((cur, k)); cur, k = '', 0
            elif ch == ']':
                prev, n = st.pop(); cur = prev + cur*n
            else: cur += ch
        return cur
""",
tests=[dict(input=dict(s="3[a]2[bc]"),output="aaabcbc"),dict(input=dict(s="3[a2[c]]"),output="accaccacc"),
       dict(input=dict(s="2[abc]3[cd]ef"),output="abcabccdcdcdef"),dict(input=dict(s="10[a]"),output="a"*10,hidden=True)]))

P.append(dict(id=71, entry="simplifyPath", params="path: str", ret="str",
statement="""Convert an absolute Unix path to its canonical form: single slashes, no trailing slash (except root), `.` removed, `..` goes up one level (not above root).

**Example**
```
"/home/" -> "/home"
"/../" -> "/"
"/home//foo/" -> "/home/foo"
"/a/./b/../../c/" -> "/c"
```""",
hints=["split('/'), skip '' and '.', pop on '..' if possible, push otherwise."],
complexity="O(n)",
ref="""class Solution:
    def simplifyPath(self, path):
        st = []
        for part in path.split('/'):
            if part in ('', '.'): continue
            if part == '..':
                if st: st.pop()
            else: st.append(part)
        return '/' + '/'.join(st)
""",
tests=[dict(input=dict(path="/home/"),output="/home"),dict(input=dict(path="/../"),output="/"),dict(input=dict(path="/home//foo/"),output="/home/foo"),
       dict(input=dict(path="/a/./b/../../c/"),output="/c"),dict(input=dict(path="/a//b////c/d//././/.."),output="/a/b/c",hidden=True),dict(input=dict(path="/..."),output="/...",hidden=True)]))

# ---------------- Binary search ----------------
P.append(dict(id=704, entry="search", params="nums: List[int], target: int", ret="int",
statement="""`nums` is sorted ascending with distinct values. Return the index of `target`, or -1. Must be O(log n).

**Example**
```
nums=[-1,0,3,5,9,12], target=9 -> 4
nums=[-1,0,3,5,9,12], target=2 -> -1
```""",
hints=["lo, hi inclusive; loop while lo <= hi; mid = (lo+hi)//2."],
complexity="O(log n)",
ref="""class Solution:
    def search(self, nums, target):
        lo, hi = 0, len(nums)-1
        while lo <= hi:
            mid = (lo+hi)//2
            if nums[mid] == target: return mid
            if nums[mid] < target: lo = mid+1
            else: hi = mid-1
        return -1
""",
tests=[dict(input=dict(nums=[-1,0,3,5,9,12],target=9),output=4),dict(input=dict(nums=[-1,0,3,5,9,12],target=2),output=-1),
       dict(input=dict(nums=[5],target=5),output=0),dict(input=dict(nums=[1,3],target=1),output=0,hidden=True)]))

P.append(dict(id=34, entry="searchRange", params="nums: List[int], target: int", ret="List[int]",
statement="""`nums` is sorted (may contain duplicates). Return `[first, last]` index of `target`, or `[-1,-1]`. O(log n).

**Example**
```
nums=[5,7,7,8,8,10], target=8 -> [3,4]
nums=[5,7,7,8,8,10], target=6 -> [-1,-1]
```""",
hints=["Two lower-bound searches: first index with value >= target, and first index with value >= target+1, minus one."],
complexity="O(log n)",
ref="""import bisect
class Solution:
    def searchRange(self, nums, target):
        lo = bisect.bisect_left(nums, target)
        if lo == len(nums) or nums[lo] != target: return [-1, -1]
        return [lo, bisect.bisect_right(nums, target) - 1]
""",
tests=[dict(input=dict(nums=[5,7,7,8,8,10],target=8),output=[3,4]),dict(input=dict(nums=[5,7,7,8,8,10],target=6),output=[-1,-1]),
       dict(input=dict(nums=[],target=0),output=[-1,-1]),dict(input=dict(nums=[2,2,2],target=2),output=[0,2],hidden=True),dict(input=dict(nums=[1],target=1),output=[0,0],hidden=True)]))

P.append(dict(id=33, entry="search", params="nums: List[int], target: int", ret="int",
statement="""A sorted array of distinct values was rotated at an unknown pivot (e.g. `[0,1,2,4,5,6,7]` -> `[4,5,6,7,0,1,2]`). Return the index of `target` or -1 in O(log n).

**Example**
```
nums=[4,5,6,7,0,1,2], target=0 -> 4
nums=[4,5,6,7,0,1,2], target=3 -> -1
```
*Amazon OA (2026) and Microsoft both reported this.*""",
hints=["At each step one half [lo..mid] or [mid..hi] is sorted; check whether target lies in that sorted half."],
complexity="O(log n)",
ref="""class Solution:
    def search(self, nums, target):
        lo, hi = 0, len(nums)-1
        while lo <= hi:
            mid = (lo+hi)//2
            if nums[mid] == target: return mid
            if nums[lo] <= nums[mid]:
                if nums[lo] <= target < nums[mid]: hi = mid-1
                else: lo = mid+1
            else:
                if nums[mid] < target <= nums[hi]: lo = mid+1
                else: hi = mid-1
        return -1
""",
tests=[dict(input=dict(nums=[4,5,6,7,0,1,2],target=0),output=4),dict(input=dict(nums=[4,5,6,7,0,1,2],target=3),output=-1),
       dict(input=dict(nums=[1],target=0),output=-1),dict(input=dict(nums=[3,1],target=1),output=1,hidden=True),dict(input=dict(nums=[5,1,3],target=5),output=0,hidden=True)]))

P.append(dict(id=162, entry="findPeakElement", params="nums: List[int]", ret="int",
statement="""A peak is an element strictly greater than its neighbours (imagine `nums[-1] = nums[n] = -inf`). Return the index of **any** peak in O(log n).

**Example**
```
[1,2,3,1] -> 2
[1,2,1,3,5,6,4] -> 1 or 5
```""",
hints=["If nums[mid] < nums[mid+1] a peak exists to the right; otherwise to the left (including mid)."],
complexity="O(log n)",
ref="""class Solution:
    def findPeakElement(self, nums):
        lo, hi = 0, len(nums)-1
        while lo < hi:
            mid = (lo+hi)//2
            if nums[mid] < nums[mid+1]: lo = mid+1
            else: hi = mid
        return lo
""",
tests=[dict(input=dict(nums=[1,2,3,1]),output=2),dict(input=dict(nums=[1,2,1,3,5,6,4]),output=[1,5],compare="any_of"),
       dict(input=dict(nums=[1]),output=0),dict(input=dict(nums=[2,1]),output=0,hidden=True),dict(input=dict(nums=[1,2]),output=1,hidden=True)]))

P.append(dict(id=875, entry="minEatingSpeed", params="piles: List[int], h: int", ret="int",
statement="""Koko has `piles` of bananas and `h` hours. Each hour she picks one pile and eats up to `k` bananas from it (finishing a smaller pile wastes the rest of the hour). Return the minimum integer `k` to finish everything within `h` hours.

**Example**
```
piles=[3,6,7,11], h=8 -> 4
piles=[30,11,23,4,20], h=5 -> 30
piles=[30,11,23,4,20], h=6 -> 23
```
**Constraints:** len(piles) <= h <= 10^9.""",
hints=["Feasibility f(k) = sum(ceil(p/k)) <= h is monotonic in k -> binary search k in [1, max(piles)]."],
complexity="O(n log max(piles))",
ref="""class Solution:
    def minEatingSpeed(self, piles, h):
        lo, hi = 1, max(piles)
        while lo < hi:
            k = (lo+hi)//2
            if sum((p + k - 1)//k for p in piles) <= h: hi = k
            else: lo = k+1
        return lo
""",
tests=[dict(input=dict(piles=[3,6,7,11],h=8),output=4),dict(input=dict(piles=[30,11,23,4,20],h=5),output=30),
       dict(input=dict(piles=[30,11,23,4,20],h=6),output=23),dict(input=dict(piles=[1000000000],h=2),output=500000000,hidden=True),dict(input=dict(piles=[1,1,1],h=3),output=1,hidden=True)]))

P.append(dict(id=4, entry="findMedianSortedArrays", params="nums1: List[int], nums2: List[int]", ret="float", compare="float",
statement="""Return the median of the union of two sorted arrays in **O(log(m+n))**.

**Example**
```
[1,3], [2] -> 2.0
[1,2], [3,4] -> 2.5
```""",
hints=["Binary-search the partition point in the shorter array so that left halves have (m+n+1)//2 elements and maxLeft <= minRight on both sides."],
complexity="O(log min(m,n))",
ref="""class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        a, b = (nums1, nums2) if len(nums1) <= len(nums2) else (nums2, nums1)
        m, n = len(a), len(b); half = (m+n+1)//2; lo, hi = 0, m
        while lo <= hi:
            i = (lo+hi)//2; j = half - i
            al = a[i-1] if i else float('-inf'); ar = a[i] if i < m else float('inf')
            bl = b[j-1] if j else float('-inf'); br = b[j] if j < n else float('inf')
            if al <= br and bl <= ar:
                if (m+n) % 2: return float(max(al, bl))
                return (max(al, bl) + min(ar, br)) / 2
            if al > br: hi = i-1
            else: lo = i+1
""",
tests=[dict(input=dict(nums1=[1,3],nums2=[2]),output=2.0),dict(input=dict(nums1=[1,2],nums2=[3,4]),output=2.5),
       dict(input=dict(nums1=[],nums2=[1]),output=1.0),dict(input=dict(nums1=[2],nums2=[]),output=2.0,hidden=True),dict(input=dict(nums1=[1,1,1],nums2=[5,6,7]),output=3.0,hidden=True)]))

# ---------------- Linked list ----------------
P.append(dict(id=206, entry="reverseList", params="head: Optional[ListNode]", ret="Optional[ListNode]", arg_types=dict(head="list"), return_type="list",
statement="""Reverse a singly linked list and return the new head.

**Example**
```
1->2->3->4->5  ->  5->4->3->2->1
```
Do it iteratively **and** recursively.""",
hints=["Iterative: prev, cur; rewire cur.next = prev."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def reverseList(self, head):
        prev = None
        while head:
            head.next, prev, head = prev, head, head.next
        return prev
""",
tests=[dict(input=dict(head=[1,2,3,4,5]),output=[5,4,3,2,1]),dict(input=dict(head=[1,2]),output=[2,1]),dict(input=dict(head=[]),output=[]),dict(input=dict(head=[7]),output=[7],hidden=True)]))

P.append(dict(id=21, entry="mergeTwoLists", params="list1: Optional[ListNode], list2: Optional[ListNode]", ret="Optional[ListNode]", arg_types=dict(list1="list",list2="list"), return_type="list",
statement="""Merge two sorted linked lists into one sorted list by splicing nodes; return its head.

**Example**
```
[1,2,4] + [1,3,4] -> [1,1,2,3,4,4]
```""",
hints=["Dummy head + tail pointer; attach the smaller node each step; attach the remainder."],
complexity="O(m+n)",
ref="""from core.structures import ListNode
class Solution:
    def mergeTwoLists(self, list1, list2):
        d = t = ListNode()
        while list1 and list2:
            if list1.val <= list2.val: t.next, list1 = list1, list1.next
            else: t.next, list2 = list2, list2.next
            t = t.next
        t.next = list1 or list2
        return d.next
""",
tests=[dict(input=dict(list1=[1,2,4],list2=[1,3,4]),output=[1,1,2,3,4,4]),dict(input=dict(list1=[],list2=[]),output=[]),
       dict(input=dict(list1=[],list2=[0]),output=[0]),dict(input=dict(list1=[5],list2=[1,2]),output=[1,2,5],hidden=True)]))

P.append(dict(id=2, entry="addTwoNumbers", params="l1: Optional[ListNode], l2: Optional[ListNode]", ret="Optional[ListNode]", arg_types=dict(l1="list",l2="list"), return_type="list",
statement="""Two non-negative integers are stored as linked lists with digits in **reverse** order. Return their sum as a linked list in the same format.

**Example**
```
[2,4,3] + [5,6,4] -> [7,0,8]      (342 + 465 = 807)
[9,9,9,9,9,9,9] + [9,9,9,9] -> [8,9,9,9,0,0,0,1]
```""",
hints=["Walk both lists with a carry; loop while either list or carry remains."],
complexity="O(max(m,n))",
ref="""from core.structures import ListNode
class Solution:
    def addTwoNumbers(self, l1, l2):
        d = t = ListNode(); carry = 0
        while l1 or l2 or carry:
            s = carry + (l1.val if l1 else 0) + (l2.val if l2 else 0)
            carry, v = divmod(s, 10)
            t.next = ListNode(v); t = t.next
            l1 = l1.next if l1 else None; l2 = l2.next if l2 else None
        return d.next
""",
tests=[dict(input=dict(l1=[2,4,3],l2=[5,6,4]),output=[7,0,8]),dict(input=dict(l1=[0],l2=[0]),output=[0]),
       dict(input=dict(l1=[9,9,9,9,9,9,9],l2=[9,9,9,9]),output=[8,9,9,9,0,0,0,1]),dict(input=dict(l1=[5],l2=[5]),output=[0,1],hidden=True)]))

P.append(dict(id=141, entry="hasCycle", params="head: Optional[ListNode]", ret="bool", arg_types=dict(head="list"),
statement="""Return whether the linked list has a cycle. Use O(1) memory.

The harness builds the list from `values`; if `pos >= 0`, the tail is linked back to node index `pos`. To make this testable, your function receives `head` built by the helper below and `pos` is applied by the harness through a small wrapper - so just implement the classic Floyd check.

**Example**
```
values=[3,2,0,-4], pos=1 -> True
values=[1], pos=-1 -> False
```""",
hints=["Tortoise and hare: slow moves 1, fast moves 2; they meet iff there is a cycle."],
complexity="O(n) time, O(1) space",
template="""class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        pass
""",
ref="""class Solution:
    def hasCycle(self, head):
        slow = fast = head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
            if slow is fast: return True
        return False
""",
wrapper="""def _wrap(fn):
    def inner(self, head, pos=-1):
        if pos >= 0 and head:
            nodes = []; cur = head
            while cur: nodes.append(cur); cur = cur.next
            nodes[-1].next = nodes[pos]
        return fn(self, head)
    return inner
Solution.hasCycle = _wrap(Solution.hasCycle)
""",
tests=[dict(input=dict(head=[3,2,0,-4],pos=1),output=True),dict(input=dict(head=[1,2],pos=0),output=True),
       dict(input=dict(head=[1],pos=-1),output=False),dict(input=dict(head=[],pos=-1),output=False,hidden=True),dict(input=dict(head=[1,2,3],pos=2),output=True,hidden=True)]))

P.append(dict(id=19, entry="removeNthFromEnd", params="head: Optional[ListNode], n: int", ret="Optional[ListNode]", arg_types=dict(head="list"), return_type="list",
statement="""Remove the n-th node from the **end** of the list and return the head. One pass preferred.

**Example**
```
[1,2,3,4,5], n=2 -> [1,2,3,5]
[1], n=1 -> []
```""",
hints=["Two pointers n+1 apart starting from a dummy node; when fast hits None, slow.next is the node to remove."],
complexity="O(n) time, O(1) space",
ref="""from core.structures import ListNode
class Solution:
    def removeNthFromEnd(self, head, n):
        d = ListNode(0, head); fast = slow = d
        for _ in range(n+1): fast = fast.next
        while fast: fast, slow = fast.next, slow.next
        slow.next = slow.next.next
        return d.next
""",
tests=[dict(input=dict(head=[1,2,3,4,5],n=2),output=[1,2,3,5]),dict(input=dict(head=[1],n=1),output=[]),dict(input=dict(head=[1,2],n=1),output=[1]),dict(input=dict(head=[1,2],n=2),output=[2],hidden=True)]))

P.append(dict(id=138, entry="copyRandomList", params="head: Optional[Node]", ret="Optional[Node]",
statement="""Each node has `val`, `next` and a `random` pointer to any node (or None). Return a **deep copy**.

Input/output encoding: list of `[val, random_index]` pairs (random_index is None or an index into the list).

**Example**
```
[[7,None],[13,0],[11,4],[10,2],[1,0]] -> same structure, new nodes
```
Node class to use:
```python
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = x; self.next = next; self.random = random
```""",
hints=["Hash map old -> new in two passes.", "O(1) extra: interleave copies (A->A'->B->B'), set randoms via original.next, then unweave."],
complexity="O(n) time",
template="""class Node:
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val = int(x)
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head: Optional[Node]) -> Optional[Node]:
        pass
""",
ref="""class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x); self.next = next; self.random = random

class Solution:
    def copyRandomList(self, head):
        if not head: return None
        m = {None: None}; cur = head
        while cur: m[cur] = Node(cur.val); cur = cur.next
        cur = head
        while cur:
            m[cur].next = m[cur.next]; m[cur].random = m[cur.random]; cur = cur.next
        return m[head]
""",
wrapper="""def _wrap(fn):
    def inner(self, head):
        pairs = head
        nodes = [Node(v) for v, _ in pairs]
        for i, (_, r) in enumerate(pairs):
            if i + 1 < len(nodes): nodes[i].next = nodes[i+1]
            nodes[i].random = nodes[r] if r is not None else None
        out = fn(self, nodes[0] if nodes else None)
        # verify deep copy: no shared nodes
        res = []; idx = {}; cur = out; i = 0
        while cur:
            if any(cur is n for n in nodes): return "NOT A DEEP COPY"
            idx[id(cur)] = i; res.append(cur); cur = cur.next; i += 1
        return [[n.val, idx.get(id(n.random)) if n.random is not None else None] for n in res]
    return inner
Solution.copyRandomList = _wrap(Solution.copyRandomList)
""",
tests=[dict(input=dict(head=[[7,None],[13,0],[11,4],[10,2],[1,0]]),output=[[7,None],[13,0],[11,4],[10,2],[1,0]]),
       dict(input=dict(head=[[1,1],[2,1]]),output=[[1,1],[2,1]]),dict(input=dict(head=[]),output=[]),dict(input=dict(head=[[3,None],[3,0],[3,None]]),output=[[3,None],[3,0],[3,None]],hidden=True)]))

P.append(dict(id=23, entry="mergeKLists", params="lists: List[Optional[ListNode]]", ret="Optional[ListNode]", return_type="list",
statement="""Merge `k` sorted linked lists into one sorted list.

**Example**
```
[[1,4,5],[1,3,4],[2,6]] -> [1,1,2,3,4,4,5,6]
[] -> []
```""",
hints=["Min-heap of (val, list_index, node) - the index breaks ties so nodes are never compared.", "Or divide & conquer pairwise merges: O(N log k) as well."],
complexity="O(N log k)",
ref="""import heapq
from core.structures import ListNode
class Solution:
    def mergeKLists(self, lists):
        h = [(l.val, i, l) for i, l in enumerate(lists) if l]; heapq.heapify(h)
        d = t = ListNode()
        while h:
            v, i, node = heapq.heappop(h)
            t.next = node; t = node
            if node.next: heapq.heappush(h, (node.next.val, i, node.next))
        return d.next
""",
wrapper="""from core.structures import to_linked
def _wrap(fn):
    def inner(self, lists):
        return fn(self, [to_linked(l) for l in lists])
    return inner
Solution.mergeKLists = _wrap(Solution.mergeKLists)
""",
tests=[dict(input=dict(lists=[[1,4,5],[1,3,4],[2,6]]),output=[1,1,2,3,4,4,5,6]),dict(input=dict(lists=[]),output=[]),
       dict(input=dict(lists=[[]]),output=[]),dict(input=dict(lists=[[1],[0]]),output=[0,1],hidden=True)]))

P.append(dict(id=146, entry="LRUCache", kind="class",
statement="""Design an LRU cache: `LRUCache(capacity)`, `get(key)` returns the value or -1, `put(key, value)` inserts/updates and evicts the least-recently-used key when over capacity. Both operations must be **O(1)**.

**Example**
```
LRUCache(2); put(1,1); put(2,2); get(1)->1; put(3,3) (evicts 2); get(2)->-1; put(4,4) (evicts 1); get(1)->-1; get(3)->3; get(4)->4
```
*Apple 6-month frequency 100%. Microsoft asks implementation-heavy variants (TTL, LFU). Implement it with a hash map + doubly linked list; `OrderedDict` is fine to mention but write the raw version once.*""",
hints=["Dict key -> node; doubly linked list with head/tail sentinels; move-to-front on access; evict from tail."],
complexity="O(1) per op",
template="""class LRUCache:
    def __init__(self, capacity: int):
        pass

    def get(self, key: int) -> int:
        pass

    def put(self, key: int, value: int) -> None:
        pass
""",
ref="""class _N:
    __slots__ = ('k','v','p','n')
    def __init__(self, k=0, v=0): self.k, self.v, self.p, self.n = k, v, None, None

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity; self.m = {}
        self.h = _N(); self.t = _N(); self.h.n = self.t; self.t.p = self.h
    def _unlink(self, x): x.p.n = x.n; x.n.p = x.p
    def _front(self, x): x.n = self.h.n; x.p = self.h; self.h.n.p = x; self.h.n = x
    def get(self, key):
        if key not in self.m: return -1
        x = self.m[key]; self._unlink(x); self._front(x); return x.v
    def put(self, key, value):
        if key in self.m:
            x = self.m[key]; x.v = value; self._unlink(x); self._front(x); return
        if len(self.m) == self.cap:
            lru = self.t.p; self._unlink(lru); del self.m[lru.k]
        x = _N(key, value); self.m[key] = x; self._front(x)
""",
tests=[dict(input=dict(ops=["LRUCache","put","put","get","put","get","put","get","get","get"],args=[[2],[1,1],[2,2],[1],[3,3],[2],[4,4],[1],[3],[4]]),output=[None,None,None,1,None,-1,None,-1,3,4]),
       dict(input=dict(ops=["LRUCache","put","get","put","get","get"],args=[[1],[2,1],[2],[3,2],[2],[3]]),output=[None,None,1,None,-1,2],hidden=True),
       dict(input=dict(ops=["LRUCache","put","put","put","put","get","get"],args=[[2],[2,1],[1,1],[2,3],[4,1],[1],[2]]),output=[None,None,None,None,None,-1,3],hidden=True)]))

# ---------------- Trees ----------------
P.append(dict(id=104, entry="maxDepth", params="root: Optional[TreeNode]", ret="int", arg_types=dict(root="tree"),
statement="""Return the maximum depth (number of nodes on the longest root-to-leaf path) of a binary tree.

**Example**
```
[3,9,20,null,null,15,7] -> 3
```""",
hints=["1 + max(depth(left), depth(right)); or BFS counting levels."],
complexity="O(n)",
ref="""class Solution:
    def maxDepth(self, root):
        if not root: return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
""",
tests=[dict(input=dict(root=[3,9,20,None,None,15,7]),output=3),dict(input=dict(root=[1,None,2]),output=2),dict(input=dict(root=[]),output=0),dict(input=dict(root=[1,2,3,4,None,None,None,5]),output=4,hidden=True)]))

P.append(dict(id=543, entry="diameterOfBinaryTree", params="root: Optional[TreeNode]", ret="int", arg_types=dict(root="tree"),
statement="""Return the diameter: the number of **edges** on the longest path between any two nodes (the path need not pass through the root).

**Example**
```
[1,2,3,4,5] -> 3    (4-2-1-3 or 5-2-1-3)
[1,2] -> 1
```
*Meta 6-month frequency 87.5%.*""",
hints=["Post-order DFS returning height; at each node update best = max(best, hl + hr)."],
complexity="O(n)",
ref="""class Solution:
    def diameterOfBinaryTree(self, root):
        self.best = 0
        def h(n):
            if not n: return 0
            l, r = h(n.left), h(n.right)
            self.best = max(self.best, l + r)
            return 1 + max(l, r)
        h(root); return self.best
""",
tests=[dict(input=dict(root=[1,2,3,4,5]),output=3),dict(input=dict(root=[1,2]),output=1),dict(input=dict(root=[1]),output=0),
       dict(input=dict(root=[1,2,None,3,None,4,None,5]),output=4,hidden=True)]))

P.append(dict(id=124, entry="maxPathSum", params="root: Optional[TreeNode]", ret="int", arg_types=dict(root="tree"),
statement="""A path is any sequence of adjacent nodes (each node at most once, no branching). Return the maximum path sum. Node values may be negative.

**Example**
```
[1,2,3] -> 6
[-10,9,20,null,null,15,7] -> 42   (15-20-7)
```""",
hints=["DFS returns the best *downward* gain from a node: node.val + max(0, gainL, gainR). Update the global best with node.val + gainL + gainR."],
complexity="O(n)",
ref="""class Solution:
    def maxPathSum(self, root):
        self.best = float('-inf')
        def gain(n):
            if not n: return 0
            l, r = max(0, gain(n.left)), max(0, gain(n.right))
            self.best = max(self.best, n.val + l + r)
            return n.val + max(l, r)
        gain(root); return self.best
""",
tests=[dict(input=dict(root=[1,2,3]),output=6),dict(input=dict(root=[-10,9,20,None,None,15,7]),output=42),
       dict(input=dict(root=[-3]),output=-3),dict(input=dict(root=[2,-1]),output=2,hidden=True),dict(input=dict(root=[-2,-1,-3]),output=-1,hidden=True)]))

P.append(dict(id=102, entry="levelOrder", params="root: Optional[TreeNode]", ret="List[List[int]]", arg_types=dict(root="tree"),
statement="""Return the level-order traversal (values grouped by depth, left to right).

**Example**
```
[3,9,20,null,null,15,7] -> [[3],[9,20],[15,7]]
```
*Meta (2026) asked the variant "minimum element on each level".*""",
hints=["BFS with a queue; process len(queue) nodes per level."],
complexity="O(n)",
ref="""from collections import deque
class Solution:
    def levelOrder(self, root):
        if not root: return []
        out, q = [], deque([root])
        while q:
            lvl = []
            for _ in range(len(q)):
                n = q.popleft(); lvl.append(n.val)
                if n.left: q.append(n.left)
                if n.right: q.append(n.right)
            out.append(lvl)
        return out
""",
tests=[dict(input=dict(root=[3,9,20,None,None,15,7]),output=[[3],[9,20],[15,7]]),dict(input=dict(root=[1]),output=[[1]]),
       dict(input=dict(root=[]),output=[]),dict(input=dict(root=[1,2,3,4,None,None,5]),output=[[1],[2,3],[4,5]],hidden=True)]))

P.append(dict(id=199, entry="rightSideView", params="root: Optional[TreeNode]", ret="List[int]", arg_types=dict(root="tree"),
statement="""Standing to the right of the tree, return the values you can see from top to bottom (the last node of each level).

**Example**
```
[1,2,3,null,5,null,4] -> [1,3,4]
[1,2,3,4] -> [1,3,4]
```""",
hints=["BFS and take the last node of each level; or DFS right-first recording the first node seen at each depth."],
complexity="O(n)",
ref="""from collections import deque
class Solution:
    def rightSideView(self, root):
        if not root: return []
        out, q = [], deque([root])
        while q:
            for i in range(len(q)):
                n = q.popleft()
                if i == 0: out.append(n.val)
                if n.right: q.append(n.right)
                if n.left: q.append(n.left)
        return out
""",
tests=[dict(input=dict(root=[1,2,3,None,5,None,4]),output=[1,3,4]),dict(input=dict(root=[1,2,3,4]),output=[1,3,4]),
       dict(input=dict(root=[]),output=[]),dict(input=dict(root=[1,2]),output=[1,2],hidden=True)]))

P.append(dict(id=314, entry="verticalOrder", params="root: Optional[TreeNode]", ret="List[List[int]]", arg_types=dict(root="tree"),
statement="""Return the vertical order traversal: group nodes by column (root at column 0, left child col-1, right child col+1), columns left to right, and within a column **top to bottom, left to right** (BFS order - NOT sorted by value).

**Example**
```
[3,9,20,null,null,15,7] -> [[9],[3,15],[20],[7]]
[3,9,8,4,0,1,7] -> [[4],[9],[3,0,1],[8],[7]]
```
*Meta 6-month frequency 75%.*""",
hints=["BFS with (node, col); dict col -> list; track min/max col to avoid sorting keys."],
complexity="O(n)",
ref="""from collections import deque, defaultdict
class Solution:
    def verticalOrder(self, root):
        if not root: return []
        cols = defaultdict(list); q = deque([(root, 0)]); lo = hi = 0
        while q:
            n, c = q.popleft(); cols[c].append(n.val); lo = min(lo, c); hi = max(hi, c)
            if n.left: q.append((n.left, c-1))
            if n.right: q.append((n.right, c+1))
        return [cols[c] for c in range(lo, hi+1)]
""",
tests=[dict(input=dict(root=[3,9,20,None,None,15,7]),output=[[9],[3,15],[20],[7]]),dict(input=dict(root=[3,9,8,4,0,1,7]),output=[[4],[9],[3,0,1],[8],[7]]),
       dict(input=dict(root=[]),output=[]),dict(input=dict(root=[3,9,8,4,0,1,7,None,None,None,2,5]),output=[[4],[9,5],[3,0,1],[8,2],[7]],hidden=True)]))

P.append(dict(id=236, entry="lowestCommonAncestor", params="root: TreeNode, p: int, q: int", ret="int", arg_types=dict(root="tree"),
statement="""Return the value of the lowest common ancestor of nodes with values `p` and `q` (all values unique, both exist). A node may be its own ancestor.

**Example**
```
root=[3,5,1,6,2,0,8,null,null,7,4], p=5, q=1 -> 3
root=[3,5,1,6,2,0,8,null,null,7,4], p=5, q=4 -> 5
```
(For this harness p and q are **values**; return the LCA's value.)

*Amazon (2026) and Meta phone screens report this; Meta also asks LCA III with parent pointers.*""",
hints=["Post-order: if the current node is p or q return it; if both subtrees return non-null, current node is the LCA; else return whichever side is non-null."],
complexity="O(n)",
ref="""class Solution:
    def lowestCommonAncestor(self, root, p, q):
        def dfs(n):
            if not n: return None
            if n.val == p or n.val == q: return n
            l, r = dfs(n.left), dfs(n.right)
            return n if l and r else l or r
        return dfs(root).val
""",
tests=[dict(input=dict(root=[3,5,1,6,2,0,8,None,None,7,4],p=5,q=1),output=3),dict(input=dict(root=[3,5,1,6,2,0,8,None,None,7,4],p=5,q=4),output=5),
       dict(input=dict(root=[1,2],p=1,q=2),output=1),dict(input=dict(root=[3,5,1,6,2,0,8,None,None,7,4],p=7,q=4),output=2,hidden=True)]))

P.append(dict(id=863, entry="distanceK", params="root: TreeNode, target: int, k: int", ret="List[int]", arg_types=dict(root="tree"), compare="unordered",
statement="""Return the values of all nodes at distance exactly `k` from the node whose value is `target` (values unique). Any order.

**Example**
```
root=[3,5,1,6,2,0,8,null,null,7,4], target=5, k=2 -> [7,4,1]
```""",
hints=["Record parent pointers with one DFS, then BFS k steps from target treating the tree as an undirected graph."],
complexity="O(n)",
ref="""from collections import deque
class Solution:
    def distanceK(self, root, target, k):
        par = {}; tnode = None; st = [root]
        while st:
            n = st.pop()
            if n.val == target: tnode = n
            for c in (n.left, n.right):
                if c: par[c] = n; st.append(c)
        q = deque([tnode]); seen = {tnode}; d = 0
        while q and d < k:
            for _ in range(len(q)):
                n = q.popleft()
                for m in (n.left, n.right, par.get(n)):
                    if m and m not in seen: seen.add(m); q.append(m)
            d += 1
        return [n.val for n in q]
""",
tests=[dict(input=dict(root=[3,5,1,6,2,0,8,None,None,7,4],target=5,k=2),output=[7,4,1]),dict(input=dict(root=[1],target=1,k=3),output=[]),
       dict(input=dict(root=[3,5,1,6,2,0,8,None,None,7,4],target=5,k=0),output=[5],hidden=True),dict(input=dict(root=[0,1,None,3,2],target=2,k=1),output=[1],hidden=True)]))

P.append(dict(id=98, entry="isValidBST", params="root: Optional[TreeNode]", ret="bool", arg_types=dict(root="tree"),
statement="""Return whether the tree is a valid BST: every node's left subtree holds strictly smaller values, right subtree strictly larger.

**Example**
```
[2,1,3] -> True
[5,1,4,null,null,3,6] -> False
```""",
hints=["Pass (low, high) bounds down; or in-order traversal must be strictly increasing."],
complexity="O(n)",
ref="""class Solution:
    def isValidBST(self, root):
        def ok(n, lo, hi):
            if not n: return True
            if not (lo < n.val < hi): return False
            return ok(n.left, lo, n.val) and ok(n.right, n.val, hi)
        return ok(root, float('-inf'), float('inf'))
""",
tests=[dict(input=dict(root=[2,1,3]),output=True),dict(input=dict(root=[5,1,4,None,None,3,6]),output=False),
       dict(input=dict(root=[5,4,6,None,None,3,7]),output=False),dict(input=dict(root=[2,2,2]),output=False,hidden=True),dict(input=dict(root=[]),output=True,hidden=True)]))

P.append(dict(id=230, entry="kthSmallest", params="root: Optional[TreeNode], k: int", ret="int", arg_types=dict(root="tree"),
statement="""Return the k-th smallest value (1-indexed) in a BST.

**Example**
```
root=[3,1,4,null,2], k=1 -> 1
root=[5,3,6,2,4,null,null,1], k=3 -> 3
```
Follow-up: the BST is modified often and you query k-th smallest frequently - how would you optimise?""",
hints=["Iterative in-order with a stack; stop at the k-th pop.", "Follow-up: store subtree sizes in each node."],
complexity="O(h + k)",
ref="""class Solution:
    def kthSmallest(self, root, k):
        st = []; n = root
        while True:
            while n: st.append(n); n = n.left
            n = st.pop(); k -= 1
            if k == 0: return n.val
            n = n.right
""",
tests=[dict(input=dict(root=[3,1,4,None,2],k=1),output=1),dict(input=dict(root=[5,3,6,2,4,None,None,1],k=3),output=3),
       dict(input=dict(root=[1],k=1),output=1),dict(input=dict(root=[5,3,6,2,4,None,None,1],k=6),output=6,hidden=True)]))

P.append(dict(id=105, entry="buildTree", params="preorder: List[int], inorder: List[int]", ret="Optional[TreeNode]", return_type="tree",
statement="""Reconstruct the binary tree from its preorder and inorder traversals (unique values) and return the root.

**Example**
```
preorder=[3,9,20,15,7], inorder=[9,3,15,20,7] -> [3,9,20,null,null,15,7]
```""",
hints=["First preorder element is the root; find it in inorder (hash map of value -> index) to split left/right sizes. Recurse with index ranges, not slices."],
complexity="O(n)",
ref="""from core.structures import TreeNode
class Solution:
    def buildTree(self, preorder, inorder):
        idx = {v: i for i, v in enumerate(inorder)}; self.p = 0
        def build(lo, hi):
            if lo > hi: return None
            v = preorder[self.p]; self.p += 1
            n = TreeNode(v); m = idx[v]
            n.left = build(lo, m-1); n.right = build(m+1, hi)
            return n
        return build(0, len(inorder)-1)
""",
tests=[dict(input=dict(preorder=[3,9,20,15,7],inorder=[9,3,15,20,7]),output=[3,9,20,None,None,15,7]),dict(input=dict(preorder=[-1],inorder=[-1]),output=[-1]),
       dict(input=dict(preorder=[1,2,3],inorder=[3,2,1]),output=[1,2,None,3],hidden=True)]))

P.append(dict(id=297, entry="Codec", kind="class", return_type="tree",
statement="""Design `serialize(root) -> str` and `deserialize(data) -> root` for a binary tree so that `deserialize(serialize(root))` reproduces the tree. Any format.

The harness calls `serialize` with a tree built from the given list, then `deserialize` on the result, and compares the rebuilt tree.

**Example**
```
[1,2,3,null,null,4,5] -> (any string) -> [1,2,3,null,null,4,5]
```""",
hints=["Preorder with '#' for null and ',' separators; deserialize with an iterator."],
complexity="O(n)",
template="""class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        pass

    def deserialize(self, data: str) -> Optional[TreeNode]:
        pass
""",
ref="""from core.structures import TreeNode
class Codec:
    def serialize(self, root):
        out = []
        def go(n):
            if not n: out.append('#'); return
            out.append(str(n.val)); go(n.left); go(n.right)
        go(root); return ','.join(out)
    def deserialize(self, data):
        it = iter(data.split(','))
        def go():
            v = next(it)
            if v == '#': return None
            n = TreeNode(int(v)); n.left = go(); n.right = go(); return n
        return go()
""",
wrapper="""from core.structures import to_tree, to_tree_list
_orig_ser, _orig_de = Codec.serialize, Codec.deserialize
def _roundtrip(self, root_list):
    return to_tree_list(_orig_de(self, _orig_ser(self, to_tree(root_list))))
Codec.roundtrip = _roundtrip
""",
tests=[dict(input=dict(ops=["Codec","roundtrip"],args=[[],[[1,2,3,None,None,4,5]]]),output=[None,[1,2,3,None,None,4,5]]),
       dict(input=dict(ops=["Codec","roundtrip"],args=[[],[[]]]),output=[None,[]]),
       dict(input=dict(ops=["Codec","roundtrip"],args=[[],[[-5,None,7,1]]]),output=[None,[-5,None,7,1]],hidden=True)]))

P.append(dict(id=208, entry="Trie", kind="class",
statement="""Implement a prefix tree: `insert(word)`, `search(word) -> bool` (exact word), `startsWith(prefix) -> bool`.

**Example**
```
Trie(); insert("apple"); search("apple")->True; search("app")->False; startsWith("app")->True; insert("app"); search("app")->True
```
*Google (2026, round 1) asked a story problem - hierarchical strings with values summed over ancestors - whose clean solution is a Trie. The candidate had not practised tries.*""",
hints=["Node = dict of children + end flag. Walk characters; create nodes on insert, fail fast on search."],
complexity="O(L) per operation",
template="""class Trie:
    def __init__(self):
        pass

    def insert(self, word: str) -> None:
        pass

    def search(self, word: str) -> bool:
        pass

    def startsWith(self, prefix: str) -> bool:
        pass
""",
ref="""class Trie:
    def __init__(self): self.root = {}
    def insert(self, word):
        n = self.root
        for ch in word: n = n.setdefault(ch, {})
        n['$'] = True
    def _walk(self, s):
        n = self.root
        for ch in s:
            if ch not in n: return None
            n = n[ch]
        return n
    def search(self, word):
        n = self._walk(word); return bool(n and '$' in n)
    def startsWith(self, prefix): return self._walk(prefix) is not None
""",
tests=[dict(input=dict(ops=["Trie","insert","search","search","startsWith","insert","search"],args=[[],["apple"],["apple"],["app"],["app"],["app"],["app"]]),output=[None,None,True,False,True,None,True]),
       dict(input=dict(ops=["Trie","insert","search","startsWith","startsWith"],args=[[],["a"],["a"],["a"],["b"]]),output=[None,None,True,True,False],hidden=True)]))
