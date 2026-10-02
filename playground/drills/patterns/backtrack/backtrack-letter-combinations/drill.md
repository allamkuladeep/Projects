# Letter combinations of a phone number

**Medium** · Subsets / Permutations / Combinations — one decision per position, fixed depth

## Goal
Each digit `2`-`9` maps to letters as on a phone keypad (`2: abc, 3: def, 4: ghi, 5: jkl, 6: mno, 7: pqrs, 8: tuv, 9: wxyz`). Return every string formed by picking one letter per digit.
Practise the fixed-depth backtracking tree: depth = position, branches = that digit's letters.

## Contract
`letter_combinations(digits: str) -> List[str]`
- `digits` contains only `2`-`9`.
- The order of the strings does not matter.

## Edge cases
- Empty `digits` returns `[]`.
- Digits `7` and `9` have four letters.
- Repeated digits (`"22"` gives `aa`, `ab`, ...).

## Examples
`digits = "23"` → `["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]`.
`digits = ""` → `[]`.

## Constraints
- `0 <= len(digits) <= 6`

## Target complexity
Time O(n * 4^n), space O(n) besides the output.
