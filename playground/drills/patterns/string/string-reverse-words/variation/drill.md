# Reverse words in place in a character list
**Medium** · String processing & simulation — reverse everything, then reverse each word
## Goal
`chars` holds words separated by single spaces (no leading or trailing spaces). Reverse the order of
the words in place with O(1) extra space. The mutated list is checked; the return value is ignored.
The twist: reversing the whole list puts the words in the right order but each word backwards.
## Contract
`reverse_words_inplace(chars: List[str]) -> None`
- Mutate `chars`; do not rebind it.
## Edge cases
- Empty list stays empty; a single word is unchanged.
- Single-letter words.
## Examples
`chars = ["t","h","e"," ","s","k","y"]` becomes `["s","k","y"," ","t","h","e"]`.
`chars = ["a"]` stays `["a"]`.
## Constraints
- `0 <= len(chars) <= 7000`; at most 1000 words of lowercase letters
## Target complexity
Time O(n), space O(1).
