# Set, clear, toggle and test single bits
**Easy** · Bit Manipulation — one mask `1 << i`, four operators
## Goal
Start from the integer `x` and apply each operation in `ops` in order. Practise the four single-bit
primitives every bit trick is built from.
## Contract
`bit_ops(x: int, ops: List[List]) -> List[int]`
- Each op is `[name, i]` with `name` one of `"set"`, `"clear"`, `"toggle"`, `"test"` and `0 <= i <= 30`.
- `set`, `clear`, `toggle` update `x` and append the new value of `x`.
- `test` leaves `x` unchanged and appends `1` if bit `i` is set, else `0`.
## Edge cases
- Empty `ops` returns `[]`.
- Setting a bit that is already set (or clearing a bit that is already clear) leaves `x` unchanged.
- `x` may be `0`.
## Examples
`x = 5, ops = [["test", 0], ["set", 1], ["clear", 0], ["toggle", 3], ["test", 2]]` → `[1, 7, 6, 14, 1]`.
`5 = 0b101`: bit 0 is set (1); set bit 1 gives `0b111 = 7`; clear bit 0 gives `6`; toggle bit 3 gives `14 = 0b1110`; bit 2 of 14 is set (1).
`x = 0, ops = []` → `[]`.
## Constraints
- `0 <= x < 2^31`
- `0 <= len(ops) <= 2000`, `0 <= i <= 30`
## Target complexity
Time O(len(ops)), space O(len(ops)).
