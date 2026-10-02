# Palindrome partitioning

**Medium** · Constraint backtracking (board / string) — cut positions constrained by a palindrome test

## Goal
Split `s` into pieces so that every piece is a palindrome. Return every such split.
Practise string backtracking: the choice at each step is where the next cut goes, and the constraint prunes the branch.

## Contract
`partition(s: str) -> List[List[str]]`
- Each answer lists the pieces left to right (that order matters); the order of the answers does not.

## Edge cases
- One character: `[[s]]`.
- All characters equal: `2^(n-1)` splits.
- No palindrome longer than one character: only the all-singles split.

## Examples
`s = "aab"` → `[["a", "a", "b"], ["aa", "b"]]`.
`s = "a"` → `[["a"]]`.

## Constraints
- `1 <= len(s) <= 12`, lowercase letters

## Target complexity
Time O(n * 2^n), space O(n) besides the output.
