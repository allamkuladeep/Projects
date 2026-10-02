# Count set bits for every number 0..n
**Easy** · Bit Manipulation — popcount via the n & (n - 1) recurrence
## Goal
Return `ans` of length `n + 1` where `ans[i]` is the number of 1-bits of `i`. Practise popcount with
Kernighan's step `i & (i - 1)`, turned into an O(1)-per-entry recurrence.
## Contract
`count_bits(n: int) -> List[int]`
- `ans[i]` = number of set bits in `i`, for `0 <= i <= n`.
## Edge cases
- `n = 0` returns `[0]`.
- Powers of two have exactly one set bit.
## Examples
`n = 5` → `[0, 1, 1, 2, 1, 2]` (`0, 1, 10, 11, 100, 101` in binary).
`n = 0` → `[0]`.
## Constraints
- `0 <= n <= 5000`
## Target complexity
Time O(n), space O(n).
