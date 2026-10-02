# Zigzag conversion
**Medium** · String processing & simulation — simulate the row index bouncing between 0 and R-1
## Goal
Write `s` in a zigzag over `num_rows` rows (down the rows, then diagonally back up, repeat) and
return the rows read left to right, top to bottom. Practise row-buffer simulation.
## Contract
`convert(s: str, num_rows: int) -> str`
## Edge cases
- `num_rows = 1` or `num_rows >= len(s)` returns `s` unchanged.
- Empty `s` returns `""`.
## Examples
`s = "PAYPALISHIRING", num_rows = 3` → `"PAHNAPLSIIGYIR"`.
```
P   A   H   N
A P L S I I G
Y   I   R
```
`s = "AB", num_rows = 1` → `"AB"`.
## Constraints
- `0 <= len(s) <= 3000`, uppercase and lowercase letters
- `1 <= num_rows <= 1000`
## Target complexity
Time O(n), space O(n).
