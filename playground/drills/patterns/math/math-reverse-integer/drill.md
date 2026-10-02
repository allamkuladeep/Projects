# Reverse the digits of a 32-bit integer
**Medium** · Math / Number handling — digit peeling with an overflow guard
## Goal
Reverse the decimal digits of `x`, keeping its sign. If the reversed value does not fit in a signed
32-bit integer, return `0`. Practise digit extraction with `divmod` and range checks.
## Contract
`reverse_int(x: int) -> int`
- Leading zeros of the reversed number disappear (`120` → `21`).
- Return `0` when the result is outside `[-2^31, 2^31 - 1]`.
## Edge cases
- `x = 0` returns `0`.
- Negative numbers keep the minus sign.
- Ten-digit inputs can overflow when reversed.
## Examples
`x = 123` → `321`.
`x = 1534236469` → `0` (the reverse `9646324351` exceeds `2^31 - 1`).
## Constraints
- `-2^31 <= x <= 2^31 - 1`
## Target complexity
Time O(digits), space O(1).
