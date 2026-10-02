# DSA Practice — FAANG + Microsoft, Python only

A local, LeetCode-style trainer for the 393-problem list built from LeetCode's 6-month company tags
(Google, Amazon, Meta, Apple, Microsoft — July 2026 snapshot) and 2026 candidate interview reports.
Everything runs on your machine; nothing is sent anywhere.

## Run it

```bash
cd dsa-practice
python app.py            # Python 3.9+, no third-party packages. Opens http://127.0.0.1:5000
python app.py --port 8080 --no-browser
```

The editor uses CodeMirror from a CDN; if you are offline it falls back to a plain textarea — everything else works offline.

## What you get

| View | What it does |
|---|---|
| **Dashboard** | solved count, time practised, 30-day heat map, progress by company / tier / pattern (weakest first), "Up next" queue |
| **Problems** | all 393 problems; filter by **company**, tier, difficulty, topic, pattern, status, runnable-only; search; sort any column (sort by a company's % when that company is selected) |
| **Companies** | top-25 per company by LeetCode frequency with your solved marks |
| **Patterns** | the 60 patterns grouped by topic, each with its one-line technique template and all its problems |
| **Problem page** | statement, pattern template, target complexity, progressive hints, reference solution (reveal), notes, status + confidence rating, timer, editor, **▶ Run tests** (sample + hidden) with per-test diff, timing and stdout |
| **▶ Next problem** | picks review items / low-confidence first, then highest-value unsolved (respects the company filter you have set) |

Your code is saved to `problems/<id>_<slug>/my_solution.py` on every run/save. Progress lives in `data/progress.json`
(plain JSON — edit or back it up freely).

**115 problems ship fully runnable** (statement, sample + hidden tests, hints, reference solution): all 41 Tier-1 problems
plus the company-signature problems from 2026 reports (Meta: Valid Word Abbreviation, Buildings With an Ocean View, Valid Palindrome II,
Min Remove to Make Valid Parentheses, Vertical Order…; Apple: LRU Cache, Hit Counter, Snapshot Array, House Robber II…; Amazon: Car Pooling, Merge Intervals…;
Google: Trie, Median Finder, sliding window; Microsoft: Target Sum, Min Effort Path, Course Schedule, Sliding Window Max…).
The remaining 278 are **stubs**: metadata, pattern, company data, LeetCode link and a starter file — you add tests when you reach them (2 minutes, see below).

## Tiers

- **Tier 1** – tagged by all 5 companies in the last 6 months (41)
- **Tier 2** – 4 of 5 (159) · **Tier 3** – 3 of 5 (147)
- **Tier 4** – added for pattern coverage or because a 2026 candidate reported it (46)

Suggested path: Tier 1 → Tier 2, pattern by pattern; two weeks before an onsite, switch the company filter on and work the top-25.

## Making a stub runnable

Open `problems/0328_odd-even-linked-list/` (for example):

1. `solution.py` — write the real signature, e.g. `def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:`
2. `meta.json` — set `"entry": "oddEvenList"`, and for linked lists / trees set
   `"arg_types": {"head": "list"}` and `"return_type": "list"` (`"tree"` for TreeNode, `"graph"` for the LC-133 Node).
3. `tests.json`:
   ```json
   [
     {"input": {"head": [1,2,3,4,5]}, "output": [1,3,5,2,4]},
     {"input": {"head": [2,1,3,5,6,4,7]}, "output": [2,3,6,7,1,5,4], "hidden": true}
   ]
   ```
   Optional per test: `"compare": "unordered" | "unordered_deep" | "any_of" | "float"`,
   `"expect_arg": {"nums": [...]}` for in-place problems (+ `"k_prefix": true` when the function returns k).
4. Optionally add `reference.py`. Reload the page.

Class-design problems use `"kind": "class"` and tests like
`{"input": {"ops": ["LRUCache","put","get"], "args": [[2],[1,1],[1]]}, "output": [null,null,1]}`.

## Technique Playground

Small standalone drills for the technique behind every pattern and every core data structure, in two tracks:
**Data Structures** (build a linked list, heap, trie, LRU cache… from scratch) and **Algorithm Patterns**
(two pointers, graph traversal, DP, bit tricks… applied to a small task). Content lives in `playground/drills/`;
the groups, the 70 pattern groups + 18 data-structure groups and the coverage registry are in `playground/groups.json`.

- **Picker**: Track → Topic → Group with checkboxes, filters for difficulty / level / company, then *Start session*.
- **Levels**: *Skeleton* (the technique template with `# TODO:` blanks), *Template* (signatures + docstrings only)
  and, where offered, *Variation* (a twisted requirement with its own statement and tests).
- **Run** checks the sample cases plus any custom cases from the Testcase tab (expected outputs come from the
  reference). It never changes progress.
- **Submit** runs the samples and then 100 seeded random cases (sizes ramp from 0 up to the drill's maximum) and
  stops at the first failure, showing the input, expected, got, stdout, the base seed and the case seed.
  *Resubmit with this seed* sends the same `seed` and `count`, which reproduces exactly the same cases.
  Only Submit records attempts/passes, in `data/drill_progress.json` (separate from `data/progress.json`).
- Your code is autosaved in the browser and on every Run/Submit to `data/playground_work/<drill>/<level>.py`.

**User code runs locally and unsandboxed**: a subprocess with a time limit, with no filesystem or network
isolation. The server binds `127.0.0.1` only, and every POST must be `Content-Type: application/json` from the
app's own `Host`/`Origin` (403 otherwise), so other websites can't trigger code execution.

### Validating content

```bash
py -3 -m playground.validate                 # every drill + variation, counts, coverage; exits non-zero on any failure
py -3 -m playground.validate --only twoptr   # glob on drill id, group id or group dir (skips the count/coverage checks)
py -3 -m playground.validate --jobs 4 --seed 20260101 --count 200
py -3 -m unittest                            # framework unit + integration tests
```

Each failure prints as `FAIL <drill_id> <CODE>: <reason>`; the last line is `<N> failures`. Validate runs every
reference through the same subprocess path as the server (samples + 200 random cases, 2 s budget), proves the
generator is deterministic, and checks that the unmodified starter and skeleton fail (fast).

### Authoring a drill

One directory per drill: `playground/drills/<track>/<group dir>/<drill id>/` with `spec.json`, `drill.md`
(six `## ` headings: Goal, Contract, Edge cases, Examples, Constraints, Target complexity), `starter.py`,
`skeleton.py`, `reference.py`, `gen.py` (`def gen(rng, size)`, randomness only from `rng`), `checker.py` when
`compare` is `custom`, and an optional `variation/` sub-contract. Ids start with the group slug
(`twoptr-...`, `ds-sll-...`). Copy `playground/drills/patterns/twoptr/` (function drills: exact, in-place
`arg:` and `unordered_deep`) or the class / custom-checker / `cycle_list` drills under
`tests/fixtures/playground/drills/`. The exact schema and rules are in
`.agents/tasks/technique-playground/design.md` §2–§3.

### Editor

The playground editor is **Monaco Editor 0.52.2** (MIT), vendored under `static/vendor/monaco-editor-0.52.2/`
so it works offline; source URL, npm integrity and SHA-256 are recorded in `static/vendor/VERSIONS.json`.
`py -3 -m playground.vendor_editor` re-downloads and verifies it (needs network once).

Editor behaviour self-test: open <http://127.0.0.1:5000/playground/selftest.html>; every row should be PASS
(SKIP rows mean the browser ignored synthetic key events, so check those by hand). Manual checklist, each on a
fresh line of a drill's editor:

- [ ] `def f(x):` then Enter → cursor at column 4; Enter on an indented non-colon line keeps the indent
- [ ] Enter after `        return x` (also `pass`, `break`, `continue`, `raise …`) → column 4
- [ ] Tab inserts 4 spaces (never `\t`); with several lines selected it indents each line; Shift+Tab dedents by 4
- [ ] Backspace at column 8 inside leading whitespace → column 4 (not 0); Backspace inside `(|)` removes both
- [ ] `(` → `()` with the cursor between; typing `)` steps over it (same for `[]`, `{}`, `''`, `""`)
- [ ] Ctrl+/ toggles `# ` on every selected line; Ctrl+Enter runs; Ctrl+' submits (Cmd on macOS)
- [ ] With the reference revealed: Tab inside the read-only reference viewer changes neither editor, and
      Ctrl+Enter there runs exactly once

### Notes

- **Long paths on Windows**: drill files sit deep in the tree. The code uses `\\?\` extended-length paths
  (`core/paths.py`), so it works even with `LongPathsEnabled = 0`, but Explorer or PowerShell 5.1 may not open
  files over 260 characters. Enabling long paths or moving the repo to a shorter path avoids that.
- **Changelog**: `problem_dir()` now uses extended-length paths, so long-named problem folders such as
  `0141_linked-list-cycle` are found; the `with_tests` count on the dashboard/startup banner goes up accordingly
  (`total` and `solved` are unchanged).

## Layout

```
app.py                 zero-dependency HTTP server + JSON API (problems + /api/playground/*)
core/structures.py     ListNode / TreeNode / Node + (de)serialisers (+ cycle-safe output converters)
core/harness.py        runs your code in a subprocess, converts inputs, compares outputs
core/runner.py         subprocess + 10 s timeout wrapper (run_subprocess: UTF-8, PYTHONHASHSEED=0, no stdin)
core/progress.py       JSON progress log (problems: data/progress.json, drills: data/drill_progress.json)
core/paths.py          lp(): Windows extended-length path helper
data/index.json        the 393-problem list (company %, tier, pattern, notes)
data/patterns.json     70 patterns -> topic + technique template
bank/                  source of the 115 authored problems; `python -m bank.generate` rebuilds problems/
problems/<id>_<slug>/  meta.json · problem.md · tests.json · solution.py · reference.py · my_solution.py
playground/            groups.json, schema, seeding, catalog, runner/driver, api, validate, vendor_editor
playground/drills/     drill content: <track>/<group>/<drill id>/
static/index.html      the whole UI (single file)
static/vendor/         vendored Monaco Editor + VERSIONS.json
tests/                 py -3 -m unittest (fixtures in tests/fixtures/playground/)
```

Statements are paraphrased in our own words; the LeetCode link on every page has the official wording and constraints.
Company frequencies are LeetCode's user-reported tags — a strong proxy, not an official list.
