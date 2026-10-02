# Enumerate all submasks of a mask
**Medium** · Bit Manipulation — the (s - 1) & mask step
## Goal
Return every submask of `mask` (every `s` with `s & mask == s`) in strictly decreasing order.
The twist: jump straight from one submask to the next with `s = (s - 1) & mask`, skipping all
non-submask integers. This is the inner loop of subset DP over masks.
## Contract
`submasks(mask: int) -> List[int]`
- Decreasing order, starting with `mask` itself and ending with `0`.
## Edge cases
- `mask = 0` returns `[0]`.
- A single set bit returns `[mask, 0]`.
## Examples
`mask = 5` → `[5, 4, 1, 0]` (`101, 100, 001, 000`).
`mask = 0` → `[0]`.
## Constraints
- `0 <= mask < 2^30` with at most 14 set bits
## Target complexity
Time O(2^popcount(mask)), space O(2^popcount(mask)) for the output.
