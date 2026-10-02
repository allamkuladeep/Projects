# Technique Playground — Requirements

## Summary

Add a "Technique Playground" to the existing DSA Practice app (`app.py`, stdlib-only `http.server`, single-page UI in `static/index.html`, problems under `problems/`, progress in `data/progress.json`). The playground lets the user practise the techniques behind every FAANG-level (Apple, Google, Microsoft, Meta, Amazon) interview pattern and every core data structure, as small standalone drills rather than full LeetCode problems.

The user picks techniques in a picker (track → topic → pattern), starts a session, and codes each drill in a LeetCode-style browser workspace with a real Python editor. "Run" checks sample cases; "Submit" checks samples plus ~100 seeded random cases against a reference implementation and reports the first failing case reproducibly. Attempts and passes feed the existing dashboard and a per-pattern mastery view. All content for both tracks is authored in this run and is verified by a fail-closed validation command.

Context found in the current code, which these requirements build on:
- `core/runner.py` runs user code in a subprocess (`python -m core.harness <dir> <file>`) with one timeout for the whole test set (10 s), reading tests from `tests.json`.
- `core/harness.py` already supports `kind: function | class`, LeetCode-style op sequences (`{"ops": [...], "args": [...]}`), `arg_types`/`return_type` conversion via `core/structures.py` (`list`, `tree`, `graph`), and compare modes `exact`, `unordered`, `unordered_deep`, `any_of`, `float`, `float_list`.
- `data/patterns.json` holds 60 pattern ids across 14 topics. `data/index.json` maps each of the 393 problems to one `pattern_code`.
- `core/progress.py` keys entries by numeric problem id. `api_stats` iterates all progress entries for the activity heat map.
- The current problem page loads CodeMirror 5.65.16 from cdnjs, so it has no offline editor.
- The server binds `127.0.0.1`. POST endpoints parse JSON bodies whatever the `Content-Type`, and they don't check `Origin` or `Host`.
- On this machine `python` is not on PATH; `py -3` (Python 3.13.1) is. The README targets Python 3.9+.

## Assumptions

- A1. A drill can be a function drill (one entry function) or a class drill (LeetCode-style op sequence). Track A drills are mostly class drills.
- A2. Where a Track A DS item lists more operations than 6 drills can hold one-per-drill (for example, singly linked list), several operations may share one class drill. The drill count rule (3–6) applies per DS item or pattern, not per operation.
- A3. "Variation" level: the designer decides whether a variation is a separate drill or a variant spec on an existing drill. Every drill must have Template and Skeleton levels. Each pattern/DS item must have at least one Variation.
- A4. Company tags for a drill may be authored, or derived from the companies of its related problems. Either way, every drill ends up with at least one company tag from `google, amazon, meta, apple, microsoft`.
- A5. Mastery for a pattern/DS item = drills passed via Submit at any level ÷ total drills in that group. A per-level breakdown is shown alongside.
- A6. Only Submit records an attempt or pass in progress. Run does not change progress.
- A7. Each Submit uses a fresh random base seed unless the caller supplies one.
- A8. The user is a single local user. No accounts.

## Functional Requirements

### FR-1 Drill content model
1. FR-1.1 A drill is a standalone technique exercise with a unique, stable, URL-safe id. Each drill belongs to exactly one track (A = Data Structures, B = Algorithm Patterns), one topic, and one primary pattern/DS group, and it is tagged with ≥1 pattern id that exists in `data/patterns.json`.
2. FR-1.2 Every drill provides:
   - a description (`drill.md`): goal, exact I/O contract, constraints, at least one worked example, target time/space complexity, and the behaviour for every edge case its generator can produce (empty structure, missing key, pop on empty, and so on). Use defined sentinel returns rather than leaving behaviour unspecified.
   - a machine-readable spec (`spec.json`): id, title, track, topic, pattern ids, difficulty (`Easy|Medium|Hard`), company tags, kind (`function|class`), entry, arg/return types, compare mode, available levels, hints (≥1), and complexity.
   - a reference implementation (`reference.py`) that solves the drill completely.
   - a Template-level starter (`starter.py`): signatures plus docstrings, no logic.
   - a Skeleton-level starter (`skeleton.py`): the technique's template with the key steps left as `TODO` blanks.
   - ≥2 sample cases.
   - a seeded random input generator `gen(rng, size)`.
