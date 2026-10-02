# Top k frequent values

**Medium** · Top-K / Kth element — size-k min-heap keyed by frequency

## Goal
Return the `k` most frequent distinct values of `nums`.
Practise top-k selection with `heapq` over a frequency map: the heap never holds more than `k` candidates.

## Contract
`top_k_frequent(nums: List[int], k: int) -> List[int]`
- `1 <= k <=` number of distinct values.
- Order the result by frequency, highest first; values with equal frequency go smaller value first. This makes the answer unique.

## Edge cases
- One distinct value.
- `k` equal to the number of distinct values (every value is returned, in the required order).
- Ties in frequency, including at the k-th place: the smaller value wins.
- Negative values.

## Examples
`nums = [1, 1, 1, 2, 2, 3], k = 2` → `[1, 2]` (counts 3, 2, 1).
`nums = [4, 4, 6, 6, 5], k = 2` → `[4, 6]` (4 and 6 both appear twice; 4 is smaller, so it comes first).

## Constraints
- `1 <= len(nums) <= 20000`
- `-10^4 <= nums[i] <= 10^4`

## Target complexity
Time O(n + d log k) for d distinct values, space O(d).
