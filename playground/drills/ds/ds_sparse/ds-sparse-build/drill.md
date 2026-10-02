# Build a range-minimum sparse table

**Easy** · Sparse table — `table[k][i]` is the minimum of the window of length `2^k` starting at `i`

## Goal
Build the full sparse table for range-minimum queries and return it, row by row.

## Contract
`build_sparse_table(nums: List[int]) -> List[List[int]]`

- Row `0` is a copy of `nums`.
- For `k >= 1` with `2^k <= n`: row `k` has `n - 2^k + 1` entries, `table[k][i] = min(nums[i : i + 2^k])`.
- Return the rows `0, 1, ..., floor(log2(n))`. For `n == 0` return `[]`.

## Edge cases
- Empty list (`[]`) and a single element (`[[x]]`).
- Lengths that are exact powers of two (the last row has one entry).
- Duplicates and negative values.

## Examples
`nums = [4, 6, 1, 5, 7, 3]` → `[[4, 6, 1, 5, 7, 3], [4, 1, 1, 5, 3], [1, 1, 1]]`.
Row 1 takes the min of each adjacent pair; row 2 combines two row-1 entries that are 2 apart, covering windows of 4.

## Constraints
- `0 <= n <= 3000`, `-10^9 <= nums[i] <= 10^9`

## Target complexity
Time O(n log n), space O(n log n).
