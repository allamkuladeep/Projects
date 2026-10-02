# Sort colors in one pass (Dutch national flag)
**Medium** · Sorting & custom comparators — 3-way partition with three pointers
## Goal
`nums` contains only `0`, `1` and `2`. Sort it in place in a single pass with O(1) extra space.
The mutated list is checked; the return value is ignored.
The twist: counting would need two passes; the Dutch-flag partition does it in one.
## Contract
`sort_colors(nums: List[int]) -> None`
- Mutate `nums`; do not rebind it. Do not call `sorted()` or `list.sort()`.
## Edge cases
- Empty list; one element.
- Only one or two of the three colours present.
## Examples
`nums = [2, 0, 2, 1, 1, 0]` becomes `[0, 0, 1, 1, 2, 2]`.
`nums = [1]` stays `[1]`.
## Constraints
- `0 <= len(nums) <= 5000`, `nums[i]` in `{0, 1, 2}`
## Target complexity
Time O(n), space O(1).
