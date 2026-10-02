# All subsets by enumerating bitmasks
**Medium** · Bit Manipulation — every integer in [0, 2^n) is a subset
## Goal
Return every subset of the distinct values in `nums`. Practise iterative subset enumeration with
bitmasks instead of recursion.
## Contract
`subsets(nums: List[int]) -> List[List[int]]`
- Return all `2^n` subsets, each exactly once.
- The order of the subsets, and of values inside a subset, does not matter.
## Edge cases
- Empty `nums` returns `[[]]`.
- The empty subset and the full set are both included.
## Examples
`nums = [1, 2, 3]` → `[[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]` (mask `0b101` is `[1, 3]`).
`nums = [0]` → `[[], [0]]`.
## Constraints
- `0 <= len(nums) <= 12`, values distinct
- `-100 <= nums[i] <= 100`
## Target complexity
Time O(n 2^n), space O(n 2^n) for the output.