3. FR-1.3 Variation level: each pattern/DS group offers ≥1 Variation. A Variation is a twisted requirement with its own description, reference, starter, and tests (A3).
4. FR-1.4 Playground content lives in its own tree. `bank/generate.py` and the existing `problems/` folders are not modified or overwritten by it, and it is not modified or overwritten by them.
5. FR-1.5 Pattern ids: reuse an existing `patterns.json` id when it covers the technique. Add new ids, using the same `{topic, name, technique}` schema, only for techniques no existing id covers. Existing ids, names, and topics are left unchanged.
6. FR-1.6 Linked-list and binary-tree inputs and outputs use `core/structures.py` (`ListNode`, `TreeNode`, `to_linked`/`to_list`, `to_tree`/`to_tree_list`) and the existing JSON wire formats. Cycle-type inputs use a LeetCode-style `pos` convention.

### FR-2 Content coverage, Track A (Data Structures from scratch)
Every item below has 3–6 drills, and every listed operation appears in at least one drill:

| DS item | Operations / techniques that must be covered |
|---|---|
| Dynamic array | append with amortised resize, insert at index, delete at index, get/set, shrink |
| Singly linked list | insert head/tail/at index; delete by value/index; search; reverse iterative + recursive; middle; kth from end; detect cycle + cycle start; remove duplicates; merge two sorted; palindrome check |
| Doubly linked list | insert head/tail/after node, delete node, move-to-front (sentinels) |
| Stack | array-backed, linked-list-backed, min-stack |
| Queue | queue via two stacks, circular buffer, deque |
| Hash map | separate chaining and open addressing; put/get/remove/resize (rehash) |
| Binary heap | push, pop, heapify, sift up/down, heapsort, decrease-key; min-heap and max-heap |
| Binary tree traversals | pre/in/post order recursive + iterative, level order, Morris inorder |
| BST | insert, search, delete (leaf / one child / two children), min/max, successor/predecessor, floor/ceil, kth smallest, range query, validate |
| AVL tree | left/right/left-right/right-left rotations, insert with rebalancing, height/balance maintenance |
| Trie | insert, search, startsWith, delete, count words with prefix, wildcard search (`.`), autocomplete (top suggestions) |
| Union-Find | find with path compression, union by rank/size, component count, component size |
| Graph representations | adjacency list + matrix, add/remove edge, add/remove vertex, edge list ↔ adjacency conversion, in/out degree |
| Segment tree | build, point update, range query, lazy-propagation range update |
| Fenwick tree (BIT) | point update, prefix query, range query, (range update + point query variant) |
| Sparse table | build, O(1) RMQ query |
| LRU cache | get/put O(1) with hash map + DLL, capacity eviction |
| LFU cache | get/put O(1) with frequency buckets, LRU tie-break |

