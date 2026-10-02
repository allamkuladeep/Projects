# Count any digit d in 1..n

**Hard** · Digit DP — add a `started` flag so leading zeros are not counted

## Goal
Return how many times digit `d` appears when writing every integer from `1` to `n`.
The twist: for `d == 0`, the padding zeros of shorter numbers must be ignored, so the state gains a `started` flag.

## Contract
`count_digit(n: int, d: int) -> int`

- `0 <= d <= 9`; numbers are written without leading zeros.

## Edge cases
- `n == 0` returns `0` (the range 1..0 is empty).
- `d == 0` (only non-leading zeros count, e.g. `100` has two).
- Powers of ten and all-nines.

## Examples
`n = 13, d = 1` → `6`.

`n = 100, d = 0` → `11` (`10, 20, ..., 90` give 9, and `100` gives 2).

## Constraints
- `0 <= n < 10^12`, `0 <= d <= 9`

## Target complexity
Time O(D^2 * 10), space O(D^2).
