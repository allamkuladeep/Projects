# Partition labels

**Medium** · Greedy — extend the current part to the last occurrence of every letter in it

## Goal
Split `s` into as many parts as possible so that each letter appears in at most one part. Return the part sizes in order.
Practise the "close as early as allowed" greedy: a part can end only once it contains the last copy of every letter it uses.

## Contract
`partition_labels(s: str) -> List[int]`
- `s` is lowercase letters; the sizes sum to `len(s)`.

## Edge cases
- One character: `[1]`.
- All distinct letters: every part has size 1.
- The first letter also appears last: one part.

## Examples
`s = "ababcbacadefegdehijhklij"` → `[9, 7, 8]` (parts `ababcbaca`, `defegde`, `hijhklij`).
`s = "a"` → `[1]`.

## Constraints
- `1 <= len(s) <= 20000`

## Target complexity
Time O(n), space O(1) (26 letters).