### FR-3 Content coverage, Track B (Algorithm patterns)
1. FR-3.1 Every one of the 60 existing `patterns.json` ids has 3–6 drills.
2. FR-3.2 The following gaps are covered with 3–6 drills per group. They go under an existing id where one fits (for example `BIT`, `MATH`, `STRMATCH`, `SORTCUSTOM`, `SWMONO`, `GRAPHADV`) or under a new id (FR-1.5):
   - Bit manipulation: set/clear/toggle/test bit, lowbit, popcount, subset enumeration via masks, XOR tricks.
   - Math: gcd/lcm, sieve of Eratosthenes, fast power (mod), modular inverse, nCr mod p.
   - String matching: KMP prefix function, Rabin-Karp, Z-function, Manacher (optional, allowed to be included).
   - Sorting: merge sort, quicksort, counting sort, radix sort, quickselect, heap sort.
   - Difference array (1-D) and 2-D prefix sum.
   - Line sweep (events sorted, active-set counting).
   - Monotonic queue.
   - Shortest paths: Bellman-Ford (incl. negative-cycle detection), Floyd-Warshall, A* on grid.
   - SCC (Tarjan and/or Kosaraju), bridges and articulation points.
   - MST: Kruskal and Prim.
   - Cycle detection, directed (colors) and undirected (DSU/parent).
   - Bipartite check.
   - Euler path/circuit (Hierholzer).
   - Binary lifting LCA.
   - Tree DP (rerooting or subtree DP), digit DP.
   - Meet-in-the-middle.
   - Reservoir sampling.
3. FR-3.3 Additional high-value FAANG techniques are included, at minimum: Boyer-Moore majority vote, 0-1 BFS, coordinate compression, and binary search with `bisect` on a sorted list (ordered-set emulation). The designer may add more.
4. FR-3.4 Track B drills are technique-focused (the pattern template applied to a small task) and do not duplicate Track A drills. Each drill id is unique across tracks.

### FR-4 Picker and sessions
1. FR-4.1 A new top-level nav entry "Playground" opens the picker. Existing nav entries (Dashboard, Problems, Companies, Patterns) are unchanged.
2. FR-4.2 The picker shows a hierarchy: Track → Topic → Pattern/DS group, with a checkbox at every level. Checking a parent selects all of its children, and a parent with some children checked shows an indeterminate state. Each group shows its drill count and mastery (A5).
3. FR-4.3 Filters: difficulty (multi-select), level (Skeleton / Template / Variation), and company (multi-select). The filters narrow the selectable drills, and the picker shows the resulting drill count.
4. FR-4.4 "Start session" queues the filtered, selected drills in picker order, with an optional shuffle toggle, and opens the first drill at the chosen level. It is disabled when 0 drills match.
5. FR-4.5 In a session the workspace shows position (`3 / 17`) and Prev/Next controls. Session state (queue, position, level) survives a page reload.
6. FR-4.6 Each drill is addressable by URL (hash route), so it can be opened directly outside a session.

