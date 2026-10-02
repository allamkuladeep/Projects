# Sort by frequency, ties by value descending
**Easy** · Sorting & custom comparators — a composite sort key
## Goal
Return `nums` sorted by how often each value occurs (rarest first); values with the same frequency
go in decreasing order.
The twist: one tuple key `(frequency, -value)` encodes both rules.
## Contract
`frequency_sort(nums: List[int]) -> List[int]`
## Edge cases
- Empty list returns `[]`.
- All values distinct: plain descending order.
- Negative values.
## Examples
`nums = [1, 1, 2, 2, 2, 3]` → `[3, 1, 1, 2, 2, 2]`.
`nums = [2, 3, 1, 3, 2]` → `[1, 3, 3, 2, 2]` (`2` and `3` both occur twice; `3` is larger so it goes first).
## Constraints
- `0 <= len(nums) <= 3000`
- `-100 <= nums[i] <= 100`
## Target complexity
Time O(n log n), space O(n).
