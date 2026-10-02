# Integer square root by binary search
**Easy** · Math / Number handling — binary search on the answer r with r * r <= x
## Goal
Return `floor(sqrt(x))` using only integer arithmetic. Practise binary searching a monotone
predicate over the answer space.
## Contract
`int_sqrt(x: int) -> int`
- Do not use `math.sqrt`, `math.isqrt` or `** 0.5`; floats lose precision for large `x`.
## Edge cases
- `x = 0` returns `0`; `x = 1` returns `1`.
- Perfect squares return their exact root; others round down.
## Examples
`x = 8` → `2` (`2 * 2 = 4 <= 8 < 9 = 3 * 3`).
`x = 2^62` → `2^31 = 2147483648`.
## Constraints
- `0 <= x <= 2^62`
## Target complexity
Time O(log x), space O(1).
