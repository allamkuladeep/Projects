# 560. Subarray Sum Equals K

**Medium** · Arrays & Hashing → *Prefix Sum + HashMap*

Return the number of **contiguous** subarrays whose elements sum to exactly `k`.

**Example**
```
nums = [1,1,1], k = 2 -> 2
nums = [1,2,3], k = 3 -> 2      ([1,2] and [3])
```
**Constraints:** 1 <= len(nums) <= 2*10^4, -1000 <= nums[i] <= 1000, -10^7 <= k <= 10^7. Negative numbers are allowed, so sliding window does **not** work.
