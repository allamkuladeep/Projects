# Problem bank: Arrays, Hashing, Two Pointers, Sliding Window, Intervals, Greedy, Matrix
# Each entry: id, entry (method name), params (signature), ret, statement (markdown, own words),
# hints, complexity, ref (reference Solution), tests. Statements are paraphrased, not copied from LeetCode.
P = []

P.append(dict(id=1, entry="twoSum", params="nums: List[int], target: int", ret="List[int]", compare="unordered",
statement="""Given an integer array `nums` and an integer `target`, return the **indices** of the two numbers that add up to `target`.

Exactly one valid pair exists and you may not use the same element twice. Return the indices in any order.

**Example**
```
nums = [2,7,11,15], target = 9  ->  [0,1]     (2 + 7 = 9)
nums = [3,2,4],     target = 6  ->  [1,2]
```
**Constraints:** 2 <= len(nums) <= 10^4, -10^9 <= nums[i], target <= 10^9.""",
hints=["Brute force is O(n^2). What do you need to know about the *complement* target - x while scanning?",
       "One pass: before inserting x into a hash map (value -> index), check whether target - x is already there."],
complexity="O(n) time, O(n) space",
ref="""class Solution:
    def twoSum(self, nums, target):
        seen = {}
        for i, x in enumerate(nums):
            if target - x in seen:
                return [seen[target - x], i]
            seen[x] = i
        return []
""",
tests=[dict(input=dict(nums=[2,7,11,15],target=9),output=[0,1]),
       dict(input=dict(nums=[3,2,4],target=6),output=[1,2]),
       dict(input=dict(nums=[3,3],target=6),output=[0,1]),
       dict(input=dict(nums=[-1,-2,-3,-4,-5],target=-8),output=[2,4],hidden=True),
       dict(input=dict(nums=list(range(1,5001))+[10**9-5003,5003],target=10**9),output=[5000,5001],hidden=True)]))

P.append(dict(id=49, entry="groupAnagrams", params="strs: List[str]", ret="List[List[str]]", compare="unordered_deep",
statement="""Group the strings in `strs` so that every group contains words that are anagrams of one another. Return the groups in any order (and words inside a group in any order).

**Example**
```
["eat","tea","tan","ate","nat","bat"] -> [["bat"],["nat","tan"],["ate","eat","tea"]]
```
**Constraints:** 1 <= len(strs) <= 10^4, 0 <= len(strs[i]) <= 100, lowercase letters.""",
hints=["Anagrams share a canonical key. Sorting each word gives one; a 26-count tuple gives an O(L) one.",
       "Map key -> list of words with a dict."],
complexity="O(n * L) with count keys, O(n * L log L) with sorted keys",
ref="""from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs):
        g = defaultdict(list)
        for s in strs:
            key = [0]*26
            for ch in s:
                key[ord(ch)-97] += 1
            g[tuple(key)].append(s)
        return list(g.values())
""",
tests=[dict(input=dict(strs=["eat","tea","tan","ate","nat","bat"]),output=[["bat"],["nat","tan"],["ate","eat","tea"]]),
       dict(input=dict(strs=[""]),output=[[""]]),
       dict(input=dict(strs=["a"]),output=[["a"]]),
       dict(input=dict(strs=["abc","bca","cab","xyz","zyx","q"]),output=[["abc","bca","cab"],["xyz","zyx"],["q"]],hidden=True)]))

P.append(dict(id=128, entry="longestConsecutive", params="nums: List[int]", ret="int",
statement="""Given an unsorted integer array, return the length of the longest run of consecutive integers (values, not positions). Your algorithm must run in **O(n)** time.

**Example**
```
[100,4,200,1,3,2] -> 4      (1,2,3,4)
[0,3,7,2,5,8,4,6,0,1] -> 9
```
**Constraints:** 0 <= len(nums) <= 10^5.""",
hints=["Put everything in a set. A number x starts a sequence only if x-1 is not in the set.",
       "Only extend from sequence starts; every element is then visited at most twice."],
complexity="O(n) time, O(n) space",
ref="""class Solution:
    def longestConsecutive(self, nums):
        s = set(nums); best = 0
        for x in s:
            if x-1 not in s:
                y = x
                while y+1 in s: y += 1
                best = max(best, y-x+1)
        return best
""",
tests=[dict(input=dict(nums=[100,4,200,1,3,2]),output=4),dict(input=dict(nums=[0,3,7,2,5,8,4,6,0,1]),output=9),
       dict(input=dict(nums=[]),output=0),dict(input=dict(nums=[1,2,0,1]),output=3,hidden=True),
       dict(input=dict(nums=[-3,-2,-1,5,6,7,8]),output=4,hidden=True)]))

P.append(dict(id=560, entry="subarraySum", params="nums: List[int], k: int", ret="int",
statement="""Return the number of **contiguous** subarrays whose elements sum to exactly `k`.

**Example**
```
nums = [1,1,1], k = 2 -> 2
nums = [1,2,3], k = 3 -> 2      ([1,2] and [3])
```
**Constraints:** 1 <= len(nums) <= 2*10^4, -1000 <= nums[i] <= 1000, -10^7 <= k <= 10^7. Negative numbers are allowed, so sliding window does **not** work.""",
hints=["prefix[j] - prefix[i] = k  <=>  prefix[i] = prefix[j] - k.",
       "Keep a hash map counting how many times each prefix sum has occurred (seed with {0:1})."],
complexity="O(n) time, O(n) space",
ref="""from collections import defaultdict
class Solution:
    def subarraySum(self, nums, k):
        cnt = defaultdict(int); cnt[0] = 1
        s = ans = 0
        for x in nums:
            s += x
            ans += cnt[s-k]
            cnt[s] += 1
        return ans
""",
tests=[dict(input=dict(nums=[1,1,1],k=2),output=2),dict(input=dict(nums=[1,2,3],k=3),output=2),
       dict(input=dict(nums=[1,-1,0],k=0),output=3),dict(input=dict(nums=[3,4,7,2,-3,1,4,2],k=7),output=4,hidden=True),
       dict(input=dict(nums=[-1,-1,1],k=0),output=1,hidden=True)]))

P.append(dict(id=238, entry="productExceptSelf", params="nums: List[int]", ret="List[int]",
statement="""Return an array `answer` where `answer[i]` is the product of every element of `nums` except `nums[i]`. Do it in O(n) **without using division**.

**Example**
```
[1,2,3,4] -> [24,12,8,6]
[-1,1,0,-3,3] -> [0,0,9,0,0]
```
**Constraints:** 2 <= len(nums) <= 10^5, the product of any prefix/suffix fits in a 32-bit int.""",
hints=["answer[i] = (product of everything left of i) * (product of everything right of i).",
       "Fill the output with prefix products in one pass, then multiply by a running suffix product in a reverse pass -> O(1) extra space."],
complexity="O(n) time, O(1) extra space",
ref="""class Solution:
    def productExceptSelf(self, nums):
        n = len(nums); out = [1]*n
        for i in range(1, n): out[i] = out[i-1]*nums[i-1]
        suf = 1
        for i in range(n-1, -1, -1):
            out[i] *= suf; suf *= nums[i]
        return out
""",
tests=[dict(input=dict(nums=[1,2,3,4]),output=[24,12,8,6]),dict(input=dict(nums=[-1,1,0,-3,3]),output=[0,0,9,0,0]),
       dict(input=dict(nums=[2,3]),output=[3,2]),dict(input=dict(nums=[0,0,1]),output=[0,0,0],hidden=True)]))

