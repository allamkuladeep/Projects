# Split a number into powers of two with x & -x
**Easy** · Bit Manipulation — isolate the lowest set bit, peel it off, repeat
## Goal
Return the distinct powers of two that sum to `x`, smallest first. Practise the lowbit trick
`x & -x`, the same step a Fenwick tree uses to jump between nodes.
## Contract
`power_decomposition(x: int) -> List[int]`
- Return the powers of two in increasing order; their sum is `x`.
- Aim for one loop iteration per set bit, not per bit position.
## Edge cases
- `x = 0` returns `[]`.
- A power of two returns a single-element list.
## Examples
`x = 13` → `[1, 4, 8]`. `13 = 0b1101`; `13 & -13 = 1`, then `12 & -12 = 4`, then `8 & -8 = 8`.
`x = 0` → `[]`.
## Constraints
- `0 <= x < 2^60`
## Target complexity
Time O(popcount(x)), space O(popcount(x)).
