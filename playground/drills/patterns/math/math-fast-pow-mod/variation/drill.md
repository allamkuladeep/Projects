# n-th Fibonacci number mod 1e9+7 by matrix power
**Medium** · Math / Number handling — square-and-multiply on 2x2 matrices
## Goal
Return `F(n) mod 1000000007` where `F(0) = 0`, `F(1) = 1`, `F(n) = F(n-1) + F(n-2)`.
The twist: `n` is up to `2^60`, so iterate over the bits of `n` and raise the matrix `[[1, 1], [1, 0]]`
to the `n`-th power by repeated squaring.
## Contract
`fib_mod(n: int) -> int`
## Edge cases
- `n = 0` returns `0`; `n = 1` returns `1`.
## Examples
`n = 10` → `55`.
`n = 50` → `586268941` (`F(50) = 12586269025`).
## Constraints
- `0 <= n < 2^60`
## Target complexity
Time O(log n), space O(1).
