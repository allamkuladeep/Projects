# Alien dictionary

**Hard** · Topological Sort (Kahn / DFS colors) — build the graph from adjacent words, then topological sort

## Goal
The words are sorted in an unknown alphabet. Return any letter order consistent with them, or `""` if none exists.
Practise the "build the graph first" step: each adjacent pair yields at most one ordering constraint.

## Contract
`alien_order(words: List[str]) -> str`
- Return a string containing every letter that appears in `words` exactly once, in an order consistent with the sorting. Any valid order is accepted.
- Return `""` if the words cannot be sorted under any alphabet.

## Edge cases
- A word followed by its proper prefix makes the input invalid.
- Letters with no constraints can go anywhere.
- Contradicting pairs (`z < x` and `x < z`) make the input invalid.

## Examples
`words = ["wrt","wrf","er","ett","rftt"]` â†’ `"wertf"`.
`words = ["z","x","z"]` â†’ `""`.

## Constraints
- `1 <= len(words) <= 1000`, `1 <= len(words[i]) <= 6`, lowercase letters

## Target complexity
Time O(total length + 26^2), space O(26^2).
