# Longest happy prefix
**Hard** · String matching / rolling hash — the last prefix-function value is the longest border
## Goal
Return the longest proper prefix of `s` that is also a suffix of `s` (`""` if none).
The twist: you only need the last entry of the prefix function, but computing it needs the whole table.
## Contract
`longest_happy_prefix(s: str) -> str`
- "Proper" means the prefix is shorter than `s`; prefix and suffix may overlap.
## Edge cases
- A single character returns `""`.
- Overlapping borders such as `"ababab"` → `"abab"`.
## Examples
`s = "level"` → `"l"`.
`s = "ababab"` → `"abab"`.
## Constraints
- `1 <= len(s) <= 5000`, lowercase letters
## Target complexity
Time O(n), space O(n).
