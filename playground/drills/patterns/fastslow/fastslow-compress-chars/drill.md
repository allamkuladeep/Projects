# String compression in place

**Medium** · Read/Write pointers (in-place) — read a run, write char + count digits

## Goal
Compress a list of characters in place: each maximal run of the same character becomes the character followed by the run length (as digit characters) when the length is more than 1. Then shrink the list. The mutated list is what gets checked.
Practise a read/write pass where the write pointer can never overtake the read pointer.

## Contract
`compress(chars: List[str]) -> None`
- A run of length 1 is written as just the character. A run of 12 `b`s is written as `"b", "1", "2"`.
- Mutate `chars` and finish with `del chars[w:]`. Do not rebind `chars`.

## Edge cases
- Empty list stays empty.
- A single character stays as it is.
- Runs of 10 or more need several digit characters.

## Examples
`chars = ["a", "a", "b", "b", "c", "c", "c"]` becomes `["a", "2", "b", "2", "c", "3"]`.
`chars = ["a", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b"]` becomes `["a", "b", "1", "2"]`.

## Constraints
- `0 <= len(chars) <= 20000`
- every element is one lowercase letter

## Target complexity
Time O(n), space O(1).
