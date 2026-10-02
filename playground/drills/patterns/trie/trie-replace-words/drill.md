# Replace words with their shortest root

**Medium** · Trie (prefix tree) — walk each word down a trie of roots, stop at the first word end

## Goal
Replace every word of a sentence by the shortest dictionary root that is a prefix of it; words without a root stay unchanged.
Practise using a trie as a prefix index: one walk per word finds the shortest matching root.

## Contract
`replace_words(dictionary: List[str], sentence: str) -> str`
- `sentence` is lowercase words separated by single spaces. Return the sentence with words replaced, still single-spaced.
- `dictionary` may contain duplicates and roots that are prefixes of other roots.

## Edge cases
- A word equal to a root is replaced by itself.
- When several roots match, the shortest wins.
- A word shorter than every root stays unchanged.

## Examples
`dictionary = ["cat","bat","rat"], sentence = "the cattle was rattled by the battery"` → `"the cat was rat by the bat"`.
`dictionary = ["a","b","c"], sentence = "aadsfasf absbs bbab cadsfafs"` → `"a a b c"`.

## Constraints
- `1 <= len(dictionary) <= 100`, roots of length 1..4
- `1 <=` words in `sentence` `<= 3000`, each of length 1..8

## Target complexity
Time O(D + S), space O(D).
