# 10. Regular Expression Matching

**Hard** · Dynamic Programming → *Two-string DP (edit distance / LCS / regex)*

> This problem is in the list for coverage but does not ship with a full statement/tests yet.
>
> **Read it on LeetCode:** https://leetcode.com/problems/regular-expression-matching
>
> **Pattern template:** dp[i][j] over prefixes; match/insert/delete/replace transitions; regex/wildcard
>
> **Tagged by:** Google 37.5%, Amazon 37.5%, Meta 37.5%, Microsoft 37.5%

### Make it runnable
1. Edit `solution.py` in this folder with the real method signature.
2. Set `"entry"` (and `arg_types` / `return_type` for linked lists & trees) in `meta.json`.
3. Add `tests.json`: `[{"input": {"nums": [1,2]}, "output": 3}, ...]` (optional per-test `"compare": "unordered" | "unordered_deep" | "any_of" | "float"`, `"hidden": true`).
4. Reload the page — the Run button becomes active.
