# 26. Remove Duplicates from Sorted Array

**Easy** · Two Pointers & Sliding Window → *Read/Write pointers (in-place)*

`nums` is sorted. Remove duplicates **in place** so each value appears once, keeping relative order. Return `k`, the number of unique values; the first `k` slots of `nums` must hold them. Content beyond `k` is ignored.

**Example**
```
[1,1,2] -> 2, nums[:2] == [1,2]
[0,0,1,1,1,2,2,3,3,4] -> 5, nums[:5] == [0,1,2,3,4]
```