### FR-5 Drill workspace (LeetCode-style UI)
1. FR-5.1 Layout is a split pane. The left panel has tabs Description, Hints, Reference, and Related Problems. The right panel has the code editor, and below it a console with tabs Testcase and Result. The vertical splitter and the editor/console horizontal splitter are both draggable, and their positions persist.
2. FR-5.2 Dark theme consistent across the workspace and editor.
3. FR-5.3 Editor toolbar: level switcher (only the levels the drill offers), Reset (asks for confirmation, then restores the current level's starter), Run, and Submit.
4. FR-5.4 Hints tab reveals hints one at a time.
5. FR-5.5 The Reference tab shows the reference only after an explicit confirmation. Reference code is not sent to the browser before that, and the reveal is recorded in drill progress.
6. FR-5.6 The Related Problems tab lists existing problems whose `pattern_code` matches any of the drill's pattern ids, with title, difficulty, the user's status, and a link to the existing problem page. When a pattern has no problems, the tab shows an empty-state message.
7. FR-5.7 The Testcase tab shows the sample inputs and lets the user edit them or add custom cases. Run executes these cases, and their expected output is computed by the reference.
8. FR-5.8 The Result tab shows a status headline (Accepted / Wrong Answer / Runtime Error / Time Limit Exceeded / Compile Error), runtime, and a pass/fail chip per case. Selecting a chip shows that case's input, expected, got, stdout, and error.
9. FR-5.9 After a failed Submit, a "Use as testcase" action copies the failing input into the Testcase tab.

### FR-6 Editor behaviour
1. FR-6.1 The editor library is vendored under `static/` (Monaco preferred, CodeMirror 5/6 acceptable), with the exact version pinned and recorded, and it works with no network and no npm/build step. A pinned CDN is allowed only as a fallback, if vendoring the files turns out to be impossible, and the run must then say so explicitly.
2. FR-6.2 Python syntax highlighting, line numbers, and bracket matching.
3. FR-6.3 Auto-indentation:
   - Enter after a line ending in `:` (ignoring trailing whitespace/comments) indents the new line by current + 4 spaces.
   - Otherwise, Enter keeps the current indentation.
   - Enter after a line whose statement is `return …`, `break`, `continue`, `pass`, or `raise …` dedents the new line by 4 spaces (minimum 0).
   - Tab inserts 4 spaces (indents every selected line if there is a multi-line selection). Shift+Tab dedents the line or selection by 4.
   - Backspace inside leading whitespace deletes back to the previous multiple of 4.
   - Typing `else:`, `elif`, `except`, or `finally` at an over-indented position should auto-dedent to the matching block (should-have).
   - Tabs are never inserted as `\t`; indentation is spaces only.
4. FR-6.4 Auto-close for `()`, `[]`, `{}`, `''`, and `""`. Typing the closing character over an auto-inserted closer steps over it.
5. FR-6.5 Shortcuts: Ctrl+Enter = Run, Ctrl+' = Submit, Ctrl+/ = toggle `# ` comment on the line or selection. On macOS, Cmd works the same way.
6. FR-6.6 Autosave per drill and level. The code persists across page reloads and browser restarts (localStorage), and it is also saved server-side on every Run/Submit to a user-work location that is git-ignored and never overwritten by content generation. When both copies exist, the most recent one wins.

### FR-7 Test execution
1. FR-7.1 Run executes the drill's sample cases plus any custom Testcase-tab cases against the user's code. It does not run random cases and does not record progress.
2. FR-7.2 Submit executes all samples and then ~100 random cases (default 100), generated by `gen(rng, size)` with `rng = random.Random(seed_i)` derived from a base seed. Sizes ramp from tiny edge cases (including size 0/1 where the contract allows) up to the drill's max size.
3. FR-7.3 Expected outputs come from running the reference on the same input. The user's code receives a deep copy of the input, so mutation can't affect the comparison.
4. FR-7.4 For class/DS drills, the generator produces LeetCode-style op sequences (`ops = ["Trie","insert","search","delete",…]`, `args = [[…],…]`), and the outputs are compared as a per-op list. Generators only emit ops whose behaviour `drill.md` defines.
5. FR-7.5 Compare modes: `exact`, `unordered` (outer list as multiset), `unordered_deep` (nested-unordered), `float` / `float_list` (tolerance), and `custom` (a per-drill checker function that validates the user's output against the input, and optionally the reference output). Custom is used for drills with multiple valid answers, such as topological order, any valid path/Euler path, MST edge set, A* path, or random sampling. Existing harness mode names are kept.
6. FR-7.6 Inherently random drills (reservoir sampling, randomized quickselect) are made testable deterministically, by injecting the seeded rng and/or using a custom checker. They must not flake.
7. FR-7.7 Submit stops at the first failing case and reports: case index, input, expected, got, stdout (truncated), error/traceback (truncated), base seed, and per-case seed. Re-submitting with the same seed reproduces exactly the same cases.
8. FR-7.8 Execution happens in a subprocess with an enforced timeout (default ≤ 10 s per Run/Submit, configurable per drill). On timeout the result is "Time Limit Exceeded". It should identify the case that was running if that can be determined.
9. FR-7.9 Result statuses: `accepted`, `wrong_answer`, `runtime_error` (exception in user code), `compile_error` (user code fails to import), `timeout`, and `internal_error`. `internal_error` covers reference, generator, or checker failure. It is shown distinctly so it is never blamed on the user, and it is logged to the server console.

### FR-8 Progress and stats
1. FR-8.1 `core/progress.py` is extended to record drill progress per drill id: attempts, passes, per-level pass flags, last attempt, first pass time, reference revealed, and capped history. Drill entries are namespaced so they can't collide with numeric problem ids, and existing problem entries and their schema are unchanged.
2. FR-8.2 Each Submit records an attempt. A fully passing Submit records a pass for the current level.
3. FR-8.3 The existing dashboard/stats gain a playground section: drills passed / total, per-track and per-topic progress, and weakest patterns by mastery. Drill activity is counted in the activity heat map. Existing problem counts (`total`, `solved`, `by_pattern`, `by_company`, `by_tier`, `by_difficulty`) are not changed by drill data.
4. FR-8.4 The picker shows per-group mastery (A5), with a per-level breakdown on hover or expand, and a per-drill status (todo / attempted / passed).

### FR-9 Validation command
`py -3 -m playground.validate` (equivalently `python -m playground.validate`) checks every drill (and every Variation) and exits non-zero on any failure. It prints each failure with the drill id and reason, and ends with a summary of drill counts per track and per topic, plus the failure count. For every drill it checks:
1. FR-9.1 `spec.json` is valid against the schema (required fields, enums, types), and the id is unique.
2. FR-9.2 Every pattern id in the spec exists in `data/patterns.json`.
3. FR-9.3 `drill.md` exists and is non-empty, and `drill.md`/`reference.py` contain no placeholder markers (`TODO`, `TBD`, `FIXME`).
4. FR-9.4 The reference passes all samples plus 200 random cases through the same runner/subprocess path the server uses. A reference compared against itself must pass, and custom checkers must accept the reference output.
5. FR-9.5 `gen` is deterministic: two calls with the same seed and size produce identical inputs, for a sample of seeds and sizes.
6. FR-9.6 `starter.py` and `skeleton.py` both compile, and neither passes Submit (each fails at least one sample or random case, or raises).
7. FR-9.7 Coverage checks: every Track A item and every Track B group (all existing pattern ids plus every new id) has 3–6 drills. Every operation/technique listed in FR-2/FR-3 maps to at least one drill through machine-readable coverage tags. Any uncovered item is reported as a failure.

### FR-10 Server API
1. FR-10.1 New JSON endpoints are added to the existing `ROUTES` table: catalog (drills + groups + mastery), drill detail (with no reference), reference reveal, run, submit, save code, and drill progress. Static assets keep being served from `static/`.
2. FR-10.2 Input validation on every new endpoint:
   - Drill id must match a known drill, otherwise 404.
   - Level must be one of the drill's levels, otherwise 400.
   - `code` is a required string, ≤ 200 KB, otherwise 400.
   - Custom testcases: optional list of ≤ 20 cases, each ≤ 64 KB of JSON, with the shape the drill's kind requires; otherwise 400 naming the bad case.
   - `seed` is an optional integer in 0..2^63−1, otherwise 400.
   - `count` (if exposed) is an integer 1..200, otherwise 400.
   Errors are returned as `{"error": "..."}` with the status code.
3. FR-10.3 Code-executing endpoints (new run/submit, and the existing problem run) reject cross-site requests. They require `Content-Type: application/json` and reject requests whose `Origin` (when present) or `Host` is not the server's own `127.0.0.1`/`localhost` address. Both checks return 403. Same-origin UI calls keep working.

## Non-Functional Requirements

1. NFR-1 Stdlib only. Python 3.9+ compatible; no third-party Python packages and no npm/build step. The only third-party asset is the vendored editor.
2. NFR-2 Offline operation. With the network disabled, the playground (including the editor) loads and works fully.
3. NFR-3 Security posture. The server binds `127.0.0.1` by default. User code runs locally and unsandboxed: a subprocess with a timeout, no filesystem/network isolation. This is documented in the README and visibly noted in the playground UI. FR-10.3 guards against drive-by execution from other websites.
4. NFR-4 Performance:
   - A correct, optimal solution submits (samples + 100 random) in ≤ 5 s on a typical laptop.
   - Generator max sizes are chosen so the reference finishes in well under the timeout, and so brute force at an asymptotically worse complexity fails or times out where the drill targets a complexity.
   - Picker/catalog load is ≤ 1 s for the full catalog.
   - `playground.validate` completes in ≤ 10 minutes.
5. NFR-5 Robustness. A failing or slow user submission never crashes or blocks the server (threaded server, killed subprocess). Temp files are cleaned up.
6. NFR-6 Accessibility. Controls are keyboard-reachable with visible focus, chips convey pass/fail by text/icon as well as color, and the dark theme keeps WCAG AA text contrast. Full WCAG compliance needs manual testing with assistive technology.
7. NFR-7 Testability. Python-side logic (compare modes, seeding, op-sequence execution, progress extension, endpoint validation, the Origin/Host guard) is covered by stdlib `unittest` tests runnable with `py -3 -m unittest`. Editor key behaviours (FR-6.3–6.5) are verifiable by a documented manual checklist and, as a should-have, an in-browser self-test page.

## Acceptance Criteria

Content and validation
1. `py -3 -m playground.validate` exits 0, prints "0 failures", and prints drill counts per track and per topic.
2. Every Track A item in FR-2 and every Track B group (all 60 existing ids plus each new id) shows a count in the 3–6 range in the validate summary. Removing one drill from a group so it drops below 3 makes validate exit non-zero.
3. Each operation/technique in FR-2 and FR-3.2–3.3 is reported as covered. Deleting a coverage tag makes validate report that item as uncovered and exit non-zero.
4. Replacing any drill's `reference.py` body with `pass` makes validate exit non-zero and name that drill.
5. Making any `gen` non-deterministic (for example, using the global `random` instead of `rng`) makes validate exit non-zero for that drill.
6. Copying a drill's `reference.py` over its `starter.py` makes validate fail with "starter passes".
7. A spec with a pattern id not in `patterns.json` makes validate fail for that drill.
8. All new pattern ids in `patterns.json` have `topic`, `name`, and `technique`. All 60 original ids keep exactly the same `topic`/`name`/`technique` values.
9. No drill's `drill.md` or `reference.py` contains `TODO`, `TBD`, or `FIXME`. Every drill has ≥1 hint, ≥2 samples, a Template level, and a Skeleton level, and every group has ≥1 Variation.

Picker and session
10. The "Playground" nav entry opens the picker, and the four existing nav entries still work.
11. Checking a topic checks all its groups. Unchecking one group shows the topic as indeterminate.
12. Selecting difficulty=Hard plus company=apple updates the displayed drill count to exactly the number of selected drills tagged Hard and apple.
13. Start session with 0 matching drills is disabled. With N drills, it opens drill 1 showing "1 / N". Next/Prev move through the queue, and a reload keeps the position.
14. Each group shows mastery as passed/total, and that number goes up after a first passing Submit on a drill in the group.

Workspace and editor
15. A drill page shows the Description/Hints/Reference/Related Problems tabs, the editor with level switcher/Reset/Run/Submit, and the Testcase/Result console. Both splitters drag and keep their positions after a reload.
16. Before confirming on the Reference tab, the drill-detail API response contains no reference code. After confirming, the reference is displayed and progress shows `reference_revealed: true`.
17. For a drill tagged `TRIE`, Related Problems lists exactly the problems in `data/index.json` with `pattern_code == "TRIE"`, and clicking one opens the existing problem page.
18. With the network disabled (and browser cache cleared), the editor loads with highlighting and line numbers. The vendored library's exact version is recorded in a file under `static/` and in the README.
19. Editor key behaviours, each verified on a fresh line:
    - typing `def f(x):` then Enter puts the cursor at column 4;
    - Enter on an indented non-colon line keeps the indentation;
    - Enter after `        return x` puts the cursor at column 4;
    - Tab inserts 4 spaces (no `\t` in the saved code);
    - Shift+Tab dedents by 4;
    - Backspace at column 8 inside leading whitespace moves to column 4;
    - typing `(` yields `()` with the cursor between, and typing `)` steps over;
    - Ctrl+/ toggles `# ` on all selected lines;
    - Ctrl+Enter triggers Run and Ctrl+' triggers Submit.
20. Code edited at the Skeleton level, then a level switch and back, then a page reload, comes back unchanged. Each level keeps separate code. Reset (after confirming) restores the starter for the current level only.

Execution
21. Run on an unmodified Template starter shows a non-accepted result with a chip per sample case, and progress for that drill is unchanged.
22. Run with an edited custom testcase shows the reference-computed expected output for that case.
23. Submit of the reference code returns `accepted` with samples + 100 random cases passed, in ≤ 5 s.
24. A Submit with a deliberate bug that only shows up at larger sizes reports wrong_answer with case index, input, expected, got, stdout, base seed, and case seed. Resubmitting with that base seed fails on the same case with the same input. "Use as testcase" puts that input into the Testcase tab.
25. A class drill (for example Trie) is tested with random op sequences, and a failure shows the op list, args, the expected per-op outputs, and the user's per-op outputs.
26. A drill with multiple valid answers (for example topological order) accepts any valid answer that differs from the reference's, and rejects an invalid order.
27. Reservoir-sampling and quickselect drills produce the same verdict on 10 consecutive Submits with the same seed.
28. `while True: pass` in user code returns "Time Limit Exceeded" within timeout + 2 s, and the server stays responsive to other requests during it.
29. Syntax errors return `compile_error` and an exception returns `runtime_error`, each with a truncated traceback. A broken reference returns `internal_error`, is logged to the console, and does not count as a user attempt.
30. A POST to the drill submit endpoint with `Content-Type: text/plain`, a foreign `Origin` (`http://evil.example`), or a foreign `Host` returns 403 and executes nothing. The same applies to the existing `/api/problem/<id>/run`. The bundled UI still runs code.
31. Invalid inputs return 4xx with an `error` message: unknown drill id → 404; bad level, code > 200 KB, non-integer seed, malformed or more than 20 custom testcases → 400.

Progress and regression
32. After one failing and one passing Submit on a drill, its progress shows attempts=2, passes=1, the passing level flagged, and timestamps set. `data/progress.json` still loads, and existing numeric problem entries are unchanged.
33. The dashboard shows the playground section (passed/total, per track/topic, weakest patterns). The existing totals `total=393` and problem `solved` counts are unaffected by drill passes.
34. Regression: the existing problem flow still works end to end. Running the reference for problems 1 (function, `unordered`), 146 (class), and one linked-list problem through `/api/problem/<id>/run` returns all tests passed. The Problems, Companies, Patterns, and Dashboard views render without console errors. `py -3 -m bank.generate` neither touches nor deletes playground content.
35. `py -3 -m unittest` passes, covering compare modes, seeding determinism, op-sequence execution, progress extension, endpoint validation, and the Origin/Host guard.
36. The server still binds `127.0.0.1` by default. The README documents the playground, the validate command, the vendored editor version, and the "user code runs unsandboxed locally" note, and the playground UI shows a short version of that note.

## Out of Scope

- Languages other than Python.
- Sandboxing beyond subprocess + timeout (containers, seccomp, resource/memory limits, network blocking).
- Multi-user accounts, authentication, cloud sync, or remote hosting.
- Converting the 278 stub problems in `problems/` into runnable problems, or changing existing problem content.
- Required migration of the existing problem page to the new editor. It is allowed if the old page keeps working, but not required.
- Complexity verification beyond what timeouts and generator sizes enforce. There is no Big-O measurement.
- AI hints, code review, or solution explanation generation at runtime.
- Spaced-repetition scheduling for drills (the existing "Next problem" logic remains problems-only).
