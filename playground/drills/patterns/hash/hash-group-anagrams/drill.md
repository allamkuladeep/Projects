# Group anagrams

**Medium** · Hash Map / Set lookup — group values under a canonical key

## Goal
Group the words that are anagrams of each other.
Practise the grouping template: compute a canonical key per item and collect items in `dict[key] -> list`.

## Contract
`group_anagrams(strs: List[str]) -> List[List[str]]`
- Every input word appears in exactly one group, duplicates included (`["a", "a"]` → `[["a", "a"]]`).
- The order of the groups and the order of words inside a group do not matter.

## Edge cases
- Empty list returns `[]`.
- The empty string is a word; all empty strings form one group.
- Repeated words stay in the same group as many times as they appear.

## Examples
`strs = ["eat", "tea", "tan", "ate", "nat", "bat"]` → `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]`.
`strs = [""]` → `[[""]]`.

## Constraints
- `0 <= len(strs) <= 5000`
- `0 <= len(strs[i]) <= 6`, lowercase letters `a`–`e`

## Target complexity
Time O(n * L log L), space O(n * L).