P.append(dict(id=53, entry="maxSubArray", params="nums: List[int]", ret="int",
statement="""Return the largest possible sum of a non-empty contiguous subarray of `nums`.

**Example**
```
[-2,1,-3,4,-1,2,1,-5,4] -> 6     ([4,-1,2,1])
[-1] -> -1
```
**Constraints:** 1 <= len(nums) <= 10^5, -10^4 <= nums[i] <= 10^4.""",
hints=["Kadane: best sum ending at i is max(nums[i], best_ending_prev + nums[i]).", "Track the global max as you go. Follow-up interviewers like: return the subarray bounds too."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def maxSubArray(self, nums):
        cur = best = nums[0]
        for x in nums[1:]:
            cur = max(x, cur + x); best = max(best, cur)
        return best
""",
tests=[dict(input=dict(nums=[-2,1,-3,4,-1,2,1,-5,4]),output=6),dict(input=dict(nums=[-1]),output=-1),
       dict(input=dict(nums=[5,4,-1,7,8]),output=23),dict(input=dict(nums=[-3,-2,-5]),output=-2,hidden=True)]))

P.append(dict(id=121, entry="maxProfit", params="prices: List[int]", ret="int",
statement="""`prices[i]` is the price of a stock on day `i`. Choose one day to buy and a **later** day to sell to maximise profit. Return the max profit, or 0 if no profitable trade exists.

**Example**
```
[7,1,5,3,6,4] -> 5    (buy at 1, sell at 6)
[7,6,4,3,1]   -> 0
```
**Constraints:** 1 <= len(prices) <= 10^5.""",
hints=["Track the minimum price seen so far; profit today = price - min_so_far.", "This is Kadane on the day-to-day differences."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def maxProfit(self, prices):
        lo = prices[0]; best = 0
        for p in prices:
            best = max(best, p - lo); lo = min(lo, p)
        return best
""",
tests=[dict(input=dict(prices=[7,1,5,3,6,4]),output=5),dict(input=dict(prices=[7,6,4,3,1]),output=0),
       dict(input=dict(prices=[2,4,1]),output=2),dict(input=dict(prices=[3,3,5,0,0,3,1,4]),output=4,hidden=True)]))

P.append(dict(id=122, entry="maxProfit", params="prices: List[int]", ret="int",
statement="""Same setup as *Best Time to Buy and Sell Stock*, but you may complete **as many transactions as you like** (buy then sell, one share at a time; you must sell before buying again). Return the maximum total profit.

**Example**
```
[7,1,5,3,6,4] -> 7    (1->5, 3->6)
[1,2,3,4,5]   -> 4
```""",
hints=["Every upward day-to-day move can be captured independently.", "Sum max(0, prices[i]-prices[i-1])."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def maxProfit(self, prices):
        return sum(max(0, b - a) for a, b in zip(prices, prices[1:]))
""",
tests=[dict(input=dict(prices=[7,1,5,3,6,4]),output=7),dict(input=dict(prices=[1,2,3,4,5]),output=4),
       dict(input=dict(prices=[7,6,4,3,1]),output=0),dict(input=dict(prices=[2,1,2,0,1]),output=2,hidden=True)]))

P.append(dict(id=56, entry="merge", params="intervals: List[List[int]]", ret="List[List[int]]",
statement="""Given a list of closed intervals `[start, end]`, merge every pair that overlaps and return the merged list sorted by start.

**Example**
```
[[1,3],[2,6],[8,10],[15,18]] -> [[1,6],[8,10],[15,18]]
[[1,4],[4,5]] -> [[1,5]]        (touching counts as overlapping)
```
**Constraints:** 1 <= len(intervals) <= 10^4.

*Amazon SDE2 OA (Feb 2026) asked a variation of this problem.*""",
hints=["Sort by start. Walk once; if the current start <= last merged end, extend the end.", "Follow-up: what if intervals arrive as a stream? (-> interval tree / sorted container)"],
complexity="O(n log n) time, O(n) space",
ref="""class Solution:
    def merge(self, intervals):
        intervals.sort(); out = []
        for s, e in intervals:
            if out and s <= out[-1][1]: out[-1][1] = max(out[-1][1], e)
            else: out.append([s, e])
        return out
""",
tests=[dict(input=dict(intervals=[[1,3],[2,6],[8,10],[15,18]]),output=[[1,6],[8,10],[15,18]]),
       dict(input=dict(intervals=[[1,4],[4,5]]),output=[[1,5]]),dict(input=dict(intervals=[[1,4],[0,4]]),output=[[0,4]]),
       dict(input=dict(intervals=[[1,4],[2,3]]),output=[[1,4]],hidden=True),dict(input=dict(intervals=[[5,6],[1,2]]),output=[[1,2],[5,6]],hidden=True)]))

P.append(dict(id=57, entry="insert", params="intervals: List[List[int]], newInterval: List[int]", ret="List[List[int]]",
statement="""`intervals` is sorted by start and non-overlapping. Insert `newInterval`, merging as needed, and return the result (still sorted, non-overlapping).

**Example**
```
intervals=[[1,3],[6,9]], newInterval=[2,5] -> [[1,5],[6,9]]
intervals=[[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval=[4,8] -> [[1,2],[3,10],[12,16]]
```""",
hints=["Three phases: intervals entirely before, overlapping (merge into new), entirely after."],
complexity="O(n) time",
ref="""class Solution:
    def insert(self, intervals, newInterval):
        out = []; s, e = newInterval; i = 0; n = len(intervals)
        while i < n and intervals[i][1] < s: out.append(intervals[i]); i += 1
        while i < n and intervals[i][0] <= e:
            s = min(s, intervals[i][0]); e = max(e, intervals[i][1]); i += 1
        out.append([s, e]); out.extend(intervals[i:])
        return out
""",
tests=[dict(input=dict(intervals=[[1,3],[6,9]],newInterval=[2,5]),output=[[1,5],[6,9]]),
       dict(input=dict(intervals=[[1,2],[3,5],[6,7],[8,10],[12,16]],newInterval=[4,8]),output=[[1,2],[3,10],[12,16]]),
       dict(input=dict(intervals=[],newInterval=[5,7]),output=[[5,7]]),dict(input=dict(intervals=[[1,5]],newInterval=[6,8]),output=[[1,5],[6,8]],hidden=True)]))

P.append(dict(id=253, entry="minMeetingRooms", params="intervals: List[List[int]]", ret="int",
statement="""Each meeting is `[start, end)` (half-open). Return the minimum number of conference rooms needed so that no two overlapping meetings share a room.

**Example**
```
[[0,30],[5,10],[15,20]] -> 2
[[7,10],[2,4]] -> 1
```
*Microsoft (2026) asks "variations of minimum meeting rooms"; Apple (L4, Hyderabad) framed it as "max trains that can stop at a station with n platforms".*""",
hints=["Sort by start; keep a min-heap of end times. Pop if the earliest end <= current start (room freed).",
       "Alternative: sweep line with +1/-1 events, answer = max running count."],
complexity="O(n log n) time, O(n) space",
ref="""import heapq
class Solution:
    def minMeetingRooms(self, intervals):
        intervals.sort(); h = []
        for s, e in intervals:
            if h and h[0] <= s: heapq.heapreplace(h, e)
            else: heapq.heappush(h, e)
        return len(h)
""",
tests=[dict(input=dict(intervals=[[0,30],[5,10],[15,20]]),output=2),dict(input=dict(intervals=[[7,10],[2,4]]),output=1),
       dict(input=dict(intervals=[[1,5],[2,6],[3,7],[4,8]]),output=4),dict(input=dict(intervals=[[1,2],[2,3],[3,4]]),output=1,hidden=True),
       dict(input=dict(intervals=[[9,10],[4,9],[4,17]]),output=2,hidden=True)]))

P.append(dict(id=1094, entry="carPooling", params="trips: List[List[int]], capacity: int", ret="bool",
statement="""Each trip is `[numPassengers, from, to]` on a one-way road (drop-off at `to` happens before pick-up at `to`). Return `True` iff a car with `capacity` seats can complete all trips.

**Example**
```
trips=[[2,1,5],[3,3,7]], capacity=4 -> False
trips=[[2,1,5],[3,3,7]], capacity=5 -> True
```
**Constraints:** 1 <= trips <= 1000, 0 <= from < to <= 1000.

*Amazon SDE2 onsite (Feb 2026): candidate solved with a TreeMap in O(n log n); interviewer pushed for O(n) using a difference array, then asked how to scale if trips lived in a distributed DB.*""",
hints=["Difference array over positions 0..1000: +p at from, -p at to; prefix-sum and check <= capacity.", "The general (unbounded coordinates) version = sort events / TreeMap."],
complexity="O(n + R) time where R = 1001 positions",
ref="""class Solution:
    def carPooling(self, trips, capacity):
        d = [0]*1002
        for p, a, b in trips: d[a] += p; d[b] -= p
        cur = 0
        for x in d:
            cur += x
            if cur > capacity: return False
        return True
""",
tests=[dict(input=dict(trips=[[2,1,5],[3,3,7]],capacity=4),output=False),dict(input=dict(trips=[[2,1,5],[3,3,7]],capacity=5),output=True),
       dict(input=dict(trips=[[2,1,5],[3,5,7]],capacity=3),output=True),dict(input=dict(trips=[[3,2,7],[3,7,9],[8,3,9]],capacity=11),output=True,hidden=True)]))

P.append(dict(id=15, entry="threeSum", params="nums: List[int]", ret="List[List[int]]", compare="unordered_deep",
statement="""Return all **unique** triplets `[a, b, c]` from `nums` (distinct indices) with `a + b + c == 0`. Order of triplets and within triplets does not matter.

**Example**
```
[-1,0,1,2,-1,-4] -> [[-1,-1,2],[-1,0,1]]
[0,1,1] -> []
[0,0,0] -> [[0,0,0]]
```
**Constraints:** 3 <= len(nums) <= 3000.""",
hints=["Sort. Fix i, then two-pointer on (i+1, n-1) for the remaining sum.", "Skip duplicate values for i, and for lo/hi after a hit, to avoid duplicate triplets."],
complexity="O(n^2) time, O(1) extra (ignoring output)",
ref="""class Solution:
    def threeSum(self, nums):
        nums.sort(); n = len(nums); out = []
        for i in range(n-2):
            if i and nums[i] == nums[i-1]: continue
            if nums[i] > 0: break
            lo, hi = i+1, n-1
            while lo < hi:
                s = nums[i]+nums[lo]+nums[hi]
                if s < 0: lo += 1
                elif s > 0: hi -= 1
                else:
                    out.append([nums[i],nums[lo],nums[hi]]); lo += 1; hi -= 1
                    while lo < hi and nums[lo] == nums[lo-1]: lo += 1
        return out
""",
tests=[dict(input=dict(nums=[-1,0,1,2,-1,-4]),output=[[-1,-1,2],[-1,0,1]]),dict(input=dict(nums=[0,1,1]),output=[]),
       dict(input=dict(nums=[0,0,0]),output=[[0,0,0]]),dict(input=dict(nums=[-2,0,0,2,2]),output=[[-2,0,2]],hidden=True),
       dict(input=dict(nums=[3,0,-2,-1,1,2]),output=[[-2,-1,3],[-2,0,2],[-1,0,1]],hidden=True)]))

P.append(dict(id=11, entry="maxArea", params="height: List[int]", ret="int",
statement="""`height[i]` is a vertical line at x = i. Pick two lines that, with the x-axis, form the container holding the most water. Return that maximum area (width x min height).

**Example**
```
[1,8,6,2,5,4,8,3,7] -> 49
[1,1] -> 1
```
**Constraints:** 2 <= n <= 10^5.""",
hints=["Two pointers at both ends; always move the shorter one inward (moving the taller one can never help)."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def maxArea(self, height):
        l, r, best = 0, len(height)-1, 0
        while l < r:
            best = max(best, (r-l)*min(height[l], height[r]))
            if height[l] < height[r]: l += 1
            else: r -= 1
        return best
""",
tests=[dict(input=dict(height=[1,8,6,2,5,4,8,3,7]),output=49),dict(input=dict(height=[1,1]),output=1),
       dict(input=dict(height=[4,3,2,1,4]),output=16),dict(input=dict(height=[1,2,1]),output=2,hidden=True)]))

P.append(dict(id=42, entry="trap", params="height: List[int]", ret="int",
statement="""Given an elevation map where each bar has width 1, compute how much rain water it can trap.

**Example**
```
[0,1,0,2,1,0,1,3,2,1,2,1] -> 6
[4,2,0,3,2,5] -> 9
```
**Constraints:** 1 <= n <= 2*10^4.""",
hints=["Water above i = min(maxLeft[i], maxRight[i]) - height[i].", "Two pointers with running leftMax/rightMax gives O(1) space; process the side with the smaller max."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def trap(self, height):
        l, r = 0, len(height)-1; lm = rm = ans = 0
        while l < r:
            if height[l] < height[r]:
                lm = max(lm, height[l]); ans += lm - height[l]; l += 1
            else:
                rm = max(rm, height[r]); ans += rm - height[r]; r -= 1
        return ans
""",
tests=[dict(input=dict(height=[0,1,0,2,1,0,1,3,2,1,2,1]),output=6),dict(input=dict(height=[4,2,0,3,2,5]),output=9),
       dict(input=dict(height=[1]),output=0),dict(input=dict(height=[5,4,1,2]),output=1,hidden=True),dict(input=dict(height=[3,0,3,0,3]),output=6,hidden=True)]))

P.append(dict(id=125, entry="isPalindrome", params="s: str", ret="bool",
statement="""Return `True` if `s` is a palindrome after keeping only alphanumeric characters and ignoring case.

**Example**
```
"A man, a plan, a canal: Panama" -> True
"race a car" -> False
" " -> True
```
*Meta phone screens often ask a variant (e.g. custom character class, or "return the two mismatched characters").*""",
hints=["Two pointers from both ends; skip non-alphanumerics with str.isalnum(); compare lowercased."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def isPalindrome(self, s):
        l, r = 0, len(s)-1
        while l < r:
            while l < r and not s[l].isalnum(): l += 1
            while l < r and not s[r].isalnum(): r -= 1
            if s[l].lower() != s[r].lower(): return False
            l += 1; r -= 1
        return True
""",
tests=[dict(input=dict(s="A man, a plan, a canal: Panama"),output=True),dict(input=dict(s="race a car"),output=False),
       dict(input=dict(s=" "),output=True),dict(input=dict(s="0P"),output=False,hidden=True),dict(input=dict(s="ab_a"),output=True,hidden=True)]))

P.append(dict(id=680, entry="validPalindrome", params="s: str", ret="bool",
statement="""Return `True` if `s` can be a palindrome after deleting **at most one** character.

**Example**
```
"aba"  -> True
"abca" -> True   (delete 'c')
"abc"  -> False
```
**Constraints:** 1 <= len(s) <= 10^5, lowercase letters.

*The single most-reported Meta phone-screen problem in 2025-26.*""",
hints=["Two pointers; on the first mismatch, check whether s[l+1..r] or s[l..r-1] is a palindrome.", "Write a helper is_pal(l, r) - don't slice strings inside the loop if you want O(1) space."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def validPalindrome(self, s):
        def pal(l, r):
            while l < r:
                if s[l] != s[r]: return False
                l += 1; r -= 1
            return True
        l, r = 0, len(s)-1
        while l < r:
            if s[l] != s[r]: return pal(l+1, r) or pal(l, r-1)
            l += 1; r -= 1
        return True
""",
tests=[dict(input=dict(s="aba"),output=True),dict(input=dict(s="abca"),output=True),dict(input=dict(s="abc"),output=False),
       dict(input=dict(s="deeee"),output=True,hidden=True),dict(input=dict(s="cbbcc"),output=True,hidden=True),dict(input=dict(s="abcdefdba"),output=False,hidden=True)]))

P.append(dict(id=88, entry="merge", params="nums1: List[int], m: int, nums2: List[int], n: int", ret="None",
statement="""`nums1` has length `m + n`: its first `m` entries are sorted values and the rest are zeros (placeholders). `nums2` has `n` sorted values. Merge `nums2` into `nums1` **in place** so `nums1` is sorted. Return nothing.

**Example**
```
nums1=[1,2,3,0,0,0], m=3, nums2=[2,5,6], n=3 -> nums1 becomes [1,2,2,3,5,6]
```
*Apple (L4, Hyderabad, 2026) asked "merge two sorted arrays" and expected two approaches.*""",
hints=["Fill from the back: compare the largest remaining of each and write to index m+n-1 downward."],
complexity="O(m+n) time, O(1) space",
ref="""class Solution:
    def merge(self, nums1, m, nums2, n):
        i, j, k = m-1, n-1, m+n-1
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]: nums1[k] = nums1[i]; i -= 1
            else: nums1[k] = nums2[j]; j -= 1
            k -= 1
""",
tests=[dict(input=dict(nums1=[1,2,3,0,0,0],m=3,nums2=[2,5,6],n=3),output=None,expect_arg=dict(nums1=[1,2,2,3,5,6])),
       dict(input=dict(nums1=[1],m=1,nums2=[],n=0),output=None,expect_arg=dict(nums1=[1])),
       dict(input=dict(nums1=[0],m=0,nums2=[1],n=1),output=None,expect_arg=dict(nums1=[1])),
       dict(input=dict(nums1=[4,5,6,0,0,0],m=3,nums2=[1,2,3],n=3),output=None,expect_arg=dict(nums1=[1,2,3,4,5,6]),hidden=True)]))

P.append(dict(id=3, entry="lengthOfLongestSubstring", params="s: str", ret="int",
statement="""Return the length of the longest substring of `s` with no repeated characters.

**Example**
```
"abcabcbb" -> 3   ("abc")
"bbbbb"    -> 1
"pwwkew"   -> 3   ("wke")
```
**Constraints:** 0 <= len(s) <= 5*10^4.""",
hints=["Variable sliding window with a last-seen index map; when s[r] was seen at index >= l, jump l past it."],
complexity="O(n) time, O(min(n, alphabet)) space",
ref="""class Solution:
    def lengthOfLongestSubstring(self, s):
        last = {}; l = best = 0
        for r, ch in enumerate(s):
            if ch in last and last[ch] >= l: l = last[ch] + 1
            last[ch] = r; best = max(best, r - l + 1)
        return best
""",
tests=[dict(input=dict(s="abcabcbb"),output=3),dict(input=dict(s="bbbbb"),output=1),dict(input=dict(s="pwwkew"),output=3),
       dict(input=dict(s=""),output=0),dict(input=dict(s="abba"),output=2,hidden=True),dict(input=dict(s="dvdf"),output=3,hidden=True)]))

P.append(dict(id=424, entry="characterReplacement", params="s: str, k: int", ret="int",
statement="""You may change at most `k` characters of `s` (uppercase letters) to any other uppercase letter. Return the length of the longest substring that can be made of one repeated letter.

**Example**
```
s="ABAB", k=2 -> 4
s="AABABBA", k=1 -> 4
```""",
hints=["Window is valid iff (window length - count of most frequent letter) <= k.", "Classic trick: maxFreq never needs to decrease when shrinking - the answer can only grow when maxFreq grows."],
complexity="O(n) time, O(26) space",
ref="""class Solution:
    def characterReplacement(self, s, k):
        cnt = {}; l = maxf = best = 0
        for r, ch in enumerate(s):
            cnt[ch] = cnt.get(ch, 0) + 1; maxf = max(maxf, cnt[ch])
            while (r - l + 1) - maxf > k:
                cnt[s[l]] -= 1; l += 1
            best = max(best, r - l + 1)
        return best
""",
tests=[dict(input=dict(s="ABAB",k=2),output=4),dict(input=dict(s="AABABBA",k=1),output=4),dict(input=dict(s="AAAA",k=0),output=4),
       dict(input=dict(s="ABCDE",k=1),output=2,hidden=True),dict(input=dict(s="BAAAB",k=2),output=5,hidden=True)]))

P.append(dict(id=1004, entry="longestOnes", params="nums: List[int], k: int", ret="int",
statement="""Binary array `nums`; you may flip at most `k` zeros to ones. Return the length of the longest run of consecutive 1s achievable.

**Example**
```
nums=[1,1,1,0,0,0,1,1,1,1,0], k=2 -> 6
```
*Google (2026, round 3): "x and y bottles in a row, split between two boxes under a condition" reduced to this window pattern.*""",
hints=["Window is valid while zeros inside <= k. Expand right, shrink left when it breaks."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def longestOnes(self, nums, k):
        l = zeros = best = 0
        for r, x in enumerate(nums):
            zeros += x == 0
            while zeros > k:
                zeros -= nums[l] == 0; l += 1
            best = max(best, r - l + 1)
        return best
""",
tests=[dict(input=dict(nums=[1,1,1,0,0,0,1,1,1,1,0],k=2),output=6),dict(input=dict(nums=[0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1],k=3),output=10),
       dict(input=dict(nums=[0,0,0],k=0),output=0),dict(input=dict(nums=[1,1,1],k=0),output=3,hidden=True)]))

P.append(dict(id=76, entry="minWindow", params="s: str, t: str", ret="str",
statement="""Return the smallest substring of `s` that contains every character of `t` (with multiplicity). Return `""` if none exists.

**Example**
```
s="ADOBECODEBANC", t="ABC" -> "BANC"
s="a", t="aa" -> ""
```
**Constraints:** 1 <= len(s), len(t) <= 10^5.""",
hints=["Need-count map + a 'formed' counter of satisfied characters. Expand right until formed == required, then shrink left while still valid, recording the best."],
complexity="O(|s| + |t|) time",
ref="""from collections import Counter
class Solution:
    def minWindow(self, s, t):
        need = Counter(t); missing = len(t); l = 0; best = (float('inf'), 0, 0)
        for r, ch in enumerate(s):
            if need[ch] > 0: missing -= 1
            need[ch] -= 1
            if missing == 0:
                while need[s[l]] < 0: need[s[l]] += 1; l += 1
                if r - l + 1 < best[0]: best = (r - l + 1, l, r)
                need[s[l]] += 1; missing += 1; l += 1
        return "" if best[0] == float('inf') else s[best[1]:best[2]+1]
""",
tests=[dict(input=dict(s="ADOBECODEBANC",t="ABC"),output="BANC"),dict(input=dict(s="a",t="a"),output="a"),dict(input=dict(s="a",t="aa"),output=""),
       dict(input=dict(s="aaflslflsldkalskaaa",t="aaa"),output="aaa",hidden=True),dict(input=dict(s="bba",t="ab"),output="ba",hidden=True)]))

P.append(dict(id=239, entry="maxSlidingWindow", params="nums: List[int], k: int", ret="List[int]",
statement="""Return the maximum of every contiguous window of size `k` as it slides left to right.

**Example**
```
nums=[1,3,-1,-3,5,3,6,7], k=3 -> [3,3,5,5,6,7]
```
**Constraints:** 1 <= k <= len(nums) <= 10^5.

*Microsoft (2026): "sliding window problems with max heap" - know both the heap (with lazy deletion) and the O(n) deque approach.*""",
hints=["Monotonic deque of indices with decreasing values; pop back while smaller than the new value; pop front when it leaves the window; front is the max."],
complexity="O(n) time, O(k) space",
ref="""from collections import deque
class Solution:
    def maxSlidingWindow(self, nums, k):
        dq = deque(); out = []
        for i, x in enumerate(nums):
            while dq and nums[dq[-1]] <= x: dq.pop()
            dq.append(i)
            if dq[0] <= i - k: dq.popleft()
            if i >= k - 1: out.append(nums[dq[0]])
        return out
""",
tests=[dict(input=dict(nums=[1,3,-1,-3,5,3,6,7],k=3),output=[3,3,5,5,6,7]),dict(input=dict(nums=[1],k=1),output=[1]),
       dict(input=dict(nums=[9,8,7,6],k=2),output=[9,8,7]),dict(input=dict(nums=[1,-1],k=1),output=[1,-1],hidden=True),
       dict(input=dict(nums=[4,4,4,4],k=3),output=[4,4],hidden=True)]))

P.append(dict(id=54, entry="spiralOrder", params="matrix: List[List[int]]", ret="List[int]",
statement="""Return all elements of an `m x n` matrix in clockwise spiral order starting from the top-left.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] -> [1,2,3,6,9,8,7,4,5]
[[1,2,3,4],[5,6,7,8],[9,10,11,12]] -> [1,2,3,4,8,12,11,10,9,5,6,7]
```""",
hints=["Maintain top/bottom/left/right bounds; traverse a side, shrink that bound, and re-check bounds before the bottom and left passes to avoid double-visiting."],
complexity="O(mn) time",
ref="""class Solution:
    def spiralOrder(self, matrix):
        out = []; t, b, l, r = 0, len(matrix)-1, 0, len(matrix[0])-1
        while t <= b and l <= r:
            for j in range(l, r+1): out.append(matrix[t][j])
            t += 1
            for i in range(t, b+1): out.append(matrix[i][r])
            r -= 1
            if t <= b:
                for j in range(r, l-1, -1): out.append(matrix[b][j])
                b -= 1
            if l <= r:
                for i in range(b, t-1, -1): out.append(matrix[i][l])
                l += 1
        return out
""",
tests=[dict(input=dict(matrix=[[1,2,3],[4,5,6],[7,8,9]]),output=[1,2,3,6,9,8,7,4,5]),
       dict(input=dict(matrix=[[1,2,3,4],[5,6,7,8],[9,10,11,12]]),output=[1,2,3,4,8,12,11,10,9,5,6,7]),
       dict(input=dict(matrix=[[7]]),output=[7]),dict(input=dict(matrix=[[1],[2],[3]]),output=[1,2,3],hidden=True),dict(input=dict(matrix=[[1,2],[3,4]]),output=[1,2,4,3],hidden=True)]))

P.append(dict(id=48, entry="rotate", params="matrix: List[List[int]]", ret="None",
statement="""Rotate an `n x n` matrix 90 degrees clockwise **in place**. Return nothing.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] -> [[7,4,1],[8,5,2],[9,6,3]]
```""",
hints=["Transpose (swap matrix[i][j] with matrix[j][i] for j > i), then reverse each row."],
complexity="O(n^2) time, O(1) space",
ref="""class Solution:
    def rotate(self, matrix):
        n = len(matrix)
        for i in range(n):
            for j in range(i+1, n): matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix: row.reverse()
""",
tests=[dict(input=dict(matrix=[[1,2,3],[4,5,6],[7,8,9]]),output=None,expect_arg=dict(matrix=[[7,4,1],[8,5,2],[9,6,3]])),
       dict(input=dict(matrix=[[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]),output=None,expect_arg=dict(matrix=[[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]])),
       dict(input=dict(matrix=[[1]]),output=None,expect_arg=dict(matrix=[[1]]),hidden=True)]))

P.append(dict(id=36, entry="isValidSudoku", params="board: List[List[str]]", ret="bool",
statement="""Given a partially filled 9x9 Sudoku board (digits `'1'-'9'` or `'.'`), return whether the filled cells are valid: no repeated digit in any row, column, or 3x3 box. Empty cells are ignored; the board need not be solvable.""",
hints=["One pass; for each digit record (row, d), (col, d), (box, d) in a set; a repeat means invalid. Box id = (r//3)*3 + c//3."],
complexity="O(81)",
ref="""class Solution:
    def isValidSudoku(self, board):
        seen = set()
        for r in range(9):
            for c in range(9):
                d = board[r][c]
                if d == '.': continue
                for key in ((r, d, 'r'), (c, d, 'c'), (r//3*3 + c//3, d, 'b')):
                    if key in seen: return False
                    seen.add(key)
        return True
""",
tests=[dict(input=dict(board=[["5","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]),output=True),
       dict(input=dict(board=[["8","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]),output=False),
       dict(input=dict(board=[[".",".",".",".","5",".",".","1","."],[".","4",".","3",".",".",".",".","."],[".",".",".",".",".","3",".",".","1"],["8",".",".",".",".",".",".","2","."],[".",".","2",".","7",".",".",".","."],[".","1","5",".",".",".",".",".","."],[".",".",".",".",".","2",".",".","."],[".","2",".","9",".",".",".",".","."],[".",".","4",".",".",".",".",".","."]]),output=False,hidden=True)]))

P.append(dict(id=189, entry="rotate", params="nums: List[int], k: int", ret="None",
statement="""Rotate the array to the right by `k` steps **in place** (k >= 0, may exceed the length). Return nothing.

**Example**
```
nums=[1,2,3,4,5,6,7], k=3 -> [5,6,7,1,2,3,4]
```""",
hints=["k %= n. Reverse whole array, then reverse first k, then reverse the rest - O(1) space."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def rotate(self, nums, k):
        n = len(nums); k %= n
        def rev(i, j):
            while i < j: nums[i], nums[j] = nums[j], nums[i]; i += 1; j -= 1
        rev(0, n-1); rev(0, k-1); rev(k, n-1)
""",
tests=[dict(input=dict(nums=[1,2,3,4,5,6,7],k=3),output=None,expect_arg=dict(nums=[5,6,7,1,2,3,4])),
       dict(input=dict(nums=[-1,-100,3,99],k=2),output=None,expect_arg=dict(nums=[3,99,-1,-100])),
       dict(input=dict(nums=[1,2],k=5),output=None,expect_arg=dict(nums=[2,1]),hidden=True)]))

P.append(dict(id=75, entry="sortColors", params="nums: List[int]", ret="None",
statement="""`nums` contains only 0, 1 and 2. Sort it in place in a **single pass** without using a library sort. Return nothing.

**Example**
```
[2,0,2,1,1,0] -> [0,0,1,1,2,2]
```""",
hints=["Dutch national flag: pointers lo (next 0 slot), mid (scanner), hi (next 2 slot). Swap 0s to lo, 2s to hi (don't advance mid after swapping with hi)."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def sortColors(self, nums):
        lo, mid, hi = 0, 0, len(nums)-1
        while mid <= hi:
            if nums[mid] == 0: nums[lo], nums[mid] = nums[mid], nums[lo]; lo += 1; mid += 1
            elif nums[mid] == 2: nums[mid], nums[hi] = nums[hi], nums[mid]; hi -= 1
            else: mid += 1
""",
tests=[dict(input=dict(nums=[2,0,2,1,1,0]),output=None,expect_arg=dict(nums=[0,0,1,1,2,2])),
       dict(input=dict(nums=[2,0,1]),output=None,expect_arg=dict(nums=[0,1,2])),
       dict(input=dict(nums=[1]),output=None,expect_arg=dict(nums=[1]),hidden=True),dict(input=dict(nums=[2,2,1,1,0,0]),output=None,expect_arg=dict(nums=[0,0,1,1,2,2]),hidden=True)]))

P.append(dict(id=26, entry="removeDuplicates", params="nums: List[int]", ret="int",
statement="""`nums` is sorted. Remove duplicates **in place** so each value appears once, keeping relative order. Return `k`, the number of unique values; the first `k` slots of `nums` must hold them. Content beyond `k` is ignored.

**Example**
```
[1,1,2] -> 2, nums[:2] == [1,2]
[0,0,1,1,1,2,2,3,3,4] -> 5, nums[:5] == [0,1,2,3,4]
```""",
hints=["Read/write pointers: write index advances only when a new value appears."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def removeDuplicates(self, nums):
        w = 0
        for x in nums:
            if w == 0 or nums[w-1] != x: nums[w] = x; w += 1
        return w
""",
tests=[dict(input=dict(nums=[1,1,2]),output=2,expect_arg=dict(nums=[1,2]),k_prefix=True),
       dict(input=dict(nums=[0,0,1,1,1,2,2,3,3,4]),output=5,expect_arg=dict(nums=[0,1,2,3,4]),k_prefix=True),
       dict(input=dict(nums=[7]),output=1,expect_arg=dict(nums=[7]),k_prefix=True,hidden=True)]))

P.append(dict(id=283, entry="moveZeroes", params="nums: List[int]", ret="None",
statement="""Move all zeros to the end of `nums` **in place** while keeping the relative order of the non-zero elements. Return nothing.

**Example**
```
[0,1,0,3,12] -> [1,3,12,0,0]
```""",
hints=["Write pointer for non-zeros; swap so that you keep order and still do one pass."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def moveZeroes(self, nums):
        w = 0
        for r in range(len(nums)):
            if nums[r] != 0:
                nums[w], nums[r] = nums[r], nums[w]; w += 1
""",
tests=[dict(input=dict(nums=[0,1,0,3,12]),output=None,expect_arg=dict(nums=[1,3,12,0,0])),
       dict(input=dict(nums=[0]),output=None,expect_arg=dict(nums=[0])),dict(input=dict(nums=[1,0,1]),output=None,expect_arg=dict(nums=[1,1,0]),hidden=True)]))

P.append(dict(id=347, entry="topKFrequent", params="nums: List[int], k: int", ret="List[int]", compare="unordered",
statement="""Return the `k` most frequent elements of `nums` (any order). The answer is guaranteed unique.

**Example**
```
nums=[1,1,1,2,2,3], k=2 -> [1,2]
```
*Apple (2026) asked this and wanted two approaches - heap and bucket sort.*""",
hints=["Count with a dict. Heap of size k -> O(n log k).", "Bucket sort by frequency (index = count) -> O(n)."],
complexity="O(n) with buckets, O(n log k) with a heap",
ref="""from collections import Counter
class Solution:
    def topKFrequent(self, nums, k):
        cnt = Counter(nums); buckets = [[] for _ in range(len(nums)+1)]
        for x, c in cnt.items(): buckets[c].append(x)
        out = []
        for c in range(len(buckets)-1, 0, -1):
            out.extend(buckets[c])
            if len(out) >= k: return out[:k]
        return out
""",
tests=[dict(input=dict(nums=[1,1,1,2,2,3],k=2),output=[1,2]),dict(input=dict(nums=[1],k=1),output=[1]),
       dict(input=dict(nums=[4,4,4,5,5,6,6,6,6],k=1),output=[6]),dict(input=dict(nums=[1,2,1,2,1,2,3,1,3,2],k=2),output=[1,2],hidden=True)]))

P.append(dict(id=215, entry="findKthLargest", params="nums: List[int], k: int", ret="int",
statement="""Return the k-th largest element of `nums` (in sorted order, not the k-th distinct). Can you do better than sorting?

**Example**
```
nums=[3,2,1,5,6,4], k=2 -> 5
nums=[3,2,3,1,2,4,5,5,6], k=4 -> 4
```
*Meta tags this at 87.5% frequency; be ready to discuss heap vs. quickselect trade-offs.*""",
hints=["Min-heap of size k: O(n log k).", "Quickselect: average O(n), worst O(n^2) unless you randomise the pivot."],
complexity="O(n) average (quickselect) or O(n log k) (heap)",
ref="""import random
class Solution:
    def findKthLargest(self, nums, k):
        k = len(nums) - k
        lo, hi = 0, len(nums)-1
        while True:
            p = nums[random.randint(lo, hi)]
            i, j = lo, hi
            while i <= j:
                while nums[i] < p: i += 1
                while nums[j] > p: j -= 1
                if i <= j: nums[i], nums[j] = nums[j], nums[i]; i += 1; j -= 1
            if k <= j: hi = j
            elif k >= i: lo = i
            else: return nums[k]
""",
tests=[dict(input=dict(nums=[3,2,1,5,6,4],k=2),output=5),dict(input=dict(nums=[3,2,3,1,2,4,5,5,6],k=4),output=4),
       dict(input=dict(nums=[1],k=1),output=1),dict(input=dict(nums=[7,7,7,7],k=3),output=7,hidden=True),
       dict(input=dict(nums=[-1,2,0],k=3),output=-1,hidden=True)]))

P.append(dict(id=14, entry="longestCommonPrefix", params="strs: List[str]", ret="str",
statement="""Return the longest common prefix of all strings in `strs`, or `""` if there is none.

**Example**
```
["flower","flow","flight"] -> "fl"
["dog","racecar","car"] -> ""
```
*Apple (L4, 2026) asked this directly. Tagged by all five companies.*""",
hints=["Vertical scan: compare column j across all words until a mismatch or a word ends.", "Alternative: sort and compare only first and last."],
complexity="O(S) where S = total characters",
ref="""class Solution:
    def longestCommonPrefix(self, strs):
        if not strs: return ""
        for j, ch in enumerate(strs[0]):
            for s in strs[1:]:
                if j >= len(s) or s[j] != ch: return strs[0][:j]
        return strs[0]
""",
tests=[dict(input=dict(strs=["flower","flow","flight"]),output="fl"),dict(input=dict(strs=["dog","racecar","car"]),output=""),
       dict(input=dict(strs=["a"]),output="a"),dict(input=dict(strs=["ab","a"]),output="a",hidden=True),dict(input=dict(strs=["",""]),output="",hidden=True)]))

P.append(dict(id=151, entry="reverseWords", params="s: str", ret="str",
statement="""Reverse the order of words in `s`. Words are separated by one or more spaces; the result must have single spaces and no leading/trailing spaces.

**Example**
```
"the sky is blue" -> "blue is sky the"
"  hello world  " -> "world hello"
"a good   example" -> "example good a"
```
Follow-up (asked in interviews): do it in place on a character array with O(1) extra space.""",
hints=["Python one-liner is fine to start; then implement the in-place version: reverse whole string, then reverse each word, then squeeze spaces."],
complexity="O(n)",
ref="""class Solution:
    def reverseWords(self, s):
        return " ".join(reversed(s.split()))
""",
tests=[dict(input=dict(s="the sky is blue"),output="blue is sky the"),dict(input=dict(s="  hello world  "),output="world hello"),
       dict(input=dict(s="a good   example"),output="example good a"),dict(input=dict(s="x"),output="x",hidden=True)]))

P.append(dict(id=55, entry="canJump", params="nums: List[int]", ret="bool",
statement="""You start at index 0; `nums[i]` is the maximum jump length from `i`. Return whether you can reach the last index.

**Example**
```
[2,3,1,1,4] -> True
[3,2,1,0,4] -> False
```""",
hints=["Greedy: track the farthest reachable index; if i > farthest you are stuck."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def canJump(self, nums):
        far = 0
        for i, x in enumerate(nums):
            if i > far: return False
            far = max(far, i + x)
        return True
""",
tests=[dict(input=dict(nums=[2,3,1,1,4]),output=True),dict(input=dict(nums=[3,2,1,0,4]),output=False),dict(input=dict(nums=[0]),output=True),
       dict(input=dict(nums=[1,0,1]),output=False,hidden=True),dict(input=dict(nums=[2,0,0]),output=True,hidden=True)]))

P.append(dict(id=621, entry="leastInterval", params="tasks: List[str], n: int", ret="int",
statement="""Each task (a letter) takes one time unit; identical tasks must be at least `n` units apart. The CPU may idle. Return the minimum total time to finish all tasks.

**Example**
```
tasks=["A","A","A","B","B","B"], n=2 -> 8    (A B _ A B _ A B)
tasks=["A","A","A","B","B","B"], n=0 -> 6
```""",
hints=["Formula: let f = max frequency, m = number of tasks with frequency f. Answer = max(len(tasks), (f-1)*(n+1) + m).", "Or simulate with a max-heap + cooldown queue (what interviewers usually want you to explain)."],
complexity="O(n) with the formula",
ref="""from collections import Counter
class Solution:
    def leastInterval(self, tasks, n):
        cnt = Counter(tasks); f = max(cnt.values()); m = sum(1 for v in cnt.values() if v == f)
        return max(len(tasks), (f-1)*(n+1) + m)
""",
tests=[dict(input=dict(tasks=["A","A","A","B","B","B"],n=2),output=8),dict(input=dict(tasks=["A","A","A","B","B","B"],n=0),output=6),
       dict(input=dict(tasks=["A","A","A","A","A","A","B","C","D","E","F","G"],n=2),output=16),dict(input=dict(tasks=["A","B","C","A"],n=3),output=5,hidden=True)]))

P.append(dict(id=31, entry="nextPermutation", params="nums: List[int]", ret="None",
statement="""Rearrange `nums` **in place** into the lexicographically next greater permutation. If none exists (array is descending), rearrange into the smallest (ascending). Return nothing.

**Example**
```
[1,2,3] -> [1,3,2]
[3,2,1] -> [1,2,3]
[1,1,5] -> [1,5,1]
```""",
hints=["Find the rightmost i with nums[i] < nums[i+1]; swap it with the smallest element to its right that is larger; reverse the suffix after i."],
complexity="O(n) time, O(1) space",
ref="""class Solution:
    def nextPermutation(self, nums):
        i = len(nums) - 2
        while i >= 0 and nums[i] >= nums[i+1]: i -= 1
        if i >= 0:
            j = len(nums) - 1
            while nums[j] <= nums[i]: j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        nums[i+1:] = nums[i+1:][::-1]
""",
tests=[dict(input=dict(nums=[1,2,3]),output=None,expect_arg=dict(nums=[1,3,2])),dict(input=dict(nums=[3,2,1]),output=None,expect_arg=dict(nums=[1,2,3])),
       dict(input=dict(nums=[1,1,5]),output=None,expect_arg=dict(nums=[1,5,1])),dict(input=dict(nums=[1,3,2]),output=None,expect_arg=dict(nums=[2,1,3]),hidden=True)]))

P.append(dict(id=1762, entry="findBuildings", params="heights: List[int]", ret="List[int]",
statement="""Buildings stand in a row; the ocean is to the **right** of the last one. Building `i` has an ocean view iff every building to its right is strictly shorter. Return the indices with a view in increasing order.

**Example**
```
[4,2,3,1] -> [0,2,3]
[4,3,2,1] -> [0,1,2,3]
[1,3,2,4] -> [3]
```
*Meta phone-screen staple (often paired with Lowest Common Ancestor).*""",
hints=["Scan from the right keeping the running max; or a monotonic stack from the left."],
complexity="O(n) time",
ref="""class Solution:
    def findBuildings(self, heights):
        out = []; mx = -1
        for i in range(len(heights)-1, -1, -1):
            if heights[i] > mx: out.append(i); mx = heights[i]
        return out[::-1]
""",
tests=[dict(input=dict(heights=[4,2,3,1]),output=[0,2,3]),dict(input=dict(heights=[4,3,2,1]),output=[0,1,2,3]),
       dict(input=dict(heights=[1,3,2,4]),output=[3]),dict(input=dict(heights=[2,2,2]),output=[2],hidden=True)]))

P.append(dict(id=408, entry="validWordAbbreviation", params="word: str, abbr: str", ret="bool",
statement="""An abbreviation replaces some **non-adjacent, non-empty** substrings of `word` with their lengths (no leading zeros). Return whether `abbr` is a valid abbreviation of `word`.

**Example**
```
word="internationalization", abbr="i12iz4n" -> True
word="apple", abbr="a2e" -> False
word="a", abbr="01" -> False   (leading zero)
word="hi", abbr="1" -> False
```
*The #1 Meta-tagged problem of the last six months (100% frequency).*""",
hints=["Two pointers i (word), j (abbr). On a digit: reject leading zero, parse the full number, advance i by it. On a letter: must match. End: both pointers at their ends."],
complexity="O(n + m) time",
ref="""class Solution:
    def validWordAbbreviation(self, word, abbr):
        i = j = 0
        while j < len(abbr):
            if abbr[j].isdigit():
                if abbr[j] == '0': return False
                num = 0
                while j < len(abbr) and abbr[j].isdigit(): num = num*10 + int(abbr[j]); j += 1
                i += num
            else:
                if i >= len(word) or word[i] != abbr[j]: return False
                i += 1; j += 1
        return i == len(word)
""",
tests=[dict(input=dict(word="internationalization",abbr="i12iz4n"),output=True),dict(input=dict(word="apple",abbr="a2e"),output=False),
       dict(input=dict(word="a",abbr="01"),output=False),dict(input=dict(word="hi",abbr="1"),output=False),
       dict(input=dict(word="substitution",abbr="s10n"),output=True,hidden=True),dict(input=dict(word="substitution",abbr="s55n"),output=False,hidden=True),
       dict(input=dict(word="word",abbr="4"),output=True,hidden=True)]))

P.append(dict(id=1249, entry="minRemoveToMakeValid", params="s: str", ret="str",
statement="""Remove the minimum number of parentheses from `s` (lowercase letters and `(` `)`) so the result is valid. Return any valid result.

**Example**
```
"lee(t(c)o)de)" -> "lee(t(c)o)de"   (other answers accepted)
"a)b(c)d" -> "ab(c)d"
"))((" -> ""
```
*Meta 6-month frequency 87.5%.*""",
hints=["Pass 1: stack of '(' indices; a ')' with empty stack is marked for removal. Leftover '(' in the stack are removed too.", "Or two-pass counting: left-to-right drop extra ')', right-to-left drop extra '('."],
complexity="O(n) time",
ref="""class Solution:
    def minRemoveToMakeValid(self, s):
        s = list(s); st = []
        for i, ch in enumerate(s):
            if ch == '(': st.append(i)
            elif ch == ')':
                if st: st.pop()
                else: s[i] = ''
        for i in st: s[i] = ''
        return ''.join(s)
""",
tests=[dict(input=dict(s="lee(t(c)o)de)"),output=["lee(t(c)o)de","lee(t(c)ode)","lee(t(co)de)"],compare="any_of"),
       dict(input=dict(s="a)b(c)d"),output="ab(c)d"),dict(input=dict(s="))(("),output=""),
       dict(input=dict(s="(a(b(c)d)"),output=["a(b(c)d)","(ab(c)d)","(a(bc)d)"],compare="any_of",hidden=True),dict(input=dict(s="abc"),output="abc",hidden=True)]))

P.append(dict(id=1570, entry="dotProduct", kind="class",
statement="""Implement class `SparseVector(nums)` with method `dotProduct(vec)` returning the dot product with another `SparseVector`. Vectors are mostly zeros and can be huge - store them efficiently.

**Example**
```
v1 = SparseVector([1,0,0,2,3]); v2 = SparseVector([0,3,0,4,0])
v1.dotProduct(v2) -> 8      (2*4)
```
The harness calls: `SparseVector(nums1)`, then `dotProduct` with a second `SparseVector(nums2)` built from the given list.

*Meta / Apple favourite. Discuss: dict of index->value vs. sorted list of (index, value) pairs with two pointers (better when both are sparse and you must avoid hashing).*""",
hints=["Store only non-zero (index, value). Iterate the smaller one and look up in the other."],
complexity="O(min(nnz)) with dict",
template="""class SparseVector:
    def __init__(self, nums: List[int]):
        pass

    def dotProduct(self, vec: "SparseVector") -> int:
        pass
""",
ref="""class SparseVector:
    def __init__(self, nums):
        self.d = {i: x for i, x in enumerate(nums) if x}
    def dotProduct(self, vec):
        a, b = (self.d, vec.d) if len(self.d) < len(vec.d) else (vec.d, self.d)
        return sum(v * b[i] for i, v in a.items() if i in b)
""",
tests=[dict(input=dict(ops=["SparseVector","dotProduct"],args=[[[1,0,0,2,3]],[{"__sparse__":[0,3,0,4,0]}]]),output=[None,8]),
       dict(input=dict(ops=["SparseVector","dotProduct"],args=[[[0,1,0,0,0]],[{"__sparse__":[0,0,0,0,2]}]]),output=[None,0]),
       dict(input=dict(ops=["SparseVector","dotProduct"],args=[[[0,1,0,0,2,0,0]],[{"__sparse__":[1,0,0,0,3,0,4]}]]),output=[None,6],hidden=True)]))
