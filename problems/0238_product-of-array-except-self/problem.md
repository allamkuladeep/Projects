# 238. Product of Array Except Self

**Medium** · Arrays & Hashing → *Prefix Sum + HashMap*

Return an array `answer` where `answer[i]` is the product of every element of `nums` except `nums[i]`. Do it in O(n) **without using division**.

**Example**
```
[1,2,3,4] -> [24,12,8,6]
[-1,1,0,-3,3] -> [0,0,9,0,0]
```
**Constraints:** 2 <= len(nums) <= 10^5, the product of any prefix/suffix fits in a 32-bit int.
