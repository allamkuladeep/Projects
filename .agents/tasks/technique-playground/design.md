# Technique Playground — Technical Design

Revision 4 (FINAL). Applies the 12 findings of the revision-4 review; see "Review Responses (revision 4)" at the end.

## Overview

The Technique Playground adds ≈ 300–330 small drills (bounds 264–528: 88 groups × 3–6) to the existing stdlib-only DSA Practice app: 18 Track A data-structure groups and 70 Track B pattern groups. Each drill is a directory of authored content (statement, spec, reference, two starters, generator, an optional Variation). Drills run through a new subprocess driver, `playground/driver.py`, which reuses the `core.runner` subprocess + timeout path, `core.harness.compare`, and the `core/structures.py` input converters (output goes through new cycle-safe converters). The driver adds what the problem harness doesn't have: reference-computed expected outputs, seeded random generation, op-sequence class drills, custom checkers, rng injection, and first-failure reporting. The server gets a `/api/playground/...` family of routes in the existing `ROUTES` table. It also gets a POST guard (JSON content type + same-origin `Host`/`Origin`) and a separate drill-progress file managed by `core/progress.py`. The browser UI is a LeetCode-style split-pane workspace in new static files (`static/playground/*`). It uses Monaco Editor 0.52.2, vendored under `static/vendor/`. A fail-closed `python -m playground.validate` checks every drill, every Variation, group counts, and coverage before content counts as done.

Technology stack (locked): Python 3.9+ standard library only (`http.server`, `subprocess`, `json`, `random`, `hashlib`, `importlib`, `unittest`, `concurrent.futures`, `tarfile`, `urllib.request` for the one-time vendoring script). On the front end: vanilla ES2020 JavaScript, no build step, and Monaco Editor 0.52.2 (MIT) as the only third-party asset. Tests use `unittest` (`py -3 -m unittest`).

Verified in this workspace while designing: `py -3` is Python 3.13.1, and `tar.exe` and Node exist (Node isn't needed). `https://registry.npmjs.org/monaco-editor/-/monaco-editor-0.52.2.tgz` downloads (18,441,599 bytes, npm integrity `sha512-GEQWEZmfkOGLdd3XK8ryrfWz3AIP8YymVXiPHEdewrUq7mh0qrKrfHLNCXcbB6sTnMLnOZ3ztSiKcciFUkIJwQ==`). Its `min/vs` tree is 13.9 MB, of which `language/` (TS/CSS/HTML/JSON workers) is 7.2 MB and `nls.messages.*.js` is 1.8 MB. Monaco's bundled Python language config has only one `onEnterRules` entry (indent after `def|class|if|...:`), so this design replaces it.

---

## 1. Repository layout (new and changed files)

```
app.py                                   CHANGED  routes, POST guard, body limits, MIME types, vendor caching, stats merge
core/paths.py                            NEW      lp(): Windows extended-length path helper (see §1.1)
core/runner.py                           CHANGED  extract run_subprocess() (UTF-8 pipes, PYTHONHASHSEED=0); problem_dir() via lp(); run_tests() results unchanged
core/structures.py                       CHANGED  add to_linked_cycle() + "cycle_list" in CONVERT_IN; add to_list_safe(), to_tree_list_safe() (existing functions untouched)
core/progress.py                         CHANGED  drill-progress functions on a separate file data/drill_progress.json
data/patterns.json                       CHANGED  +10 new ids appended (original 60 untouched)
.gitignore                               CHANGED  + data/drill_progress.json, data/playground_work/
README.md                                CHANGED  playground section, validate command, editor version, unsandboxed note, editor checklist
static/index.html                        CHANGED  nav entry, css/js include, router branches, dashboard card hook

playground/__init__.py                   NEW  (empty)
playground/groups.json                   NEW  tracks, 88 groups, bucket ownership, coverage registry (single source of truth)
playground/schema.py                     NEW  spec.json validation (pure functions, no I/O besides args)
playground/seeding.py                    NEW  derive_seed(), size_for(), new_base_seed()
playground/catalog.py                    NEW  scans playground/drills, builds in-memory catalog, mastery aggregation
playground/runner.py                     NEW  server-side: job file, subprocess via core.runner.run_subprocess, result parsing, timeouts
playground/driver.py                     NEW  runs INSIDE the subprocess: python -m playground.driver <job.json>
playground/api.py                        NEW  HTTP handler functions + input validation for /api/playground/*
playground/validate.py                   NEW  python -m playground.validate
playground/vendor_editor.py              NEW  one-time dev tool: download+verify+extract Monaco into static/vendor (network)
playground/drills/<track>/<group_dir>/<drill_id>/...   NEW  content (see §2)

static/playground/playground.js          NEW  picker, session, workspace, console, dashboard card (window.PG)
static/playground/editor.js              NEW  Monaco bootstrap + Python indentation rules + key bindings (window.PGEditor)
static/playground/playground.css         NEW  workspace layout + theme
static/playground/selftest.html          NEW  in-browser editor key-behaviour self-test (should-have)
static/vendor/VERSIONS.json              NEW  pinned version, source URL, integrity, sha256, license
static/vendor/monaco-editor-0.52.2/      NEW  vendored subset (LICENSE, ThirdPartyNotices.txt, min/vs/...)

tests/__init__.py                        NEW
tests/fixtures/playground/...            NEW  fixture drills + fixture groups.json for unit tests
tests/test_pg_seeding.py, test_pg_compare.py, test_pg_schema.py, test_pg_driver.py, test_pg_progress.py,
tests/test_pg_api.py, test_pg_validate.py, test_pg_paths.py, test_regression_problems.py      NEW
```

### 1.1 Windows long paths (hard constraint, verified)

This workspace root is 217 characters long, and `HKLM\...\FileSystem\LongPathsEnabled = 0`. Any path over 260 characters fails with plain paths in both Python 3.13 and PowerShell 5.1:
- `os.path.exists` on the existing `problems/0141_linked-list-cycle/reference.py` (262 chars) returns `False`.
- The vendored `codicon.ttf` path is about 296 chars.
- Every drill file path is about 290–330 chars.

Prefixing with `\\?\` was verified to work for `open`/`read`/`write`, `os.makedirs`, `os.scandir`, `pathlib.rglob`, `importlib.util.spec_from_file_location`, `shutil.rmtree`, and as a subprocess argument.

Design rule: there is a new module, `core/paths.py`, with:

```python
def lp(p) -> Path:
    """Absolute path with the Windows extended-length prefix (\\\\?\\ or \\\\?\\UNC\\); identity on non-Windows."""
```

Every filesystem access in the new code goes through `lp()`. That covers `playground/catalog.py`, `driver.py`, `runner.py` (the job paths written into `job.json` are `lp` strings), `validate.py`, `api.py` (the work dir), `core/progress.py` (cheap, consistent), and `vendor_editor.py`. Two existing call sites are also changed to use it:
- `core/runner.problem_dir()` returns `lp(match)`. This fixes long-named problem folders, and AC34's regression on problem 141 depends on it.
  - Visible side effect (intended, documented in the README changelog): today `problems/0141_linked-list-cycle/tests.json` fails `exists()` because its path is 262 chars, so `has_tests(141)` is `False`. After the change it is `True`, and `with_tests` in `/api/stats` and the startup banner goes up by every long-named problem folder that has tests. `total` and `solved` are unchanged (AC33). `tests/test_regression_problems.py` asserts `app.has_tests(141) is True`.
- `app.Handler._static` builds `lp(STATIC) / rel`.
  - The static containment check no longer relies on `resolve()`, because `ntpath.normpath` doesn't collapse `..` after `\\?\`. Instead, `rel = posixpath.normpath(unquote(path).lstrip("/"))` is computed first. It's rejected with 404 if it starts with `..`, is absolute, or contains `\`, `:`, or `\x00` (a NUL would make `open()` raise `ValueError` → 500). Only then is it joined.

Paths shown to the user (tracebacks, validate output) have the `\\?\<root>\` prefix stripped to a repo-relative form. Temp files live in `%TEMP%` (short). Content branches must create and read drill files with the agent's file-write/read tools (verified to handle a 321-char path in this workspace) or with Python using `lp()`. PowerShell 5.1 cmdlets (`Get-Content`, `Set-Content`, `New-Item`, `Out-File`) fail on these paths and must not be used for drill files.

`bank/generate.py` and `problems/` aren't touched. `bank/generate.py` only writes `problems/<NNNN_slug>/`. Playground content lives only under `playground/drills/`, and user work lives under `data/playground_work/`, so neither side can overwrite the other (FR-1.4).

---

## 2. On-disk drill layout

```
playground/drills/<track>/<group_dir>/<drill_id>/
    spec.json        machine-readable spec (schema in §3)
    drill.md         statement for the main contract (Template + Skeleton levels)
    starter.py       Template level: imports, signatures + docstrings, bodies are `pass`
    skeleton.py      Skeleton level: the technique template with key steps as `# TODO:` blanks
    reference.py     complete reference solution of the main contract
    gen.py           def gen(rng: random.Random, size: int) -> dict
    checker.py       ONLY if spec.compare == "custom": def check(inp, got, expected) -> True | False | str
    variation/       ONLY if "variation" in spec.levels
        drill.md, starter.py, reference.py, gen.py, checker.py (iff variation.compare == "custom")
```

- `<track>` is `ds` (Track A) or `patterns` (Track B).
- `<group_dir>` is the group id lower-cased (`DS_SLL` → `ds_sll`, `TWOPTR` → `twoptr`).
- `<drill_id>` matches `^[a-z0-9]+(?:-[a-z0-9]+)*$`, is ≤ 48 chars, and must start with `<group_slug>-`, where `group_slug = group.lower().replace("_", "-")`. Examples: `ds-sll-reverse`, `twoptr-count-pairs-below-target`. This prefix rule makes ids globally unique by construction across parallel branches and across tracks (FR-3.4). Validate and the catalog both enforce it.
- The directory name must equal `spec.id`, the group dir must equal `spec.group.lower()`, and the track dir must equal `spec.track`.
- Directories under `playground/drills/` are not Python packages. The driver and validate load modules by file path with `importlib.util.spec_from_file_location`.
- Variation design (A3): a Variation is a sub-contract of a drill, not a separate drill. It has its own statement, reference, starter, generator, samples, and optional checker, and it appears as the third level in the level switcher. Variations have no skeleton. This keeps "every drill has Template + Skeleton" true while meeting "every group has ≥ 1 Variation". The alternative, separate variation drills, would each need their own skeleton and would inflate the 3–6 counts. That alternative was rejected.

### 2.1 Python file rules (all drill code files)

- Imports allowed: the standard library and `core.structures` (`ListNode`, `TreeNode`). No imports from other drills.
- `starter.py`, `skeleton.py`, and `reference.py` begin with this header. Further stdlib imports may follow it (for example `import random` when the drill has `rng_param`, `import heapq`, `from collections import deque`). This is a content convention; validate does not check the header.
  ```python
  from typing import List, Optional
  from core.structures import ListNode, TreeNode
  ```
- Function drills define a module-level function named `spec.entry`, with parameters in `spec.params` order (+ `rng_param` last if declared). Class drills define a module-level class named `spec.entry`, with methods named in `spec.methods`. Class drills with `rng_param` take it as the **last constructor parameter** (keyword-passable, named exactly `rng_param`) and store it on the instance; methods never receive it (§5.4).
- `rng_param` fairness rule (content; validate enforces it with `RNG_COMPARE`, §9): if a contract sets `rng_param`, either its output must be rng-independent (for example randomized quickselect returns the k-th value whatever the pivots) or its `compare` must be `custom` (the checker validates the property, for example "the sample is a valid k-subset"). With a non-custom compare, a user must not be forced to consume `rng` in the reference's exact order.
- Decision: function drills use plain module-level functions, not LeetCode's `class Solution`. Drills are technique templates, and dropping the wrapper keeps starters, skeletons, and checkers short. The existing problem pages keep `class Solution`.
- `starter.py`: signatures and docstrings only, with bodies of `pass` (class `__init__` too). Contains no `TODO` (validate enforces it with `STARTER_TODO`, §9, for `starter.py` and `variation/starter.py`, so Template stays distinct from Skeleton). An unmodified starter must fail at least one sample on **Run**, not only on Submit (validate enforces it with `STARTER_PASSES_SAMPLES`, §9; AC21): when the starter's natural "empty" answer (`None`, `-1` via `node_index`, an untouched in-place argument, all-`None` per-op returns) would match every sample, add a sample it gets wrong.
- `skeleton.py`: the full technique scaffold, with ≥ 1 `# TODO:` line marking each blank. A blank's body is `pass` or a placeholder expression, so the file compiles and fails.
- Fail-fast rule (validate enforces it, §9 `STARTER_TIMEOUT`/`SKELETON_TIMEOUT`): an unmodified `starter.py` or `skeleton.py` must fail by wrong answer or exception, never by looping or running slowly. A blank inside a loop body must either keep the loop's progress step pre-filled (for example `lo = mid + 1` is given and only the condition is blank) or be `raise NotImplementedError("TODO: <what goes here>")`. Never leave `pass` as the only statement in a `while` body whose condition depends on the blank.
- `reference.py`, `gen.py`, `checker.py`, and `drill.md` must not contain `TODO`, `TBD`, or `FIXME` (word-boundary match, case-sensitive).
- `gen(rng, size)` must use only `rng` for randomness (never the global `random`, `time`, `os.urandom`, or `id()`). Iterating a `set` of `str` is still discouraged (sort it first), but it is no longer a reproducibility hazard: every driver subprocess runs with `PYTHONHASHSEED=0` (§5.1), so hash order is identical across processes. It must return JSON-compatible values: dict/list/str/int/float (finite)/bool/None. For function drills it returns `{param: value}` with exactly `spec.params` as keys. For class drills it returns `{"ops": [entry, m1, ...], "args": [[ctor args], [...], ...]}`. Every value must satisfy the documented constraints for that `size`. `size` runs from `min_size` to `max_size`, and gen decides what size means (array length, op count, node count).
- Class-drill generators emit only methods listed in `spec.methods`, and only in situations `drill.md` defines (for example, `pop` on empty is emitted only if drill.md defines its sentinel return).
- Outputs must be JSON-representable and finite. No NaN/inf: the driver serializes with `allow_nan=False`.
- Performance budget: the reference must finish samples + 200 random cases in ≤ 2 s total on a typical laptop. Validate enforces this mechanically with `REF_SLOW` (§9): the reference-as-user run's user-phase `runtime_ms` must be ≤ `2000 * count / 200` ms at the validate `--count` (2,000 ms at the default 200), which keeps a 100-case Submit at about 2–2.5 s, inside AC23's 5 s. Class drills cap at ≤ 2,000 ops per case: the schema requires `max_size <= 2000` on class contracts (§3.2.1), and `GEN_JSON` fails any generated case with `len(ops) > 2000` (§9), so every generated case can be pasted back as a custom testcase (§7.3). Where the drill targets a complexity, choose `max_size` so an asymptotically worse brute force exceeds the timeout or the generator produces cases it gets wrong (NFR-4).

### 2.2 drill.md template (validate requires these six `## ` headings, any order)

```markdown
# <Title>

**<Difficulty>** · <Group name> — <one-line technique>

## Goal
What to implement and which technique it practises.

## Contract
Exact signature(s). For class drills: constructor and every method with argument types and return value.
Sentinels for every edge case gen can produce (e.g. `pop()` on empty returns `None`; missing key returns `-1`).
For linked lists/trees: wire format (`[1,2,3]`, level-order with `null`), cycle `pos` convention when used.

## Edge cases
Bullet list: empty input, single element, duplicates, missing key, negative values... exactly what gen emits.

## Examples
At least one worked example (input → output with a short explanation); the first sample must appear here.

## Constraints
Bounds that match gen at max_size (e.g. `0 <= len(nums) <= 20000`, `-10^9 <= nums[i] <= 10^9`, ops ≤ 2000).

## Target complexity
Time and space (must equal spec.complexity).
```

Hints are not in drill.md. They live in `spec.hints` and are revealed one at a time in the Hints tab.

---

## 3. spec.json schema (exact)

`schema.py` holds the schema as Python code. There is no JSON-Schema library because the project is stdlib-only. `validate_spec(spec, *, groups, patterns, coverage_ids) -> list[str]` returns error strings, empty when valid. Unknown top-level keys are an error, to catch typos.

Type words used in the tables below (global rule, applies to every field in §3 and to the API in §7.3):
- **int** means `type(x) is int`. `bool` is never an int (`"schema": true` and `"order": true` are errors).
- **number** means `type(x) is int` or (`type(x) is float` and `math.isfinite(x)`). Never `bool`.
- **str** means `type(x) is str`; lengths are in characters.
- **identifier** means `isinstance(s, str) and s.isidentifier() and not keyword.iskeyword(s)`.
- **list[T]** / **object** mean `type(x) is list` / `type(x) is dict`, with every element/value checked against T.

### 3.1 Top-level fields

| Field | Type | Required | Rules |
|---|---|---|---|
| `schema` | int | yes | must be `1` |
| `id` | str | yes | regex `^[a-z0-9]+(?:-[a-z0-9]+)*$`, len 3..48 (keeps paths manageable, §1.1), starts with `<group_slug>-`, globally unique |
| `title` | str | yes | 1..80 chars |
| `track` | str enum | yes | `"ds"` \| `"patterns"`; must equal the group's track |
| `group` | str | yes | id of a group in `playground/groups.json` |
| `topic` | str | yes | must equal the group's topic exactly: Track A → `groups.json` group `topic`; Track B → `patterns.json[group].topic`. A checked mirror (FR-1.2); the catalog still derives the topic from the group, so there is one source of truth |
| `pattern_ids` | list[str] | yes | 1..4 unique ids, each in `data/patterns.json`; for `track == "patterns"`, `pattern_ids[0] == group` |
| `covers` | list[str] | yes (may be `[]`) | unique coverage ids from `groups.json.coverage` |
| `order` | int | yes | 1..99, picker order within the group; unique within the group |
| `difficulty` | str enum | yes | `"Easy"` \| `"Medium"` \| `"Hard"` |
| `companies` | list[str] | yes | 1..5 unique of `"google"`, `"amazon"`, `"meta"`, `"apple"`, `"microsoft"` |
| `levels` | list[str] | yes | must contain `"skeleton"` and `"template"`; may contain `"variation"`; unique, no other values; `"variation"` present ⇔ `variation` object present |
| `hints` | list[str] | yes | 1..5 non-empty strings, each ≤ 400 chars |
| `complexity` | object | yes | `{"time": str 1..60, "space": str 1..60}` |
| *contract fields* | | | see §3.2 (describe the main contract) |
| `variation` | object | iff `"variation"` in levels | see §3.3 |

### 3.2 Contract fields (top level for the main contract, and repeated inside `variation`)

| Field | Type | Required | Rules |
|---|---|---|---|
| `kind` | str enum | yes | `"function"` \| `"class"` |
| `entry` | str | yes | Python identifier; function name (function) or class name (class) |
| `params` | list[str] | function: yes; class: must be absent | unique identifiers, 0..8; keys of every function input dict |
| `methods` | list[str] | class: yes; function: must be absent | unique identifiers 1..20, excluding the constructor; the only op names allowed after `ops[0]` |
| `arg_types` | object | function: no (default `{}`); class: must be absent | `{param: "list"\|"tree"\|"graph"\|"cycle_list"}`; class args use the `{"list": [...]}` / `{"tree": [...]}` / `{"cycle_list": {...}}` wrapper convention of `core.harness.run_class` instead |
| `return_type` | str \| null | function: no (default null); class: must be absent | `"list"`, `"tree"`, `"graph"`, `"node_index"`, or `null` |
| `output_from` | str | function: no (default `"return"`); class: must be absent | `"return"` \| `"arg:<param>"` \| `"return+arg:<param>"` |
| `compare` | str enum | yes | `"exact"` \| `"unordered"` \| `"unordered_deep"` \| `"float"` \| `"float_list"` \| `"custom"` |
| `float_tol` | number | no (default `1e-6`) | 0 < tol ≤ 1e-2; used by float modes |
| `rng_param` | str | function: no; class: no | identifier; the driver passes a seeded `random.Random` as this keyword arg to both reference and user (separate objects, same seed). Function: a call kwarg. Class: a keyword arg to the **constructor only**, never to methods (§5.4). Content rule: output rng-independent, or `compare: "custom"` (§2.1; validate `RNG_COMPARE`) |
| `samples` | list[object] | yes | 2..10 items, each `{"input": <input>, "output": <expected>}` (optional `"note": str ≤ 200`). Input shape per kind (function: dict with keys == params; class: `{"ops": [...], "args": [...]}`). `output` is the hand-authored expected value; validate checks the reference reproduces it under `compare` (custom: the checker accepts it) |
| `min_size` | int | no (default 0) | 0..max_size |
| `max_size` | int | yes | function: 1..200000; class: 1..2000 (the op cap, §2.1) |
| `timeout_s` | number | no (default 10) | 1..20; whole Run/Submit wall time |

There is no per-drill random-case count. Submit always runs samples + `playground.seeding.DEFAULT_COUNT = 100` random cases unless the request passes `count` (1..200) (FR-7.2, AC23). A `random_cases` key in a spec is an unknown-key error.

#### 3.2.1 Cross-field rules (enforced by `schema.validate_spec`, each violation is a `SCHEMA` error)

Function contracts (`kind == "function"`):
- `arg_types` keys ⊆ `params`; values ∈ `{"list", "tree", "graph", "cycle_list"}`.
- `output_from == "arg:<p>"` or `"return+arg:<p>"` requires `<p> ∈ params` and `arg_types.get(p) != "cycle_list"` (the driver's `OUT` table, §5.2, has no `cycle_list` entry; to compare a de-cycled list, return it instead).
- `return_type` must be `null`/absent when `output_from == "arg:<p>"` (the return value is not compared).
- `return_type == "node_index"` requires exactly one param whose `arg_types` value is `"list"` or `"cycle_list"`, and `output_from == "return"`.
- `return_type == "cycle_list"` is not allowed (not in the enum).
- `rng_param ∉ params` and `rng_param != entry`.
- `methods` must be absent.

Class contracts (`kind == "class"`):
- `params`, `arg_types`, `return_type`, and `output_from` must all be absent.
- `entry ∉ methods`.
- `rng_param` is optional. When present: `rng_param != entry` and `rng_param ∉ methods`. It is injected into the constructor only (§5.4 class step 2).
- `max_size <= 2000` (the class op cap; `gen` must emit `len(ops) <= 2000`, checked by `GEN_JSON`, §9).

Both kinds:
- `compare == "custom"` ⇔ the contract's directory has `checker.py`.
- `float_tol` is only allowed when `compare ∈ {"float", "float_list"}`.
- `min_size <= max_size`.
- Every sample input has the exact shape of §5.4 for its kind (function: key set == `set(params)`; class: `{"ops", "args"}` with `len(ops) == len(args)`, `ops[0] == entry`, `ops[1:]` ⊆ `methods`).

Compare-mode naming: the orchestrator brief called the nested mode "nested-unordered". FR-7.5 requires keeping existing harness names, so the enum value is `unordered_deep`. `any_of` from the harness is not allowed for drills because expected values are produced by the reference.

### 3.3 `variation` object

Required keys: `title`, `hints` (1..5), `complexity`, `covers` (may be `[]`), and the full contract field set from §3.2 (`kind`, `entry`, `params`/`methods`, `compare`, `samples`, `max_size`, plus optionals). Nothing is inherited except `id`, `track`, `group`, `topic`, `pattern_ids`, `difficulty`, and `companies` (a `topic` key inside `variation` is an unknown-key error). The §3.2.1 cross-field rules apply to the variation contract independently. The files live in `variation/`.

### 3.4 Worked examples (normative format)

Function drill, `playground/drills/patterns/twoptr/twoptr-count-pairs-below-target/spec.json`:

```json
{
 "schema": 1,
 "id": "twoptr-count-pairs-below-target",
 "title": "Count pairs with sum below target (sorted array)",
 "track": "patterns",
 "group": "TWOPTR",
 "topic": "Two Pointers & Sliding Window",
 "pattern_ids": ["TWOPTR"],
 "covers": [],
 "order": 1,
 "difficulty": "Easy",
 "companies": ["google", "meta", "amazon"],
 "levels": ["skeleton", "template", "variation"],
 "hints": ["If nums[l] + nums[r] < target, every index between l and r also pairs with l."],
 "complexity": {"time": "O(n)", "space": "O(1)"},
 "kind": "function",
 "entry": "count_pairs_below",
 "params": ["nums", "target"],
 "compare": "exact",
 "samples": [
  {"input": {"nums": [-1, 1, 2, 3, 5], "target": 4}, "output": 5},
  {"input": {"nums": [], "target": 0}, "output": 0}
 ],
 "min_size": 0,
 "max_size": 50000,
 "variation": {
  "title": "Count pairs with sum in [lo, hi]",
  "hints": ["count(<= hi) - count(<= lo - 1)."],
  "complexity": {"time": "O(n)", "space": "O(1)"},
  "covers": [],
  "kind": "function",
  "entry": "count_pairs_in_range",
  "params": ["nums", "lo", "hi"],
  "compare": "exact",
  "samples": [
   {"input": {"nums": [1, 2, 3, 4], "lo": 4, "hi": 5}, "output": 3},
   {"input": {"nums": [5], "lo": 0, "hi": 10}, "output": 0}
  ],
  "max_size": 50000
 }
}
```

Class drill, `playground/drills/ds/ds_stack/ds-stack-min-stack/spec.json` (contract excerpt):

```json
{
 "kind": "class",
 "entry": "MinStack",
 "methods": ["push", "pop", "top", "get_min", "size"],
 "compare": "exact",
 "samples": [
  {"input": {"ops": ["MinStack", "push", "push", "get_min", "pop", "get_min", "pop", "pop"],
             "args": [[], [3], [1], [], [], [], [], []]},
   "output": [null, null, null, 1, 1, 3, 3, null]}
 ],
 "max_size": 2000
}
```

Here drill.md defines `pop()`/`top()`/`get_min()` on empty as returning `None`. The expected list has `null` at index 0 for the constructor, the same as LeetCode and `core.harness.run_class`.

`gen.py` shape:

```python
def gen(rng, size):
    nums = sorted(rng.randint(-10**6, 10**6) for _ in range(size))
    target = rng.randint(-2 * 10**6, 2 * 10**6)
    return {"nums": nums, "target": target}
```

`checker.py` shape (custom compare). It returns `True`, or `False`/a reason string on failure:

```python
def check(inp, got, expected):
    # inp: fresh deep copy of the JSON input; got/expected: normalized JSON values
    ...
```

For class drills with `compare == "custom"`, `check` receives `inp = {"ops", "args"}`, `got` = the user's per-op list, and `expected` = the reference's per-op list.

Checker totality (normative; validate enforces it with `CHECKER_FRAGILE`, §9): `check` must be total over any JSON value for `got`: `None`, int, float, bool, str, list, dict, wrong lengths, wrong element types, nested empties (`[[]]`, `[{}]`), and the driver's marker dicts `{"__unserializable__": ...}` and `{"__invalid_structure__": ...}` (§5.2). `{"__truncated__": ...}` never reaches a checker: truncation (§5.6) is applied when the result is written, after comparison. For any malformed `got` it returns `False` or a reason string (for example `"expected a list of node ids, got int"`). It may only raise on a bug in the checker itself. The recommended opening is a shape guard:

```python
def check(inp, got, expected):
    if not isinstance(got, list) or len(got) != len(expected):
        return f"expected a list of length {len(expected)}"
    ...
```

### 3.5 New structure conversions (`core/structures.py`)

- `to_linked_cycle(value)`: `value = {"values": [..], "pos": int}`. It builds the chain and, if `0 <= pos < len(values)`, links `tail.next = nodes[pos]`. `pos = -1` means no cycle (the LeetCode convention, FR-1.6). It is registered as `CONVERT_IN["cycle_list"]`. Adding a dict key doesn't affect existing problems.
- Cycle-safe output converters (new; `to_list` and `to_tree_list` stay unchanged, so problems are unaffected). The existing `to_tree_list` has no visited set, so a cyclic or shared-node user tree loops until timeout with unbounded memory, and `to_list` silently truncates at 10,000 nodes. The driver therefore never uses them for output.
  ```python
  SAFE_CAP = 1_000_000
  def to_list_safe(head, cap=SAFE_CAP):
      """Values of the chain. Returns {"__invalid_structure__": reason} on a revisited node or > cap nodes."""
      out, seen = [], set()
      while head is not None:
          if id(head) in seen: return {"__invalid_structure__": "list has a cycle"}
          if len(out) >= cap:  return {"__invalid_structure__": f"list over {cap} nodes"}
          seen.add(id(head)); out.append(head.val); head = head.next
      return out
  def to_tree_list_safe(root, cap=SAFE_CAP):
      """LeetCode level order like to_tree_list, but each non-None node may be enqueued once.
      A node reached twice -> {"__invalid_structure__": "tree has a cycle or shared node"};
      more than cap nodes -> {"__invalid_structure__": f"tree over {cap} nodes"}."""
  ```
  Both are pure and iterative (no recursion). `getattr(node, "val", <missing>)` failures (a non-node object linked in) also return `{"__invalid_structure__": "non-node object in list|tree: <type name>"}`.
- `return_type: "node_index"` is handled in `playground/driver.py`, not in structures, because it needs the node list of the call. The spec must have exactly one param with `arg_types` `"list"` or `"cycle_list"`. Before the call, the driver records `id(node) → index` for that argument's nodes, then maps the returned node to its index (`None` → `-1`, unknown node → `"<foreign node>"`, which fails the comparison). Used for "cycle start", "middle node", and "kth from end".
- `output_from: "arg:<p>"` compares the mutated argument after the call, converted with the driver's `OUT[arg_types[p]]` (§5.2) when typed (`list`/`tree`/`graph` only; `cycle_list` is rejected by §3.2.1, so the lookup can't `KeyError`). `"return+arg:<p>"` compares `[return_value, arg_state]`. This is the drill equivalent of the harness's `expect_arg` for in-place techniques.

---

## 4. Canonical groups, new pattern ids, coverage, and bucket ownership

### 4.1 `playground/groups.json` (single source of truth, authored by the infra branch)

```json
{
 "tracks": [{"id": "ds", "name": "Data Structures"}, {"id": "patterns", "name": "Algorithm Patterns"}],
 "buckets": {"1": "DS-linear", "2": "DS-trees-heaps-tries", "3": "DS-advanced", "4": "PAT-arrays",
             "5": "PAT-stack-bs-ll", "6": "PAT-trees-graphs", "7": "PAT-heap-bt-greedy", "8": "PAT-dp", "9": "PAT-math-misc"},
 "groups": [
  {"id": "DS_SLL", "track": "ds", "bucket": 1, "topic": "Linear Structures", "name": "Singly linked list",
   "technique": "Node rewiring with dummy head; iterative/recursive reversal; fast/slow pointers",
   "pattern_ids": ["LLBASIC", "LLCYCLE", "LLMERGE"]},
  {"id": "TWOPTR", "track": "patterns", "bucket": 4}
 ],
 "coverage": [
  {"id": "sll.insert_head", "label": "Singly linked list: insert at head", "owner": "DS_SLL"}
 ]
}
```

- Track A group entries carry `topic`, `name`, `technique`, and `pattern_ids`. The pattern ids are the recommended tags for that DS group's drills and drive Related Problems.
- Track B group entries carry only `id`, `track`, and `bucket`. Topic, name, and technique are read from `data/patterns.json`, so no value is duplicated.
- Every group has `min_drills: 3` and `max_drills: 6`, implied, not stored.
- `coverage[].owner` is the group expected to provide the covering drill. Validate accepts coverage from any drill (main or variation `covers`), but the owner tells the parallel branch it is responsible.
- Content branches never edit `groups.json` or `patterns.json`. If a branch needs a change, that is an integration issue.

### 4.2 New pattern ids appended to `data/patterns.json` (exact values)

The 60 existing entries are left byte-for-byte unchanged in content, and new keys are appended after `DIVCONQ`. The rule for adding an id (FR-1.5): the gap goes under an existing id when that id's `name` or `technique` already names the technique. Otherwise it gets a new id.

| id | topic | name | technique |
|---|---|---|---|
| `MAJORITY` | Arrays & Hashing | Boyer-Moore majority vote | Keep candidate + count, cancel pairs of different values, verify in a second pass; n/3 variant keeps two candidates |
| `COORDCOMP` | Arrays & Hashing | Coordinate compression | Sort unique values and map value -> rank (dict or bisect) to shrink sparse coordinates before a BIT, grid or difference array |
| `RANGEPREFIX` | Arrays & Hashing | Difference array & 2-D prefix sums | Range add via diff[l]+=v, diff[r+1]-=v then prefix; 2-D inclusion-exclusion prefix for O(1) submatrix sums and 2-D range updates |
| `ORDEREDSET` | Binary Search | Ordered set via bisect (sorted list) | bisect_left/bisect_right + insort on a sorted list: floor/ceiling, rank, range count, nearest value in a sliding window |
| `SHORTPATH` | Graphs | Shortest paths beyond Dijkstra | Bellman-Ford V-1 relaxations + extra pass for negative cycles; Floyd-Warshall over k; A* with admissible heuristic; 0-1 BFS with deque |
| `SCC` | Graphs | Strongly connected components | Tarjan low-link with stack or Kosaraju two-pass DFS (graph + transpose); condense SCCs into a DAG |
| `DPTREE` | Dynamic Programming | Tree DP / rerooting | Post-order returns per-subtree states (take/skip, best downward path); rerooting pushes the parent's contribution down in a second pass |
| `DPDIGIT` | Dynamic Programming | Digit DP | Count numbers <= N with a property: memo over (pos, tight, started, state) scanning digits most-significant first |
| `MITM` | Advanced | Meet in the middle | Split items in half, enumerate 2^(n/2) subset sums per half, sort one side and combine with binary search or two pointers |
| `NUMTHEORY` | Bit Manipulation & Math | Number theory & modular arithmetic | Euclid gcd/lcm, sieve of Eratosthenes / smallest prime factor, Fermat modular inverse, nCr mod p with factorial tables |

Gaps placed under existing ids, because the existing technique text names them:
- Bit tricks → `BIT`. Fast power → `MATH`.
- KMP, rolling hash, Z-function, Manacher → `STRMATCH` ("string matching / rolling hash").
- Sorting algorithms → `SORTCUSTOM`. FR-3.2 names it, and its technique already lists bucket/counting sort and 3-way partition.
- Monotonic queue → `SWMONO`.
- Line sweep → `INTERVAL`, whose name is "Intervals / Sweep Line".
- Bellman-Ford with k stops → `DIJKSTRA`. Its technique says "k-stops = Bellman-Ford".
- Bipartite, MST (Kruskal + Prim), bridges, articulation points (Tarjan low-link), Euler/Hierholzer → `GRAPHADV`.
- Directed cycle detection (colors) → `TOPO`. Undirected cycle detection (DSU) → `UNIONFIND` ("redundant edges").
- Binary-lifting LCA → `TREEPATH` ("LCA").
- Reservoir sampling → `RANDOM`.

New ids are used only where nothing names the technique. Rerooting tree DP isn't the same as `TREEDFS`'s bottom-up returns, and the brief assigns tree DP to the DP bucket.

After this change, Track B has 70 groups: the 60 existing ids plus these 10.

### 4.3 Track A groups (18)

| Group id | Bucket | Topic | Name | Recommended `pattern_ids` | Coverage ids (all required) |
|---|---|---|---|---|---|
| `DS_DYNARRAY` | 1 | Linear Structures | Dynamic array | `DESIGN` | `dynarray.append_resize`, `dynarray.insert_at`, `dynarray.delete_at`, `dynarray.get_set`, `dynarray.shrink` |
| `DS_SLL` | 1 | Linear Structures | Singly linked list | `LLBASIC`, `LLCYCLE`, `LLMERGE` | `sll.insert_head`, `sll.insert_tail`, `sll.insert_at`, `sll.delete_value`, `sll.delete_index`, `sll.search`, `sll.reverse_iter`, `sll.reverse_rec`, `sll.middle`, `sll.kth_from_end`, `sll.detect_cycle`, `sll.cycle_start`, `sll.remove_duplicates`, `sll.merge_sorted`, `sll.palindrome` |
| `DS_DLL` | 1 | Linear Structures | Doubly linked list | `LLBASIC`, `DESIGN` | `dll.sentinels`, `dll.insert_head`, `dll.insert_tail`, `dll.insert_after`, `dll.delete_node`, `dll.move_to_front` |
| `DS_STACK` | 1 | Linear Structures | Stack | `STACK`, `DESIGNQ` | `stack.array`, `stack.linked`, `stack.min_stack` |
| `DS_QUEUE` | 1 | Linear Structures | Queue / deque | `DESIGNQ` | `queue.two_stacks`, `queue.circular_buffer`, `queue.deque` |
| `DS_HEAP` | 2 | Trees & Heaps | Binary heap | `HEAP` | `heap.push`, `heap.pop`, `heap.heapify`, `heap.sift_up`, `heap.sift_down`, `heap.heapsort`, `heap.decrease_key`, `heap.min_heap`, `heap.max_heap` |
| `DS_TRAVERSAL` | 2 | Trees & Heaps | Binary tree traversals | `TREEDFS`, `TREEBFS` | `trav.preorder_rec`, `trav.inorder_rec`, `trav.postorder_rec`, `trav.preorder_iter`, `trav.inorder_iter`, `trav.postorder_iter`, `trav.level_order`, `trav.morris_inorder` |
| `DS_BST` | 2 | Trees & Heaps | Binary search tree | `BST` | `bst.insert`, `bst.search`, `bst.delete_leaf`, `bst.delete_one_child`, `bst.delete_two_children`, `bst.min_max`, `bst.successor`, `bst.predecessor`, `bst.floor`, `bst.ceil`, `bst.kth_smallest`, `bst.range_query`, `bst.validate` |
| `DS_AVL` | 2 | Trees & Heaps | AVL tree | `BST` | `avl.rotate_left`, `avl.rotate_right`, `avl.rotate_left_right`, `avl.rotate_right_left`, `avl.insert_rebalance`, `avl.height_balance` |
| `DS_TRIE` | 2 | Trees & Heaps | Trie | `TRIE` | `trie.insert`, `trie.search`, `trie.starts_with`, `trie.delete`, `trie.count_prefix`, `trie.wildcard`, `trie.autocomplete` |
| `DS_HASHMAP` | 3 | Hashing | Hash map from scratch | `HASH`, `DESIGN` | `hashmap.chaining`, `hashmap.open_addressing`, `hashmap.put`, `hashmap.get`, `hashmap.remove`, `hashmap.resize` |
| `DS_UNIONFIND` | 3 | Graphs & Sets | Union-Find | `UNIONFIND` | `uf.find_path_compression`, `uf.union_rank_size`, `uf.component_count`, `uf.component_size` |
| `DS_GRAPH` | 3 | Graphs & Sets | Graph representations | `GRAPHDFS`, `GRAPHBFS` | `graph.adj_list`, `graph.adj_matrix`, `graph.add_remove_edge`, `graph.add_remove_vertex`, `graph.edges_to_adj`, `graph.adj_to_edges`, `graph.degree` |
| `DS_SEGTREE` | 3 | Range Queries | Segment tree | `SEGTREE` | `segtree.build`, `segtree.point_update`, `segtree.range_query`, `segtree.lazy_range_update` |
| `DS_FENWICK` | 3 | Range Queries | Fenwick tree (BIT) | `SEGTREE` | `fenwick.point_update`, `fenwick.prefix_query`, `fenwick.range_query`, `fenwick.range_update_point_query` |
| `DS_SPARSE` | 3 | Range Queries | Sparse table | `SEGTREE` | `sparse.build`, `sparse.rmq_query` |
| `DS_LRU` | 3 | Caches | LRU cache | `DESIGN` | `lru.get_put`, `lru.hashmap_dll`, `lru.eviction` |
| `DS_LFU` | 3 | Caches | LFU cache | `DESIGN` | `lfu.get_put`, `lfu.freq_buckets`, `lfu.lru_tiebreak` |

### 4.4 Track B groups (70) with bucket ownership

| Bucket | Groups (directory = lower-cased id under `playground/drills/patterns/`) | Owned coverage ids |
|---|---|---|
| 4 PAT-arrays | `HASH`, `PREFIX`, `KADANE`, `CYCLIC`, `MATRIX`, `TWOPTR`, `FASTSLOW`, `SWFIXED`, `SWVAR`, `MAJORITY`*, `COORDCOMP`* | `misc.boyer_moore` (MAJORITY), `misc.coord_compression` (COORDCOMP) |
| 5 PAT-stack-bs-ll | `STACK`, `MONOSTACK`, `PARSE`, `DESIGNQ`, `BINSEARCH`, `BSANSWER`, `BS2D`, `ORDEREDSET`*, `LLBASIC`, `LLCYCLE`, `LLMERGE` | `misc.bisect_ordered_set` (ORDEREDSET) |
| 6 PAT-trees-graphs | `TREEDFS`, `TREEBFS`, `TREEPATH`, `TREEBUILD`, `BST`, `TRIE`, `GRAPHDFS`, `GRAPHBFS`, `TOPO`, `UNIONFIND`, `DIJKSTRA`, `GRAPHADV`, `SHORTPATH`*, `SCC`* | `tree.lca_binary_lifting` (TREEPATH); `cycle.directed_colors` (TOPO); `cycle.undirected_dsu` (UNIONFIND); `sp.bellman_ford`, `sp.negative_cycle`, `sp.floyd_warshall`, `sp.astar_grid`, `misc.bfs_01` (SHORTPATH); `graph.scc` (SCC); `graph.bipartite`, `mst.kruskal`, `mst.prim`, `graph.bridges`, `graph.articulation`, `graph.euler_hierholzer` (GRAPHADV) |
| 7 PAT-heap-bt-greedy | `HEAP`, `TWOHEAPS`, `KWAY`, `BACKTRACK`, `BTCONSTR`, `GREEDY`, `INTERVAL`, `SEGTREE`, `DIVCONQ` | `sweep.events_active_set` (INTERVAL) |
| 8 PAT-dp | `DP1D`, `DPKNAP`, `DPLIS`, `DP2STR`, `DPGRID`, `DPINTERVAL`, `DPSTATE`, `DPPALIN`, `DPBITMASK`, `DPTREE`*, `DPDIGIT`*, `MITM`* | `dp.tree`, `dp.digit`, `mitm.meet_in_middle` |
| 9 PAT-math-misc | `BIT`, `MATH`, `NUMTHEORY`*, `GEOM`, `STRING`, `STRMATCH`, `SORTCUSTOM`, `RANGEPREFIX`*, `SWMONO`, `DESIGN`, `ITER`, `RANDOM`, `SIM` | `bitm.set_clear_toggle_test`, `bitm.lowbit`, `bitm.popcount`, `bitm.subset_masks`, `bitm.xor_tricks` (BIT); `math.fast_pow_mod` (MATH); `math.gcd_lcm`, `math.sieve`, `math.mod_inverse`, `math.ncr_mod_p` (NUMTHEORY); `strm.kmp_prefix`, `strm.rabin_karp`, `strm.z_function` (STRMATCH; Manacher optional, not a coverage id); `sort.merge`, `sort.quick`, `sort.counting`, `sort.radix`, `sort.quickselect` (SORTCUSTOM); `range.diff_1d`, `range.prefix_2d` (RANGEPREFIX); `monoq.monotonic_queue` (SWMONO); `rand.reservoir` (RANDOM) |

`*` = new id. Buckets 1–3 own the Track A groups in §4.3. Every directory under `playground/drills/` belongs to exactly one bucket, so parallel branches never write the same path.

Refinements to the brief's bucket text, all made so buckets stay disjoint by directory:
- `SORTCUSTOM` and `SWMONO` live in bucket 9, where the brief puts sorting and monotonic queue, even though their topics are Arrays & Hashing and Two Pointers.
- `INTERVAL`, and with it line sweep, lives in bucket 7, where the brief puts Intervals.
- The unassigned "Advanced" groups `SEGTREE` and `DIVCONQ` go to bucket 7, the lightest bucket.
- `MITM` (topic Advanced) goes to bucket 8, as the brief says.

Drill count per group: author 3 drills per group by default, 4–6 where owned coverage needs more. Expected counts: `GRAPHADV` 6, `SORTCUSTOM` 6 (merge, 3-way quicksort with injected rng, counting, radix, quickselect, custom comparator), `BIT` 5, `STRMATCH` 4–5, `SHORTPATH` 4, `NUMTHEORY` 4, `DS_SLL` 5–6, `DS_BST` 4–6. Every group needs ≥ 1 drill with a variation. A coverage id is satisfied by `covers` on a drill's main contract or on its variation, so one drill can cover, for example, `sll.reverse_iter` with `sll.reverse_rec` as its variation. Expected total: ≈ 300–330 drills (bounds 264–528: 88 groups × 3–6), the same figure as the Overview.

### 4.5 Non-duplication rules between Track B and Track A (FR-3.4)

Track B drills may use a data structure but must not have a Track A operation as their primary task. Specifically:

| Track B group | Must NOT be the primary task | Intended focus (guidance) |
|---|---|---|
| `DESIGNQ` | circular queue, queue via stacks, min-stack | max-stack, hit counter, stack via queues, front-middle-back queue, browser history |
| `DESIGN` | LRU, LFU | time-based key-value store, RandomizedSet (class drill with `rng_param` injected into the constructor, `compare: "custom"`; the checker replays ops to know set membership and accepts any member for `get_random`), snapshot array, all-O(1) counter |
| `LLBASIC` / `LLCYCLE` / `LLMERGE` | insert/delete/search, full reverse, middle, kth-from-end, cycle detect/start, remove sorted duplicates, merge two sorted, palindrome | reverse k-group / between, reorder, rotate, partition, swap pairs, odd-even; intersection, find-duplicate (Floyd on array), happy number; merge k lists by divide & conquer, sort list, add two numbers |
| `TREEDFS` / `TREEBFS` | raw pre/in/post/level traversals, Morris | depth, diameter, balanced, max path sum; right view, zigzag, level averages, vertical order |
| `BST` | insert/search/delete/floor/ceil/kth/range/validate/succ/pred | sorted array → balanced BST, two-sum in BST, recover swapped nodes, trim, greater-sum tree |
| `TRIE` | insert/search/startsWith/delete/count/wildcard/autocomplete | replace words with roots, longest word built char by char, max XOR pair (bit trie), word search II on a small board |
| `UNIONFIND` | find/union/count/size API | redundant connection (undirected cycle), equation satisfiability, accounts-merge-lite, islands II online |
| `SEGTREE` | segment tree / Fenwick build/update/query API | count smaller after self, reverse pairs, range-sum with updates *applied* to a problem |
| `HEAP` / `TWOHEAPS` / `KWAY` | implementing a heap | use `heapq` for top-k, running median, k-way merge |
| `GRAPHDFS` / `GRAPHBFS` | representation conversions, degrees | flood fill, components, multi-source BFS |
| `SORTCUSTOM` | heap sort (covered by `DS_HEAP` via `heap.heapsort`) | see §4.4 |

---

## 5. Execution engine

### 5.1 Process model and reuse of the existing path

`core/runner.py` gains one helper, specified exactly. `run_tests` is rewritten to call it:

```python
def run_subprocess(args: list, timeout: float) -> subprocess.CompletedProcess:
    """[sys.executable, *args] in ROOT. Raises subprocess.TimeoutExpired; never UnicodeDecodeError."""
    env = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8", "PYTHONHASHSEED": "0"}
    return subprocess.run([sys.executable, *args], cwd=str(ROOT), capture_output=True,
                          stdin=subprocess.DEVNULL,
                          text=True, encoding="utf-8", errors="replace", timeout=timeout, env=env)
```

`stdin=subprocess.DEVNULL` keeps the child off the server console's stdin: a user's `input()` (common in pasted competitive-programming code) raises `EOFError` immediately, which gives a `runtime_error` with a clear traceback instead of blocking until TLE or swallowing a line typed into the server window. The harness never reads stdin, so `run_tests` is unaffected.

The env vars make the child write UTF-8 on its pipes (on Windows it would otherwise use cp1252), and `errors="replace"` guarantees that a stray byte (a traceback quoting a user's non-ASCII source line, a write to `sys.__stdout__`) can never raise `UnicodeDecodeError` in the server or validate. `PYTHONHASHSEED=0` fixes `str`/`bytes` hash randomisation in every child, so a generator or reference that iterates a `set`/`frozenset` of strings produces the same order in every Submit process. Without it, "Resubmit with this seed" (FR-7.7, AC24) and the 10-submit stability check (AC27) would depend on an unenforceable content rule. `run_tests`'s observable results don't change: the harness prints its JSON with `json.dumps` defaults (ASCII), its stderr is only shown as text, and a fixed hash seed only changes set/dict-of-str iteration order inside the child, which the existing tests.json comparisons don't depend on (the regression test in §12 runs problems 1, 141, and 146 to confirm).

`playground/runner.py` (server side, in-process):

```python
_RUN_SLOTS = threading.BoundedSemaphore(4)

class Busy(Exception): ...

def run_drill(drill, contract: str, level: str, code: str, mode: str, *, cases=None, base_seed=None,
              count=None, timeout=None, limiter=_RUN_SLOTS, user_rng_salt=None) -> dict
```

- `drill` is a catalog `Drill` object. `contract` is `"main"` (levels skeleton/template) or `"variation"`. `level` is the UI level (`skeleton|template|variation`), recorded in the result only. `mode` is `"run"`, `"submit"`, or `"gencheck"`. `gencheck` is validate-only (`code` is ignored, no `user.py` is written); `run_drill` returns the driver's `{"status": "ok"|"fail", "errors": [...]}` unchanged, and maps a timeout or missing result file to `{"status": "fail", "errors": [{"code": "GEN_NONDET", "reason": "gen did not finish within <t>s"}]}` (or `"gen process exited abruptly (code N)"`). `playground.api` validates `mode` itself and only ever passes `run`/`submit`.
- `count` defaults to `seeding.DEFAULT_COUNT` (100) in submit mode and is ignored in run mode.
- Result ownership: the driver writes `level: null` and `wall_ms: null`. After reading `result.json`, `run_drill` sets `result["level"] = level` and `result["wall_ms"]` (perf_counter around the subprocess call, integer ms). It does the same for results it synthesises itself (§5.7).
- It creates `tmp = tempfile.mkdtemp(prefix="pg_")` and writes `user.py` (the code) and `job.json`:
  ```json
  {"drill_dir": "...abs...", "contract": "main", "mode": "submit", "user_file": "...\\user.py",
   "cases": null, "base_seed": 123, "count": 100, "user_rng_salt": null,
   "progress_file": "...\\progress.jsonl", "result_file": "...\\result.json"}
  ```
- It calls `core.runner.run_subprocess(["-m", "playground.driver", job_path], timeout)`. `timeout` defaults to the contract's `timeout_s`. Validate passes `2 × timeout_s` for the reference (it runs the reference as the user, so the reference executes twice) and `min(5, timeout_s)` for the starter and skeleton (§9).
- It reads `result.json`. The driver writes results to a file, not stdout, so user `print`s, or writes to `sys.__stdout__`, can't corrupt the protocol.
- `finally`: `shutil.rmtree(tmp, ignore_errors=True)`. If the directory still exists (a Windows handle released late after a kill), it sleeps 0.2 s and retries once.
- Concurrency: when `limiter` is not `None`, `run_drill` calls `limiter.acquire(timeout=30)` before creating the temp dir and releases it in `finally`. If it can't be acquired within 30 s, it raises `Busy`, and the API maps that to 503 `{"error": "Too many runs in progress, try again"}`. This keeps the threaded server responsive if Run is hammered (NFR-5). `playground.api` is the only caller that uses the default `_RUN_SLOTS`. Validate passes `limiter=None`, so its `--jobs` pool alone bounds concurrency and `Busy` can never occur in validate.

### 5.2 Driver (`python -m playground.driver <job.json>`), runs inside the subprocess

Setup, as the first statements of `main()` before any drill import: `sys.dont_write_bytecode = True` (no `__pycache__/` is written into drill content dirs, and parallel validate subprocesses never race on `.pyc` files), `sys.setrecursionlimit(20000)`, and `threading.stack_size(128 * 1024 * 1024)` (on `ValueError`, retry with 64 MiB; on a second failure keep the default stack). All work runs in one worker thread, so deep user recursion doesn't crash the Windows main-thread stack, and the main thread joins it. Verified on this machine (Python 3.13.1, Windows): `threading.stack_size(256 MiB)` raises `ValueError: size not valid`; 128 MiB is accepted and a 19,000-deep recursion completes in the worker thread. `progress(obj)` appends one JSON line to `progress_file` and flushes it with `os.fsync`-free `flush()`.

1. **Load contract.** Read `spec.json`. For `contract == "variation"`, use `spec["variation"]` and files under `variation/`. Exceptions → result `internal_error`, `internal_stage: "driver"`. Job `mode` is one of `run`, `submit`, or `gencheck`. `gencheck` (validate only, §9) imports only `gen.py`, runs the `GEN_NONDET`/`GEN_JSON` checks, writes `{"status": "ok" | "fail", "errors": [...]}`, and exits; it never imports reference or user code.
2. **Reference phase** (`progress({"phase": "reference"})`). Import `reference.py` as module `pg_reference`, `gen.py` as `pg_gen`, and `checker.py` as `pg_checker` when compare is custom. Any exception → `internal_error`, `internal_stage: "reference_import"`.
3. **Build cases.**
   - Run mode: `job.cases` (custom inputs, already shape-validated by the API) or, if null, the spec samples. Each case is `{"index": j, "kind": "sample" | "custom", "seed": null, "size": null, "input": ...}`. `kind` is `"sample"` iff the input deep-equals a spec sample input.
   - Submit mode: all samples (kind `"sample"`), then for `i in range(count)` (`count` from `job.json`, always set by `run_drill`): `seed_i = derive_seed(base_seed, i)`, `size_i = size_for(i, count, min_size, max_size)`, `input = gen(random.Random(seed_i), size_i)`, with kind `"random"`.
   - A gen exception, or `json.dumps(input, allow_nan=False)` failing, → `internal_error`, `internal_stage: "gen"`, with that seed/size in `error`.
4. **Expected outputs.** For each case, `progress({"phase": "reference", "case": index, "kind": kind, "seed": seed})`, then `inp = json.loads(json.dumps(case.input))` (a fresh deep copy), then `execute(pg_reference, inp, case)` (§5.4), then `expected = to_json_value(result, who="reference")`.
   - Reference exception on a `custom` case (run mode) → the case is `invalid_testcase` with the reference's exception message. The user's code is still not run for that case.
   - Reference exception on a sample or random case → `internal_error`, `internal_stage: "reference"`.
   - Validate-only check: for samples, `compare(expected, sample.output)` must hold (custom: `check(inp, sample.output, expected)` is `True`). The driver records `sample_mismatch` indices in the result. The server ignores them; validate fails on them.
   - Every expected value is computed and frozen as JSON **before user code is imported**, so user code can't influence the reference.
5. **User phase** (`progress({"phase": "user_import"})`). Import `user_file` as module `user_solution` with stdout captured. Any `BaseException` except `KeyboardInterrupt`, or a missing `entry` attribute, or a non-callable entry → `compile_error`, with the traceback (last 4,000 chars, `limit=6`).
6. **Cases.** For each case:
   - `progress({"phase": "user", "case": index, "kind": kind, "seed": seed})`.
   - Fresh deep copy of the input, then `execute(user_solution, ...)` with `redirect_stdout(buf)`, timed with `perf_counter`.
   - Exception (including `SystemExit`) → the case is `runtime_error` with the traceback (`limit=6`, last 4,000 chars). For class drills, `got` = the per-op outputs collected before the failing op (`out[:k]`, already passed through `to_json_value`), and `op_index = k` (§5.4 step 3). For function drills, `got = null`.
   - Otherwise `got = to_json_value(result, who="user")`, then compare (§5.5).
   - Submit mode stops at the first failing case. Run mode runs every case.
7. **Write the result** (`result.json`, §5.6) and exit 0.

Output conversion table (private to the driver; used for **every** output conversion: `return_type`, `arg:<p>`, `return+arg:<p>`, auto-conversion in `to_json_value`, and per-op class returns). `core.structures.CONVERT_OUT`, `to_list`, and `to_tree_list` are never used for output by the playground:

```python
from core.structures import to_list_safe, to_tree_list_safe, graph_to_adj
OUT = {"list": to_list_safe, "tree": to_tree_list_safe, "graph": graph_to_adj}
```

(`graph_to_adj` already keeps a `seen` map, so it terminates on cycles.)

`to_json_value(x, who)`, where `who` is `"user"` or `"reference"`:
1. If `x` is a `ListNode` or `TreeNode` (top level, or a single per-op class return), convert it with `OUT["list"]`/`OUT["tree"]`. Nodes nested deeper inside lists/dicts are not auto-converted, and they fall to step 3's failure.
2. Apply `core.harness._norm` (tuple → list, set → sorted list, dict keys → str).
3. Round-trip through `json.loads(json.dumps(v, allow_nan=False))`.
4. **Any** exception in steps 1–3 (including `TypeError`, `ValueError` for NaN, `RecursionError` from `_norm` or `json.dumps` on a pathologically nested value, and a `sorted()` failure on a mixed-type set) is caught:
   - `who == "user"`: the value becomes `{"__unserializable__": f"{type(e).__name__}: " + safe_repr(x)[:500]}`, where `safe_repr` itself is wrapped (`reprlib.repr`, falling back to `"<unrepresentable {type}>"`).
   - `who == "reference"`: `internal_error`, `internal_stage: "reference"`.

Marker semantics:
- `{"__unserializable__": ...}` and `{"__invalid_structure__": ...}` are ordinary JSON dicts. They never equal an expected value produced by a correct reference, so for the user the case is `wrong_answer`. When the user's top-level `got` is a marker, the driver also sets the case `reason` to the marker's text (for example "list has a cycle").
- If a marker appears in a **reference** output (detected by `_has_marker(expected)`, a top-level or per-op check for those two keys), the result is `internal_error`, `internal_stage: "reference"`.

### 5.3 Seeding and sizes (`playground/seeding.py`, shared by driver, validate, and tests)

```python
MAX_SEED = 2**63 - 1       # largest base seed ACCEPTED from the API (FR-10.2)
JS_SAFE = 2**53 - 1        # every seed the server EMITS fits a JS number (IEEE double) exactly
DEFAULT_COUNT = 100        # Submit's random-case count (FR-7.2); API `count` 1..200 overrides per request
MAX_COUNT = 200
def new_base_seed() -> int: return secrets.randbits(53)
def derive_seed(base: int, tag) -> int:
    h = hashlib.sha256(f"pg:{base}:{tag}".encode()).digest()
    return int.from_bytes(h[:8], "big") & JS_SAFE
def seed_out(base: int):
    """JSON form of a base seed: int when <= JS_SAFE, else its decimal string (only user-supplied seeds can exceed it)."""
    return base if base <= JS_SAFE else str(base)
def size_for(i: int, n: int, lo: int, hi: int) -> int:
    tiny = min(8, n)
    if i < tiny:
        return min(lo + i, hi)                  # 0,1,2,... edge sizes first
    if n - tiny <= 1:
        return hi
    t = (i - tiny) / (n - tiny - 1)
    return lo + round((hi - lo) * t * t)        # quadratic ramp; last case == hi
```

- Per-case generator rng: `random.Random(derive_seed(base_seed, i))`.
- `rng_param` value for the call: `random.Random(derive_seed(case_seed, "rng"))` for random cases, and `random.Random(derive_seed(0, f"rng-case{index}"))` for sample/custom cases. Reference and user each get a separate `Random` constructed from the same seed (FR-7.6).
- Reproduction: case `i` depends only on `(base_seed, i, count, min_size, max_size)` plus the fixed `PYTHONHASHSEED=0` that `run_subprocess` sets for every child (§5.1). "Resubmit with this seed" therefore sends the same `seed` **and** `count`. This gives identical cases across separate Submit processes (AC24), even for a gen that iterates a set of strings.
- Base seed: from the request if supplied (0..MAX_SEED, as an int or a decimal string, §7.3), otherwise `new_base_seed()`. Validate uses fixed seed `20260101` unless `--seed` is passed.
- JS precision (AC24): browsers parse JSON numbers as IEEE doubles, exact only up to 2^53−1. So every seed the server generates (`new_base_seed()`) and every per-case seed (`derive_seed`, masked with `JS_SAFE`) is ≤ 2^53−1, and is emitted as a JSON number. The only seed that can exceed it is a user-supplied base seed; the result echoes it with `seed_out()` as a decimal **string** (`"base_seed": "9007199254740993"`), and the UI resends `base_seed` verbatim (string or number) on "Resubmit with this seed" and in the Copy button. The driver receives the base seed as a Python int in `job.json` either way (the API converts the string form).
- `rng_param` and compare (§2.1): with a non-custom compare the reference's output must not depend on how `rng` is consumed; validate checks this with `RNG_COMPARE` (§9). Mechanism: `run_drill(..., user_rng_salt=S)` writes `"user_rng_salt": S` into `job.json` (validate only; `playground.api` never sets it, and the default `null` keeps the rule above). When it is set, the **user** side's rng for case `index` is `random.Random(derive_seed(S, f"user-rng-case{index}"))` while the reference keeps the normal seed, so running the reference as the user in Run mode on the samples is accepted only if the output doesn't depend on rng consumption.

### 5.4 `execute(module, inp, case)`: function vs class drills

Function drills (`kind == "function"`):
1. `kwargs = {p: CONVERT_IN[arg_types[p]](inp[p]) if p in arg_types else inp[p] for p in params}`. For `node_index`, record the `id → index` map of the typed list argument's nodes before the call.
2. If `rng_param`, add `kwargs[rng_param] = random.Random(rng_seed)` (`rng_seed` per §5.3, including the validate-only `user_rng_salt` override on the user side).
3. `r = getattr(module, entry)(**kwargs)`.
4. Output by `output_from`:
   - `return`: `OUT[return_type](r)` (§5.2), or the node-index mapping, or `r` unchanged.
   - `arg:p`: `kwargs[p]` converted with `OUT[arg_types[p]]` if typed.
   - `return+arg:p`: `[converted r, converted kwargs[p]]`.

Class drills (`kind == "class"`): the same semantics as `core.harness.run_class`, but implemented in the driver because it needs per-op error attribution.
1. `cls = getattr(module, entry)`. `ops[0]` must equal `entry` (the API checks custom cases; gen output is trusted, and a mismatch is an `internal_error` with `internal_stage: "gen"`).
2. `obj = cls(*conv(args[0]), **({rng_param: random.Random(rng_seed)} if rng_param else {}))`. The rng is a keyword arg to the constructor only; methods are always called with positional `conv(args[k])` and never receive it. `rng_seed` uses the same derivation as function drills (§5.3), and the reference and the user each get their own `Random` object. `conv` matches `core.harness.run_class` exactly: each argument that is a single-key dict whose key is in `CONVERT_IN` (`list`, `tree`, `graph`, `cycle_list`) is converted with `CONVERT_IN[key](value)`; everything else passes through.
3. `out = [None]`. For each position `k` in `1..len(ops)-1`: `r = getattr(obj, ops[k])(*conv(args[k]))`, then `out.append(to_json_value(r, who))` (per-op returns that are `ListNode`/`TreeNode` go through `OUT`). If the call raises, the driver records `op_index = k` (index into `ops`, so the constructor is 0) and the partial `out` (entries `0..k-1`), then re-raises to the case handler. A constructor exception gives `op_index = 0` and `out = []`.
4. Result: `out` (list, one entry per op).

### 5.5 Comparison

`compare_case(spec, inp, got, expected) -> (ok: bool, op_index: int|None, reason: str|None)`

- Function drills: modes `exact`, `unordered`, `unordered_deep`, `float`, `float_list` call `core.harness.compare(got, expected, mode, tol=float_tol)` directly. The harness behaviour is reused, so nothing is redefined.
- Accepted leniency (decision, LeetCode-like): `exact` uses Python `==` after JSON round-tripping, so `True == 1`, `False == 0`, and `2.0 == 2` all compare equal. A user returning `1` for an expected `true` passes. Content authors must not write drills whose only point is distinguishing `bool` from `int` (for example a `search()` that must return a bool rather than a count); state the type in drill.md and accept that it isn't machine-checked. A strict bool check was rejected because it would make playground `exact` diverge from the harness mode of the same name (FR-7.5 carries the harness names over) and from the problem pages' behaviour. Mode `custom` calls `pg_checker.check(fresh_inp, got, expected)`. `True` → pass. `False`, or a `str`, → fail, and the string becomes `reason`.
- Class drills, built-in modes: if `len(got) != len(expected)`, fail at `op_index = min(len(got), len(expected))`. Otherwise compare element-wise with `core.harness.compare(got[k], expected[k], mode, tol)`. The first mismatching `k` is `op_index`. So `unordered` on a class drill means "each op's returned list is order-insensitive", for example autocomplete.
- Class drills, custom mode: `check({"ops", "args"}, got, expected)`. `op_index` is null unless the checker returns a reason string starting with `"op <k>:"`. The driver parses it.
- Checker exception, or a return value that isn't `True`/`False`/`str` → `internal_error`, `internal_stage: "checker"`. The user's attempt isn't recorded. Because checkers are required to be total over malformed `got` (§3.4) and validate proves it (`CHECKER_FRAGILE`, §9), this path means a genuine checker bug, not a user bug misattributed to content.

### 5.6 Result shape (driver output; also the API response body)

```json
{
 "status": "accepted | wrong_answer | runtime_error | compile_error | timeout | internal_error | invalid_testcase",
 "mode": "run | submit",
 "level": "skeleton | template | variation",   // set by playground.runner (driver writes null)
 "base_seed": 123456789,            // submit only, else null; seed_out(): int <= 2^53-1, or decimal string for a larger user-supplied seed
 "count": 100,                      // submit only, else null
 "passed": 47, "total": 102,        // total = planned cases (samples + count) ; run: number of cases
 "executed": 48,
 "first_failure": 47,               // index of first non-passing case, or null
 "runtime_ms": 31.4,                // sum of user per-case ms
 "wall_ms": 812,                    // set by playground.runner (subprocess wall time)
 "error": null,                     // message for compile_error / timeout / internal_error
 "internal_stage": null,            // reference_import | gen | reference | checker | driver | null
 "timeout_case": null,              // case summary {index, kind, seed, size} when TLE during a case
 "cases": [ <case>, ... ],
 "sample_mismatch": []              // driver->validate only; stripped by playground.api
}
```

Case object. Run mode and samples include every field. Passing random cases in submit mode include only `index`, `kind`, `seed`, `size`, `passed`, `ms`.

```json
{"index": 47, "kind": "sample | custom | random", "seed": 8812736512, "size": 4096,
 "passed": false, "status": "wrong_answer | runtime_error | invalid_testcase | passed",
 "input": {...}, "expected": ..., "got": ..., "op_index": 12, "reason": null,
 "stdout": "...last 2000 chars...", "error": "...traceback, last 4000 chars...", "ms": 1.92,
 "input_bytes": 51234, "input_truncated": false}
```

- Seeds: case `seed` is always a JSON number ≤ 2^53−1 (`derive_seed` masks with `JS_SAFE`, §5.3). `base_seed` is a number ≤ 2^53−1 unless the user supplied a larger one, in which case it is the decimal string (`seed_out`).
- API-only additions (set by `playground.api`, never by the driver): `"save_error": "<msg>"` when the run/submit code save failed (§7.2), and on submit `"progress"` / `"progress_error"` (§7.2, §11).
- Truncation: if the JSON of `input`, `expected`, or `got` exceeds 256 KB, it is replaced with `{"__truncated__": true, "bytes": n, "preview": "<first 4000 chars>"}`, and `input_truncated: true` is set when the input is the truncated value. The UI disables "Use as testcase" when `input_truncated` or `input_bytes > 65536`, and shows "Too large for a testcase — resubmit with the seed to reproduce."
- Overall status: `accepted` iff every executed case passed and none were skipped. Otherwise it is the status of the first non-passing case (`wrong_answer`, `runtime_error`, `invalid_testcase`). Process-level outcomes (`compile_error`, `timeout`, `internal_error`) override case statuses.

### 5.7 Timeouts and abnormal exits (`playground.runner`)

| Condition | Detected by | Result | Recoverable | Logged |
|---|---|---|---|---|
| `subprocess.TimeoutExpired`, last progress phase `user` | `run_subprocess` raises; read `progress.jsonl` | `timeout`, `timeout_case` = last case line, `error` = "Time Limit Exceeded (<t>s for the whole run)" | yes (user) | no |
| Timeout, last phase `user_import` | same | `timeout`, `timeout_case: null`, `error` mentions top-level code | yes | no |
| Timeout, last line `{"phase": "reference", "case": j, "kind": "custom"}` (Run mode with user-authored cases) | same | `invalid_testcase`, `error` = "Reference did not finish on case j+1 — input outside the drill's constraints?", `timeout_case` = that case summary | yes (user input) | no |
| Timeout, phase `reference` (sample/random case) or none | same | `internal_error`, `internal_stage: "reference"` | no (content bug) | stderr `[playground] internal_error ...` |
| Exit without `result.json`, phase `user*` (e.g. `os._exit`, stack overflow `0xC00000FD`) | missing/invalid result file | `runtime_error`, `error` = "Python process exited abruptly (code N) during case i" + stderr tail (2000) | yes | no |
| Exit without result, phase `reference`/none | same | `internal_error`, `internal_stage: "driver"`, stderr tail | no | stderr |
| `result.json` has `internal_error` | parse | passed through | no | stderr: drill id, contract, stage, first line of error |

Synthesised results (every row above except the pass-through) use the full §5.6 shape with `cases: []`, `passed: 0`, `executed` = number of `user` progress lines seen, `total` = planned cases if known else 0, and `level`/`wall_ms` set by `run_drill`.

The server console log line format is `[playground] internal_error drill=<id> level=<level> stage=<stage>: <first error line>`, printed with `print(..., file=sys.stderr, flush=True)`, matching the app's existing print-based logging. AC28 (TLE within timeout + 2 s): `subprocess.run` kills the child on timeout, and on Windows it then collects pipes. The extra time is only the progress-file read.

---

## 6. Progress (`core/progress.py` extension)

Decision: drill progress goes in a **separate file**, `data/drill_progress.json`, managed by new functions in `core/progress.py` that share its `_lock`. This is the strongest namespace (FR-8.1): numeric problem entries, `progress.load()`, and every existing reader (`api_problems`, `api_stats`, `api_next`) see exactly what they see today. The alternative, a reserved `"__drills__"` key in `progress.json`, would leak into `api_stats`'s `prog.values()` loops. It was rejected.

```python
DRILL_FILE = ROOT / "data" / "drill_progress.json"     # git-ignored
def load_drills() -> dict                                # the drills map {drill_id: entry}; {} if missing/corrupt/wrong shape
def _read_file() -> dict / _write_file(drills: dict)     # internal: own the {"version": 1, "drills": ...} wrapper
def record_drill_submit(drill_id, level, ok, status, passed, total, base_seed, elapsed_s=0) -> dict
def mark_reference_revealed(drill_id, level) -> dict
```

The file shape is `{"version": 1, "drills": {drill_id: entry}}`. Only `_read_file`/`_write_file` see the wrapper; every public function and caller works with the bare `drills` map (`load_drills()["<id>"]` is an entry). `record_drill_submit` and `mark_reference_revealed` return the updated entry. An entry is:

```json
{"status": "todo | attempted | passed", "attempts": 2, "passes": 1,
 "levels_passed": {"skeleton": "2026-10-01T12:00:00", "template": null, "variation": null},
 "first_seen": "...", "last_attempt": "...", "first_pass_at": "...", "time_spent_s": 600,
 "reference_revealed": true, "revealed_levels": ["template"], "reference_revealed_at": "...",
 "history": [{"at": "...", "level": "skeleton", "ok": true, "status": "accepted", "passed": 102, "total": 102, "seed": 123}]}
```

- `_read_file` never raises. A missing file, an `OSError` on read, `JSONDecodeError`/`UnicodeDecodeError`, or a parsed value of the wrong shape all return a fresh empty wrapper `{"version": 1, "drills": {}}`. Shape rule: the parsed value is used only if `type(d) is dict and type(d.get("drills")) is dict`; anything else (a list, `drills` missing or not a dict) is treated as empty. Individual entries that aren't dicts are dropped from the returned map. For corrupt or wrong-shape files it prints `[playground] drill_progress.json unreadable (<reason>); treating as empty` to stderr **once per process** (a module-level flag). The file isn't rewritten until the next successful write.
- The writer uses the same `_lock`. It writes to `drill_progress.json.tmp`, then `os.replace` (atomic on Windows), to avoid torn files. History is capped at the last 50 entries. Timestamps use the existing `_now()`.
- `record_drill_submit`: `attempts += 1`. If `ok`: `passes += 1`, `levels_passed[level] = levels_passed[level] or now`, `status = "passed"`, `first_pass_at ||= now`. Otherwise, if status is `todo`, it becomes `attempted`.
- Only Submit calls `record_drill_submit` (A6), and never for `internal_error`. `compile_error`, `runtime_error`, `timeout`, and `wrong_answer` record a failed attempt.
- `mark_reference_revealed` sets the flags without touching attempts or status.
- Mastery (A5, computed in `playground/catalog.py`):
  - A drill is *passed* iff `passes > 0`.
  - Group mastery = passed drills / total drills in the group.
  - Per-level breakdown: `by_level[L] = {passed: drills with levels_passed[L], total: drills offering L}`.
- Stats (`app.api_stats`):
  - The existing keys keep their values.
  - It adds `"playground": pg`, computed with a guard so a broken catalog never breaks the Dashboard (§11):
    ```python
    try:
        pg = playground.api.stats_section()
    except Exception as e:
        print(f"[playground] stats unavailable: {e}", file=sys.stderr, flush=True)
        pg = None
    ```
    The import `import playground.api` at the top of `app.py` is itself safe (it loads no data at import). When present, `pg` is shaped as `{drills_total, drills_passed, attempts, by_track: {ds: {total, passed}, patterns: {...}}, by_topic: {"<track>/<topic>": {track, topic, total, passed}}, weakest: [up to 8 groups {group, name, track, passed, total, mastery}]}`. `weakest` is sorted by mastery ascending, then total descending.
  - `activity` merges drill history: `runs += 1`, `passed += ok` per history item, by day. This merge reads only `progress.load_drills()`, which never raises (missing/corrupt → `{}`), so it stays outside the try and doesn't need the catalog.
  - Client side, `PG.dashboardCard(null)` (and `undefined`) returns `''`, so the Dashboard renders normally without the card.

---

## 7. HTTP API

### 7.1 Routes (appended to `ROUTES` in `app.py`; handler functions live in `playground/api.py`)

`DID = r"([^/]+)"`. The route regex deliberately accepts any path segment so that a malformed id reaches the handler and gets a JSON 404, instead of falling through to `_static` (text/plain). Every drill handler in `playground/api.py` starts with:

```python
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

def _drill_or_404(did: str):
    d = get_catalog().drills.get(did) if ID_RE.fullmatch(did) else None
    if d is None:
        raise ApiError(404, "unknown drill")
    return d
```

`app.Handler._dispatch` change: after the route loop, any unmatched path starting with `/api/` returns `404 {"error": "not found"}` as JSON for both GET and POST. Only non-`/api/` GETs reach `_static`.

| Method | Path | Handler | Purpose |
|---|---|---|---|
| GET | `/api/playground/catalog` | `api_catalog(q)` | tracks/topics/groups/drills + mastery + statuses |
| GET | `/api/playground/drill/<id>` | `api_drill(id)` | drill detail, **no reference code** |
| POST | `/api/playground/drill/<id>/reference` | `api_reference(id, body)` | reveal the reference for a level, recorded in progress |
| POST | `/api/playground/drill/<id>/run` | `api_run(id, body)` | samples/custom cases, no progress |
| POST | `/api/playground/drill/<id>/submit` | `api_submit(id, body)` | samples + random, records progress |
| POST | `/api/playground/drill/<id>/save` | `api_save(id, body)` | autosave code for a level |
| GET | `/api/playground/progress` | `api_progress(q)` | `{"drills": {id: entry}}` |

Handlers return either a dict (200) or `(dict, status)`, following the existing tuple convention. `playground.api` raises `ApiError(status, message)` internally, and a decorator applied to every handler converts it. The decorator also maps `CatalogError` (§8) to 500, so a missing or invalid `groups.json`/`patterns.json` never reaches `app.Handler._dispatch`'s `except FileNotFoundError → 404` branch:

```python
def handler(fn):
    @functools.wraps(fn)
    def wrap(*a, **k):
        try:
            return fn(*a, **k)
        except ApiError as e:
            return {"error": e.message}, e.status
        except CatalogError as e:          # raised by catalog.get_catalog() for any groups.json/patterns.json load failure
            print(f"[playground] catalog unavailable: {e}", file=sys.stderr, flush=True)
            return {"error": f"playground catalog unavailable: {e}"}, 500
    return wrap
```

### 7.2 Request and response shapes

**GET catalog** → 200

```json
{"tracks": [{"id": "ds", "name": "Data Structures",
             "topics": [{"name": "Linear Structures", "groups": ["DS_DYNARRAY", "DS_SLL", "..."]}]}],
 "groups": {"DS_SLL": {"id": "DS_SLL", "track": "ds", "topic": "Linear Structures", "name": "Singly linked list",
            "technique": "...", "drill_ids": ["ds-sll-..."], "passed": 1, "total": 5,
            "by_level": {"skeleton": {"passed": 1, "total": 5}, "template": {"passed": 0, "total": 5}, "variation": {"passed": 0, "total": 2}}}},
 "drills": [{"id": "...", "title": "...", "track": "ds", "topic": "...", "group": "DS_SLL", "pattern_ids": ["LLBASIC"],
             "difficulty": "Easy", "companies": ["apple"], "levels": ["skeleton", "template", "variation"], "order": 1,
             "has_variation": true,
             "status": "todo | attempted | passed", "attempts": 0, "passes": 0, "levels_passed": ["skeleton"], "reference_revealed": false}],
 "companies": ["google", "amazon", "meta", "apple", "microsoft"],
 "levels": ["skeleton", "template", "variation"],
 "warnings": ["skipped playground/drills/...: <reason>"]}
```

Per-drill field derivation:
- `has_variation` = `"variation" in levels` (the same value as `Drill.has_variation`).
- `status`, `attempts`, `passes`, `reference_revealed` come from the drill's progress entry, defaulting to `"todo"`, `0`, `0`, `false` when there is none.
- `levels_passed` (a list here) = `[L for L in ("skeleton", "template", "variation") if entry["levels_passed"].get(L)]`, i.e. the levels whose timestamp in the progress entry's `levels_passed` dict is non-null. `[]` when there is no entry.

Ordering:
- Tracks: `ds`, then `patterns`.
- Topics within a track: the order of first appearance in `groups.json`.
- Groups: `groups.json` order.
- Drills: `(group order, spec.order)`.

`groups.json` lists Track B groups in `patterns.json` order, with new ids placed after the last existing id of the same topic.

**GET drill/<id>** → 200, or 404 `{"error": "unknown drill"}`

```json
{"id", "title", "track", "topic", "group", "group_name", "technique", "pattern_ids", "difficulty", "companies", "levels",
 "statement": "<drill.md>", "hints": [...], "complexity": {"time", "space"},
 "kind", "entry", "params": [...] | null, "methods": [...] | null, "samples": [{"input", "output"}],
 "timeout_s": 10, "random_cases": 100,
 "starters": {"skeleton": "<skeleton.py>", "template": "<starter.py>", "variation": "<variation/starter.py>"},
 "variation": null | {"title", "statement", "hints", "complexity", "kind", "entry", "params", "methods", "samples", "timeout_s"},
 "work": {"skeleton": {"code": "...", "saved_at": 1764590000000} | null, "template": null, "variation": null},
 "progress": <entry> | null,
 "related": [{"id": 208, "title": "Implement Trie", "difficulty": "Medium", "tier": 2, "status": "todo", "has_tests": true}]}
```

- `related` = every `data/index.json` problem whose `pattern_code` is in `pattern_ids`, sorted by `(tier, -score)`, with status from `progress.load()`. `has_tests` = `(problem_dir(pid) / "tests.json").exists()`, wrapped in `try/except FileNotFoundError` → `has_tests: false` (an index entry with no problem folder must not 500 the drill page). For a `TRIE`-tagged drill it is exactly the `pattern_code == "TRIE"` problems (AC17).
- The new pattern ids have no problems, so `related: []`, and the UI shows the empty state.
- The response never contains `reference.py` content (AC16), and a unit test asserts that.
- `random_cases` is always the constant `seeding.DEFAULT_COUNT` (100), included so the UI can label Submit; it is not a spec field.
- Drills without a variation: `starters` has no `"variation"` key, `variation` is `null`, and `work` contains only the keys of the offered levels (`skeleton`, `template`). Drills with a variation have all three keys in `starters` and `work`.
- Data sources: `playground/api.py` loads `data/index.json` itself, once, lazily (module-level cache guarded by a lock), uses `core.runner.problem_dir(pid) / "tests.json"` (via `lp`) for `has_tests`, and `core.progress.load()` for status. It never imports `app`: running `py -3 app.py` makes `app` the `__main__` module, so `import app` would load a second copy (duplicate `INDEX`/`ROUTES`) or create a circular import.

**POST drill/<id>/reference** with body `{"level": "template"}` → 200 `{"level", "code": "<reference.py or variation/reference.py>", "progress": <entry>}`. Levels `skeleton` and `template` both return the main `reference.py`. If `mark_reference_revealed` raises `OSError`, the response is still 200 with the code, `"progress": null`, and `"progress_error": "<msg>"` (logged to stderr), the same as submit (§11).

**POST drill/<id>/run** with body `{"level": "template", "code": "...", "cases": [<input>, ...]?}` → 200 with the §5.6 result. `cases` omitted means the contract's samples. Progress is not touched (FR-7.1). Code is saved to the work dir (§7.5).

**POST drill/<id>/submit** with body `{"level", "code", "seed"?, "count"?, "elapsed_s"?}` → 200 with the §5.6 result plus `"progress": <entry>`. `progress` is omitted when `status == "internal_error"`. Code is saved to the work dir.

Save ordering on run/submit: the code is written to the work dir **after** all §7.3 validation passes and **before** `run_drill` executes (an invalid request never overwrites saved work). A save `OSError` is non-fatal: it is logged to stderr as `[playground] save failed drill=<id> level=<level>: <msg>`, execution proceeds, and the response gets `"save_error": "<msg>"` (the UI toasts "Server save failed" and keeps the localStorage copy).

**POST drill/<id>/save** with body `{"level", "code"}` → 200 `{"ok": true, "saved_at": <epoch ms>}`.

**GET progress** → 200 `{"drills": {...}}`.

Run/submit always return HTTP 200 with the verdict in `status`. HTTP errors are reserved for request problems (4xx), busy (503), and unexpected server exceptions (500, the existing traceback behaviour).

### 7.3 Input validation (in `playground/api.py`, before any execution)

| Input | Rule | Failure |
|---|---|---|
| `<id>` (path) | matches `ID_RE` and is a key in the catalog (`_drill_or_404`, §7.1) | 404 `unknown drill` (JSON) |
| body | must be a JSON object | 400 `body must be a JSON object` |
| `level` | required on reference/run/submit/save; string in `drill.levels` | 400 `level must be one of [...]` |
| `code` | required on run/submit/save; `str`; `len(code.encode("utf-8")) <= 204800` | 400 `code is required` / `code exceeds 200 KB` |
| `cases` | optional on run; list of 1..20 | 400 `cases must be a list of 1..20 testcases` |
| each case | `len(json.dumps(case)) <= 65536`; function contract: dict whose key set == `set(params)`; class contract: `{"ops": [str, ...], "args": [list, ...]}` with only those keys, `1 <= len(ops) == len(args) <= 2000`, `ops[0] == entry`, `ops[1:]` ⊂ `methods` | 400 `case <n>: <reason>` (1-based n) |
| `seed` | optional on submit; either an `int` (not `bool`) or a `str` matching `^\d{1,19}$` (converted with `int()`); value `0 <= seed <= 2**63-1`. The string form exists so a seed above 2^53−1, echoed back as a string (§5.3), round-trips exactly | 400 `seed must be an integer (or decimal string) in 0..2^63-1` |
| `count` | optional on submit; `int`, not bool, `1..200`; default `seeding.DEFAULT_COUNT` (100) | 400 `count must be an integer in 1..200` |
| `elapsed_s` | optional on submit; `int`, not bool, `0..86400` | 400 `elapsed_s must be an integer in 0..86400` |

Endpoint applicability: `seed`, `count`, and `elapsed_s` are read and validated **only by submit**. On run, save, and reference they are ignored (not validated, no error), so the client can send one body shape. Likewise `cases` is read only by run and ignored elsewhere.

Value-level validity inside a custom case (for example a negative length) is not checked statically. The reference decides, and a reference exception yields `invalid_testcase` for that case (§5.2 step 4).

### 7.4 Server-level guard and body limits (in `app.Handler._dispatch`, applies to every POST)

The checks run in this order, before the body is parsed:
0. `Content-Length` parsing: absent or empty → 0. Otherwise `int(value)` inside `try/except ValueError`; a non-numeric or negative value → 400 `{"error": "invalid Content-Length"}` (the body isn't read). This replaces the current unguarded `int(self.headers.get("Content-Length") or 0)`, which raises before any response is sent and drops the connection.
1. `Content-Length` > 2,097,152 → 413 `{"error": "request body too large"}` (the body isn't read).
2. `Content-Type` media type (lower-cased, before `;`) ≠ `application/json` → 403 `{"error": "Content-Type must be application/json"}`.
3. `Host` must equal one of `127.0.0.1:<port>` or `localhost:<port>`, plus `127.0.0.1` and `localhost` only when port == 80. `<port>` is `self.server.server_address[1]`. Otherwise → 403 `{"error": "forbidden host"}`.
4. If an `Origin` header is present, it must be exactly `http://127.0.0.1:<port>` or `http://localhost:<port>`. `Origin: null` is rejected. Otherwise → 403 `{"error": "forbidden origin"}`.
5. Body `json.loads` failure → 400 `{"error": "invalid JSON body"}`.

Notes on the guard:
- Guarding **all** POSTs, including the existing `/api/problem/<id>/run` and `/save`, satisfies FR-10.3 and AC30 without changing the route tuple shape. The existing UI's `api()` helper already sends `Content-Type: application/json` from the same origin.
- `application/json` isn't a CORS-safelisted type, so a cross-site page can't send it without a preflight, and the server never answers preflights.
- Guard rejections print nothing (quiet, like existing `/api/` logs).
- The Host check also blocks DNS-rebinding.
- GET routes are unguarded. They don't execute code, and the static UI must load.

### 7.5 User work storage

Work is saved to `data/playground_work/<drill_id>/<level>.py` (git-ignored; `drill_id` is regex-validated, so no path traversal). It is written on run, submit, and save. `saved_at` is the file's `st_mtime` in ms. `api_drill` returns it per level. Content generation never writes under `data/`.

### 7.6 `app.py` other changes

- At import, register MIME types: `mimetypes.add_type("text/javascript", ".js")`, `("text/css", ".css")`, `("font/ttf", ".ttf")`, `("application/json", ".json")`. On Windows, `mimetypes` reads the registry, and `.js` can resolve to `text/plain`. Monaco workers require a JavaScript MIME type.
- `_static`: paths under `/vendor/` are sent with `Cache-Control: public, max-age=31536000, immutable`, because the paths are versioned. `_send` gains an optional `cache` argument. Everything else stays `no-store`.
- `main()` prints the playground drill count, along with any catalog warnings, at startup. The call is wrapped in `try/except Exception as e: print(f"[playground] catalog unavailable: {e}", file=sys.stderr)`, so an invalid `groups.json` never stops the server from starting (§11: the rest of the app keeps working).
- `api_stats` adds the `playground` section and merges drill activity (§6).

---

## 8. Catalog (`playground/catalog.py`)

- `DRILLS_ROOT = ROOT / "playground" / "drills"` and `GROUPS_FILE = ROOT / "playground" / "groups.json"` are module attributes, which tests monkeypatch.
- `get_catalog() -> Catalog` holds a cached instance. The cache is rebuilt when a signature, `(number of spec.json files, max mtime among spec.json files and groups.json and patterns.json)`, changes. The signature is computed with `os.scandir` over about 330 dirs, which takes under 50 ms, so the 1 s catalog-load NFR holds.
- `class CatalogError(Exception)` is defined in `playground/catalog.py`. `get_catalog()` wraps every `OSError` (including `FileNotFoundError`) and `ValueError` (including `JSONDecodeError`) raised while reading or structurally validating `groups.json` or `data/patterns.json` (including computing their mtimes for the signature) in `CatalogError(...) from e`. It is fatal for the playground only: `playground.api`'s decorator maps it to 500 JSON (§7.1), `stats_section()` lets it propagate into `api_stats`'s guard (`playground: null`, §6), and `app.main()`'s startup print catches it (§7.6). A failed load isn't cached, so fixing the file recovers without a restart.
- A missing `DRILLS_ROOT` is **not** an error (the infra branch writes nothing under `playground/drills/`, so the directory may not exist yet). The catalog then has the groups from `groups.json`, 0 drills, and the warning `"playground/drills/ not found"`; the signature treats it as `(0, max mtime(groups.json, patterns.json))`. Groups render with `total: 0`.
- Loading:
  - Each `spec.json` is parsed and validated with `schema.validate_spec`.
  - Invalid specs, duplicate ids, and directory-name mismatches are skipped with a warning string. Validate reports them as failures. The server stays up and shows what's valid.
  - `drill.md`, starters, and the variation statement are read lazily per request, not cached, because they're small.
- `Drill` is a dataclass: `id`, `dir`, `spec`, `track`, `topic`, `group`, `levels`, `has_variation`.
- `contract(level)` returns `("main", spec)` for skeleton/template and `("variation", spec["variation"])` for variation.

---

## 9. Validation command (`python -m playground.validate`)

Options:
- `--jobs N` (default `min(8, os.cpu_count())`).
- `--only GLOB`: a drill is selected if `fnmatch.fnmatchcase(x, GLOB)` is true for any `x` in (drill id, group id, lower-cased group dir). Matching is case-sensitive, so `--only "ds_sll*"` selects every `DS_SLL` drill via the group dir, `--only "DS_SLL"` via the group id, and `--only "ds-sll-*"` via drill ids. It skips the aggregate count and coverage checks and prints that it did.
- `--seed S` (default `20260101`) and `--count C` (default 200).
- `--root PATH` and `--groups PATH` (for tests).

Phases:
1. **Static, in-process** (except `GEN_NONDET`/`GEN_JSON`, which are listed here by meaning but execute as `gencheck` driver jobs in the phase-2 pool). Discover `playground/drills/*/*/*/spec.json`. For every drill (and its variation):
   - `SCHEMA`: `validate_spec` errors, including unknown coverage ids and `order` collisions in a group.
   - `DUP_ID`, `DIR_MISMATCH`.
   - `PATTERN`: unknown pattern id (AC7).
   - `DRILL_MD`: missing, empty, or missing one of the six headings.
   - `PLACEHOLDER`: `\b(TODO|TBD|FIXME)\b` in drill.md, reference.py, gen.py, or checker.py.
   - `STARTER_COMPILE` / `SKELETON_COMPILE`: `compile(src, path, "exec")`.
   - `SKELETON_NO_TODO`: skeleton.py has no `TODO`.
   - `STARTER_TODO`: `\bTODO\b` (case-sensitive) appears in `starter.py` or `variation/starter.py` (§2.1: Template stays distinct from Skeleton).
   - `FILES`: missing checker.py when compare is custom, or a `variation/` dir without a spec object, or the reverse.
   - `GEN_NONDET` (AC5): for seeds `[0, 1, 2, 12345, 2**62 + 7]` × sizes `{min_size, (min_size+max_size)//2, max_size}`, two calls with fresh `random.Random(seed)` must produce identical `json.dumps(..., sort_keys=True)`. This check (and `GEN_JSON` below) runs as a driver job with `"mode": "gencheck"` through `run_drill(..., limiter=None)` in the phase-2 `--jobs` pool, not in the validate process. So it runs under the same `PYTHONHASHSEED=0` as Submit, a hanging gen is bounded by the job timeout (`2 × timeout_s`, reported as `GEN_NONDET` "gen did not finish"), and the 30 calls per contract are parallelised. The `gencheck` job returns `{"status": "ok" | "fail", "errors": [{"code", "reason"}]}` in `result.json`; it is only accepted by the driver when the job file says so, and `playground.api` never creates it.
   - `GEN_JSON`: output isn't JSON-serializable or has the wrong shape (keys ≠ params, or an ops/args mismatch, or `ops[0] != entry`, or an op not in `methods`, or, for class contracts, `len(ops) > 2000`, the op cap of §2.1/§3.2.1).
   - `CHECKER_FRAGILE` (static probe): for each custom contract, import `checker.py` by path (with `sys.dont_write_bytecode = True` set in validate too) and, for every sample, call `check(deepcopy(sample.input), g, sample.output)` for each `g` in `[None, 0, "", [], {}, [None], [[]], [{}], {"__unserializable__": "x"}, {"__invalid_structure__": "x"}]`. Any exception, or a return value that is not `True`/`False`/`str`, fails with the probe value in the reason. (A probe value that happens to be correct may return `True`; only the raise or bad return type fails.)
2. **Execution, through `playground.runner.run_drill(..., limiter=None)`.** This is the same subprocess path the server uses, without the server's run semaphore. Jobs run in a `ThreadPoolExecutor(--jobs)`, and each worker launches its own subprocess, so `--jobs` alone bounds concurrency. Per contract (main, variation):
   - `REF_FAIL` (AC4): the reference, submitted with `seed`/`count` and timeout `2 × timeout_s`, must be `accepted`, with `sample_mismatch == []`. Otherwise the reason includes status, case index, and the first 300 chars of the error/got/expected. A custom checker must accept the reference output, which the same run proves.
   - `TIMEOUT_REF`: a reference timeout is reported as its own code.
   - `REF_SLOW` (AC23, NFR-4), checked only after `REF_FAIL` passes, on the same result: fail if `runtime_ms` (the user-phase sum, i.e. the reference running as the user, which `--jobs` contention distorts less than `wall_ms`) exceeds `2000 * count / 200` ms, where `count` is the validate `--count` (2,000 ms at the default 200). Reason: `REF_SLOW: reference user-phase <ms> ms for <count> cases (budget <budget> ms); lower max_size`. This mechanically enforces the §2.1 budget, so a 100-case Submit of a correct solution stays around 2–2.5 s, inside AC23's 5 s.
   - `RNG_COMPARE` (§2.1 fairness rule), only for contracts with `rng_param` and `compare != "custom"`: a samples-only Run of the reference as the user with `user_rng_salt=1` (§5.3), timeout `2 × timeout_s`. Any status other than `accepted` fails with `RNG_COMPARE: output depends on rng consumption (case <i>); make it rng-independent or use compare "custom"`.
   - `STARTER_PASSES_SAMPLES` (AC21): a samples-only **Run** of the unmodified `starter.py` (main contract, `run_drill(..., mode="run", cases=None)`, timeout `min(5, timeout_s)`), and the same for `variation/starter.py` on the variation contract, since AC21 applies to every level a user can open. Status `accepted` fails with `STARTER_PASSES_SAMPLES: unmodified starter passes all samples on Run; add a sample it fails`. Other statuses are handled by the starter Submit checks below (an `internal_error` or `timeout` here is reported with the same `STARTER_INTERNAL` / `STARTER_TIMEOUT` codes).
   - Starter and skeleton runs are submitted with the same `seed`/`count` and timeout `min(5, timeout_s)`. Each result is checked in this order, and only the first matching code is reported:
     1. status `internal_error` → `CHECKER_FRAGILE` when `internal_stage == "checker"`, otherwise `STARTER_INTERNAL` / `SKELETON_INTERNAL`, with `stage=<internal_stage>` in the reason. Unmodified starters must produce a user-attributable verdict.
     2. status `timeout` → `STARTER_TIMEOUT` / `SKELETON_TIMEOUT`, reason "unmodified starter must fail fast, not loop" (§2.1 fail-fast rule).
     3. status `accepted` → `STARTER_PASSES` (AC6, message text exactly "starter passes") / `SKELETON_PASSES`.
   - The skeleton checks apply to the main contract only (variations have no skeleton).
3. **Aggregate.**
   - `COUNT` (AC2): every group in `groups.json` must have 3..6 drills.
   - `NO_VARIATION`: a group with 0 drills that have a variation.
   - `COVERAGE` (AC3): every `coverage[].id` must appear in some drill's or variation's `covers`. An uncovered item is reported as `FAIL <coverage id> COVERAGE: not covered (owner <group>)`.
   - `UNKNOWN_GROUP`: a drill dir whose group isn't in `groups.json`.
   - `NEW_PATTERN` (AC8): each of the 10 new ids exists with non-empty `topic`, `name`, and `technique`. Validate also checks a frozen SHA-256 of the original 60 entries, so an edit to an original id fails. Canonical form and value (computed in this workspace from the current 60-entry file):
     ```python
     NEW_IDS = {"MAJORITY", "COORDCOMP", "RANGEPREFIX", "ORDEREDSET", "SHORTPATH",
                "SCC", "DPTREE", "DPDIGIT", "MITM", "NUMTHEORY"}
     ORIG_SHA256 = "7fcee77dd1ac56cf7f90b72a81b6ba0a2bf52a585d849054666b29cc33ad0c09"
     orig = {k: v for k, v in patterns.items() if k not in NEW_IDS}
     h = hashlib.sha256(json.dumps(orig, sort_keys=True, separators=(",", ":"),
                                   ensure_ascii=True).encode("utf-8")).hexdigest()
     # len(orig) must be 60 and h == ORIG_SHA256, else NEW_PATTERN failure "original pattern ids modified"
     ```

Output and exit code:
- One line per failure: `FAIL <drill_id or group> <CODE>: <reason>`.
- Then a summary: a table of drill counts per track and per topic, each group's count and variation count, and coverage `covered/total`.
- The final line is exactly `<N> failures`, so a clean run prints `0 failures`.
- Exit code is `1` if N > 0, else `0`.
- Validate's own crashes (an unexpected exception) print the traceback and exit 2. A crash never passes.

Runtime estimate: about 330 drills × 3 runs plus about 100 variations × 2 (≈ 1,200 subprocesses), plus one `gencheck` job per contract (≈ 430 more), plus one samples-only starter Run per contract for `STARTER_PASSES_SAMPLES` (≈ 430 short subprocesses, ≈ 0.1–0.2 s each, about 1 more minute over 8 workers), plus an `RNG_COMPARE` samples Run for the few contracts with `rng_param` and a non-custom compare (≈ 10–20). `REF_SLOW` reuses the `REF_FAIL` result and adds no run. References take about 0.4–1.5 s each. A `gencheck` job makes 30 gen calls, bounded at about 0.5 s total per contract by the §2.1 budget plus ~0.1 s interpreter start. Starters and skeletons fail fast (≤ 1 s normally, hard-capped at 5 s by the `min(5, timeout_s)` timeout, and any that hit the cap are failures to fix). The static checks of phase 1 (schema, file reads, compile, checker probes) take a few seconds in-process. Over 8 workers that is about 3–5 minutes, and the worst case with every reference near its cap stays under 10 minutes (NFR-4).

---

## 10. Browser UI

### 10.1 Static files and integration

- `static/playground/playground.js` defines `window.PG = {renderPicker, renderDrill, leave, dashboardCard}`. It is a classic script loaded after the main inline script in `index.html`, so it can use the page's global helpers `$`, `esc`, `api`, `md`, and `toast` (top-level `const`s of a classic script are visible to later classic scripts).
- `static/playground/editor.js` defines `window.PGEditor = {load(): Promise<monaco>, create(el, opts): Editor, createViewer(el, code): Editor, rules: {...}}` (`createViewer` is the read-only reference viewer, §10.3, with no `addCommand` bindings). Monaco loads lazily, only when a drill page is first opened, so the other pages are unaffected.
- `static/playground/playground.css` is all playground styling, reusing the existing CSS variables (`--bg`, `--panel`, `--panel2`, `--border`, `--text`, `--muted`, `--accent`, `--green`, `--red`, `--yellow`).
- `static/playground/selftest.html` is the editor self-test (§10.6).
- `static/index.html` edits, which are minimal:
  1. `<link rel="stylesheet" href="/playground/playground.css">` in `<head>`, and `<script src="/playground/editor.js"></script><script src="/playground/playground.js"></script>` after the main `<script>`.
  2. Nav: `<a href="#/playground" data-nav="playground">Playground</a>` after Patterns.
  3. In `route()`, first lines: `$('#app').classList.remove('pg-wide'); if (window.PG) PG.leave();`. Then, before `await loadAll()`: `if (view === 'playground') return PG.renderPicker(); if (view === 'drill') return PG.renderDrill(decodeURIComponent(arg || ''));`. For `drill`, PG marks the `playground` nav entry active.
  4. In `renderDashboard()`, after the 30-day card: `${window.PG ? PG.dashboardCard(s.playground) : ''}`.
- The existing CodeMirror-from-CDN problem page is unchanged, which is allowed by Out of Scope. Its scripts load before Monaco's AMD loader, so the global `define.amd` that Monaco introduces never affects CodeMirror's UMD bootstrap.
- Hash routes:
  - `#/playground` opens the picker.
  - `#/drill/<drill_id>` opens a drill directly (FR-4.6). If the active session's queue contains that id, `pos` is set to its index and session navigation is shown.

### 10.2 Vendored editor: Monaco Editor 0.52.2

- Source: `https://registry.npmjs.org/monaco-editor/-/monaco-editor-0.52.2.tgz`
  - npm integrity: `sha512-GEQWEZmfkOGLdd3XK8ryrfWz3AIP8YymVXiPHEdewrUq7mh0qrKrfHLNCXcbB6sTnMLnOZ3ztSiKcciFUkIJwQ==`
  - shasum: `53c75a6fcc6802684e99fd1b2700299857002205`
  - tgz SHA-256: `C280CDCF0B0C13D1A2BF01AF958D4387ED06D7F6C918401D00C4ADCAE1BC72B6`
  - license: MIT
- `playground/vendor_editor.py` (stdlib, run once by the implementer; it needs network):
  1. Downloads with `urllib.request` and verifies the sha512 integrity. On mismatch it aborts with exit 1 and deletes the download.
  2. Extracts with `tarfile`, keeping only safe member names (no absolute paths, no `..`), writing each member through `lp()` (§1.1), into `static/vendor/monaco-editor-0.52.2/`: `package/LICENSE`, `package/ThirdPartyNotices.txt`, and `package/min/vs/**`, **excluding** `package/min/vs/language/**` (TS/CSS/HTML/JSON language services, 7.2 MB) and `package/min/vs/nls.messages.*.js` (non-English UI strings, 1.8 MB).
  3. Writes `static/vendor/VERSIONS.json`.
  - The result is about 4.9 MB (`loader.js`, `editor/editor.main.js` + `.css`, `base/worker/workerMain.js`, `base/browser/ui/codicons/codicon/codicon.ttf`, `basic-languages/**`).
- The vendored files are committed. At runtime, nothing touches the network (NFR-2, AC18).
- `static/vendor/VERSIONS.json`:
  ```json
  {"monaco-editor": {"version": "0.52.2", "path": "/vendor/monaco-editor-0.52.2/min/vs",
    "source": "https://registry.npmjs.org/monaco-editor/-/monaco-editor-0.52.2.tgz",
    "integrity": "sha512-GEQWEZmfkOGLdd3XK8ryrfWz3AIP8YymVXiPHEdewrUq7mh0qrKrfHLNCXcbB6sTnMLnOZ3ztSiKcciFUkIJwQ==",
    "sha256_tgz": "C280CDCF0B0C13D1A2BF01AF958D4387ED06D7F6C918401D00C4ADCAE1BC72B6", "license": "MIT",
    "excluded": ["min/vs/language/**", "min/vs/nls.messages.*.js"]}}
  ```
- Loading (`PGEditor.load`):
  1. Inject `<link rel=stylesheet href="/vendor/monaco-editor-0.52.2/min/vs/editor/editor.main.css">`, then `<script src="/vendor/monaco-editor-0.52.2/min/vs/loader.js">`.
  2. `require.config({paths: {vs: '/vendor/monaco-editor-0.52.2/min/vs'}})`.
  3. Set `window.MonacoEnvironment = {getWorkerUrl: () => 'data:text/javascript;charset=utf-8,' + encodeURIComponent("self.MonacoEnvironment={baseUrl:'" + location.origin + "/vendor/monaco-editor-0.52.2/min/'};importScripts('" + location.origin + "/vendor/monaco-editor-0.52.2/min/vs/base/worker/workerMain.js');")}` (Monaco's documented AMD worker bootstrap).
  4. `require(['vs/editor/editor.main'], () => require(['vs/basic-languages/python/python'], (py) => { registerPgPython(py); resolve(monaco); }, reject), reject)`. `registerPgPython` is defined in §10.5; the promise resolves only after the private language is registered.
  - The promise is memoized. On reject, or a 15 s timeout, `create()` falls back to a `<textarea>` editor that implements Tab/Shift+Tab/Enter/Backspace indentation and the shortcuts with the same `rules` functions. It also shows a banner: "Editor failed to load from /vendor — using plain editor."
- No pinned-CDN fallback is used, because vendoring was verified to be possible (FR-6.1).

### 10.3 Layout (LeetCode clone)

```
┌ header (existing nav + Playground) ───────────────────────────────────────────────────────────┐
├ drill bar: ← Prev | 3 / 17 | Next →  · Title · Difficulty tag · group name · ⓘ "Your code runs locally, unsandboxed" ┤
├──────────── left panel ─────────────┬┬─────────────────── right panel ────────────────────────┤
│ [Description][Hints][Reference][Related] ││ toolbar: [Skeleton|Template|Variation] Reset  ▶ Run  ⬆ Submit │
│                                      ││ ┌ Monaco editor ───────────────────────────────────────┐ │
│ tab content (scrolls)                ││ │                                                       │ │
│                                      ││ └───────────────────────────────────────────────────────┘ │
│                                      ││ ═══════════ horizontal splitter ═════════════════════════ │
│                                      ││ console: [Testcase][Result]                              │
│                                      ││   Testcase: Case 1 | Case 2 | + ; JSON fields per param  │
│                                      ││   Result: headline, runtime, chips, detail               │
└──────────────────────────────────────┴┴──────────────────────────────────────────────────────────┘
```

- On a drill page, `#app` gets class `pg-wide` (`max-width: none; padding: 0`). The workspace is `height: calc(100vh - <header height>)` and uses CSS grid: `grid-template-columns: var(--pg-left) 6px 1fr`.
- The right column is a flex column: toolbar, editor (`flex: 1`), 6px splitter, console (`height: var(--pg-console)`).
- Splitters:
  - `role="separator"`, `tabindex="0"`, `aria-orientation`, and `aria-valuenow`.
  - Dragged with pointer events (`setPointerCapture`).
  - Keyboard: arrow keys move 2% (vertical) or 16px (horizontal).
  - Clamps: left panel 20–75% of width; console 90px–70% of the right column's height.
  - Positions persist in `localStorage["pg.layout"] = {"left_pct": 42, "console_px": 240}` and are restored on load (AC15).
  - `editor.layout()` is called on drag and on window resize. Monaco also gets `automaticLayout: true`.
- Left tabs (`role="tablist"`, arrow-key navigation):
  - **Description**: `md(statement)`, plus a samples block and the complexity target.
  - **Hints**: "Show hint k of n" reveals one hint at a time (FR-5.4). On Skeleton/Template it uses `hints`; on Variation it uses `variation.hints`. Shown hints persist per drill and level in `localStorage["pg.hints.<id>.<level>"]`.
  - **Reference**: a button, "Reveal reference solution". `confirm()` asks "Reveal the reference? This is recorded in your progress." On OK, it POSTs `/reference` and shows the code read-only in a second, small Monaco instance (or a `<pre>` if Monaco is unavailable), with a "Copy" button. Before confirmation the browser never has the code (FR-5.5). The viewer is created by `PGEditor.createViewer(el, code)`, which calls plain `monaco.editor.create(el, {readOnly: true, domReadOnly: true, language: 'pg-python', theme: 'pg-dark', automaticLayout: true, minimap: {enabled: false}, lineNumbers: 'on', scrollBeyondLastLine: false})` and makes **no** `addCommand` calls and attaches no key handlers. `editor.addCommand` bindings go through the standalone keybinding service, which is shared across editor instances, so binding Run/Submit/Tab/Backspace on the viewer could double-fire or steal keys from the main editor; the viewer relies only on Monaco's defaults (read-only, so Tab and typing do nothing). It is disposed by `PG.leave()` along with the main editor.
  - **Related Problems**: a table of title (link `#/problem/<id>`), difficulty tag, status, and a "stub" tag when `!has_tests`. The empty state reads "No problems in the list use this pattern yet."
- Toolbar:
  - The level switcher is a segmented `role="radiogroup"` showing only `drill.levels`.
  - Reset asks `confirm("Reset <Level> code to the starter? Your changes for this level will be lost.")` and restores that level's starter only (AC20).
  - Run (title "Ctrl+Enter") and Submit (title "Ctrl+'") are disabled while a request is in flight. Their label changes to "Running…" or "Submitting…".
  - On the Variation level, the Description tab shows the variation's statement, samples, and complexity; the Hints tab shows `variation.hints`; the Testcase console is seeded from the variation's samples.
- Console, **Testcase** tab:
  - The case list is initialized from the current contract's samples. Each case is a sub-tab: Case 1, Case 2, … `+` adds a case (a copy of the last one), and `×` removes one. The cap is 20, and at least 1 must remain.
  - Function contracts get one labelled `<textarea>` per param, holding the JSON value. Class contracts get two textareas, `ops` and `args`.
  - On Run, the client parses every field with `JSON.parse`. A parse error highlights the field and shows "Case n · param: invalid JSON" without calling the server. The server re-validates (§7.3).
  - "Restore samples" resets the list.
  - Cases persist in `localStorage["pg.cases.<id>.<level>"]`.
- Console, **Result** tab:
  - Headline mapping: accepted → "Accepted" (green); wrong_answer → "Wrong Answer"; runtime_error → "Runtime Error"; compile_error → "Compile Error"; timeout → "Time Limit Exceeded"; invalid_testcase → "Invalid Testcase" (yellow); internal_error → "Internal Error — not your code" (yellow; shows `internal_stage` and asks the user to run validate).
  - Meta line: `runtime_ms`, `wall_ms`, and for Submit, "passed/total cases" plus the seed with a Copy button. The seed is displayed and copied with `String(result.base_seed)`; server-generated seeds are ≤ 2^53−1 so the JS number is exact, and a larger user-supplied seed arrives as a string (§5.3), so no precision is lost either way.
  - Chips:
    - Run shows one chip per case, with a ✓ or ✗ icon and text ("✓ Case 1", "✗ Case 2"), so color isn't the only signal (NFR-6).
    - Submit shows sample chips plus a single "✗ Random #k (size s)" chip for the failing case. If accepted, "All N cases passed".
  - The selected chip's detail shows Input (per param), Output (`got`), Expected, Stdout, Error, and `reason`.
  - Class contracts show a table instead: `# | op | args | expected | got`, with the `op_index` row highlighted. The label is "first mismatch" for wrong_answer and "raised here" for runtime_error. Rows with no `got` entry (at or after `op_index` on a runtime_error, or beyond `got`'s length on a length mismatch) show "—" in the got column. The traceback is shown below the table.
  - Buttons after a failed Submit:
    - "Use as testcase" copies the failing input into a new Testcase case and switches to that tab (FR-5.9; disabled when truncated or > 64 KB).
    - "Resubmit with this seed" sends the same `seed` and `count`: `seed` is `result.base_seed` passed through unchanged (a number ≤ 2^53−1, or the decimal string for a larger user seed), never re-parsed or converted, so the server receives exactly the seed it used (AC24).
  - compile_error, timeout, and internal_error show `error` in a `<pre>`.
- The console footer always shows the unsandboxed-execution note (NFR-3): "Code runs on this machine as you, with a time limit — no sandbox." Next to it: "Ctrl+M toggles Tab-to-move-focus", Monaco's accessibility toggle.

### 10.4 Picker (FR-4)

- Filter bar:
  - Difficulty: checkbox chips Easy, Medium, Hard. None checked = all.
  - Level: a radio group Skeleton / Template / Variation, default Template. Variation keeps only drills with `has_variation`.
  - Company: checkbox chips for the five companies. None checked = all. A drill matches if it has any selected company.
  - Filters combine with AND across categories.
  - Shuffle toggle.
  - Live text: "N drills match" (`aria-live="polite"`).
  - "Start session" is disabled when N = 0.
- Tree: Track → Topic → Group, each row with a native checkbox.
  - A parent checkbox's state is derived from its children: all checked → checked, some → `indeterminate = true`, none → unchecked (AC11).
  - Toggling a parent sets every child.
  - Group rows show the name, the filtered drill count "k drills", and a mastery bar with text `passed/total`. The bar's `title` and an expand panel give the per-level breakdown ("Skeleton 2/5 · Template 1/5 · Variation 0/2").
  - Expanding a group lists its drills with status text and icon (○ todo, ◐ attempted, ● passed), difficulty, and a link to `#/drill/<id>`.
- Selection state persists in `localStorage["pg.picker"] = {"groups": [...], "difficulty": [...], "level": "template", "companies": [...], "shuffle": false}`. The default is nothing selected.
- Start session builds a queue: the selected groups' filtered drills in catalog order (track, topic, group, `order`), Fisher–Yates shuffled when the toggle is on (`Math.random` is fine client-side). It saves `localStorage["pg.session"] = {"queue": [...], "pos": 0, "level": "<level>", "created_at": <ms>}` and navigates to `#/drill/<queue[0]>`.
- Session: the drill bar shows `pos+1 / queue.length`, and Prev/Next are disabled at the ends. Moving saves `pos` and navigates. Reload restores everything from localStorage (FR-4.5, AC13). The session level applies when a drill opens. If the drill doesn't offer it, the level falls back to `template`. The per-drill last-used level is stored in `localStorage["pg.level.<id>"]` and used outside sessions.
- `PG.dashboardCard(p)`: a card titled "Playground" with "drills passed / total", a bar per track, a per-topic list, and "Weakest patterns" (up to 8 rows from `p.weakest`, each linking to `#/playground`).

### 10.5 Editor configuration, auto-indentation rules (FR-6.3), and shortcuts (FR-6.5)

`PGEditor.create(el, {value, onRun, onSubmit, onChange})` creates one editor per drill page, with **one Monaco model per level**, so each level has separate code and undo history. Switching level calls `editor.setModel(models[level])`. `PG.leave()` disposes the editor and the models.

Editor options:

```js
{language: 'pg-python', theme: 'pg-dark', automaticLayout: true, fontSize: 14, fontFamily: 'ui-monospace, SFMono-Regular, Menlo, Consolas, monospace',
 tabSize: 4, insertSpaces: true, detectIndentation: false, useTabStops: true, autoIndent: 'full',
 autoClosingBrackets: 'always', autoClosingQuotes: 'always', autoClosingOvertype: 'auto', autoSurround: 'languageDefined',
 matchBrackets: 'always', lineNumbers: 'on', minimap: {enabled: false}, scrollBeyondLastLine: false,
 quickSuggestions: false, suggestOnTriggerCharacters: false, wordBasedSuggestions: 'off', tabCompletion: 'off',
 renderWhitespace: 'selection', bracketPairColorization: {enabled: true}, guides: {indentation: true}}
```

Theme: `monaco.editor.defineTheme('pg-dark', {base: 'vs-dark', inherit: true, rules: [], colors: {'editor.background': '#0b0d12', 'editorLineNumber.foreground': '#5c6375', 'editorCursor.foreground': '#e6e8ee'}})`. Both themes are dark and keep AA contrast for text (FR-5.2).

Python language configuration: a **private language id `pg-python`**, not `python`. Monaco's AMD build registers `python` in `basic-languages/_.contribution` with a lazy loader that calls `setLanguageConfiguration('python', mod.conf)` when the first `python` model is created. That happens after any configuration PGEditor sets, and equal-priority registrations merge with later fields winning, so Monaco's own `onEnterRules`/`autoClosingPairs` would silently replace ours and the dedent-after-`return` rule (FR-6.3, AC19) would vanish. No default configuration is ever registered for `pg-python`, so ours is the only one. All models (one per level, plus the read-only reference viewer) are created with `'pg-python'`.

```js
function registerPgPython(py) {           // py = AMD module 'vs/basic-languages/python/python' {conf, language}
  const {IndentAction} = monaco.languages;
  monaco.languages.register({id: 'pg-python', extensions: ['.pgpy'], aliases: ['Python (playground)']});
  monaco.languages.setMonarchTokensProvider('pg-python', py.language);   // same highlighting as 'python'
  monaco.languages.setLanguageConfiguration('pg-python', {
    ...py.conf,                            // comments '#', brackets, surroundingPairs, folding (offSide)
    autoClosingPairs: [{open:'(',close:')'},{open:'[',close:']'},{open:'{',close:'}'},
                       {open:"'",close:"'",notIn:['string','comment']},{open:'"',close:'"',notIn:['string','comment']}],
    onEnterRules: [
      // dedent after a block-terminating statement
      {beforeText: /^\s*(?:return\b.*|raise\b.*|break|continue|pass)\s*(?:#.*)?$/, action: {indentAction: IndentAction.Outdent}},
      // indent after a line whose code ends with ':' (ignoring trailing whitespace / comment); comment-only lines excluded.
      // [^#]* stops at the first '#', so `x = f()  # note:` does NOT indent. Known false negative: a '#' inside a
      // string literal before a block colon (e.g. `if s == "#":`) won't auto-indent; accepted.
      {beforeText: /^(?!\s*#)[^#]*:\s*(?:#.*)?$/, action: {indentAction: IndentAction.Indent}},
    ],
  });
}
```

The extension `.pgpy` is a dummy so Monaco never associates `pg-python` with real `.py` URIs (models are created without a URI). `PGEditor.rules.languageId = 'pg-python'` is exported for the selftest.

The rules, mapped to how they're enforced:

| Rule | Implementation |
|---|---|
| Enter after `...:` → current + 4 | `onEnterRules[1]` `Indent` |
| Enter otherwise keeps indentation | `autoIndent: 'full'` default behaviour (no rule matches) |
| Enter after `return …`/`break`/`continue`/`pass`/`raise …` → dedent 4 (min 0) | `onEnterRules[0]` `Outdent` (relative to the current line's indent; Monaco clamps at 0) |
| Tab inserts exactly 4 spaces; with a multi-line selection, indents every selected line by 4 | Custom command `rules.tab(editor)`, bound with `editor.addCommand(KeyCode.Tab, () => rules.tab(editor), 'editorTextFocus && !editorReadonly && !editorTabMovesFocus && !inSnippetMode && !suggestWidgetVisible')`. The context keeps Ctrl+M focus-trapping working (accessibility). Behaviour per selection, across all cursors: (a) empty selection → insert exactly `"    "` (4 spaces) at the cursor, whatever the column; (b) a non-empty selection inside one line → replace the selected text with 4 spaces (same as VS Code's single-line Tab); (c) a selection spanning 2+ lines → `editor.trigger('keyboard', 'editor.action.indentLines')`, which indents each line by 4. All edits go through `editor.executeEdits('pg-tab', edits)` with `pushUndoStop()` before and after, so Tab is one undo step. The textarea fallback uses the same `rules.tab` logic on `selectionStart/End`. |
| Shift+Tab dedents line/selection by 4 | built-in `outdent` |
| Backspace inside leading whitespace → previous multiple of 4 | A guarded command, the same mechanism as Tab, so exactly one deletion runs per key press: `editor.addCommand(KeyCode.Backspace, () => { if (!rules.backspace(editor)) editor.trigger('keyboard', 'deleteLeft', null); }, 'editorTextFocus && !editorReadonly && !suggestWidgetVisible')`. `rules.backspace(editor)` returns `true` only when it applied the edit: there is exactly one cursor, the selection is empty, `col0 = column-1 > 0`, and `lineText.slice(0, col0)` is all spaces. It then deletes back to `Math.floor((col0-1)/4)*4` via `executeEdits('pg-bs', ...)` (one undo stop). In every other case it returns `false`, and the fallback `deleteLeft` keeps Monaco's normal behaviour, including auto-pair deletion (`(|)` → empty) and multi-cursor/selection deletes. `editor.onKeyDown` is **not** used: `preventDefault()` there does not stop the standalone keybinding service from also running `deleteLeft`, which (with `useTabStops`) would double-delete column 8 → 0. |
| Typing `else:` / `elif …:` / `except…:` / `finally:` at an over-indented position auto-dedents (should-have) | `onDidChangeModelContent`. When the change is a single typed `:` and the line now matches `^\s*(else|elif\b.*|except\b.*|finally)\s*:\s*$`, it scans upward for the nearest non-blank line with indent < current indent whose stripped text starts with an opener (`if`/`elif` for elif/else; `for`/`while`/`try`/`except` for else; `try`/`except` for except/finally). If found, it re-indents the line to that opener's indent with `executeEdits`, in its own undo stop. |
| No `\t` ever | `insertSpaces: true`, `detectIndentation: false`. Paste is left untouched, except `PG` converts any `\t` in pasted text to 4 spaces through `onDidPaste` → replace in range. |
| Auto-close `() [] {} '' ""`; typing a closer over an auto-inserted closer steps over it | `autoClosingBrackets/Quotes: 'always'`, `autoClosingOvertype: 'auto'` (steps over only auto-inserted closers, as FR-6.4 says) |
| Syntax highlighting, line numbers, bracket matching | bundled `basic-languages/python` Monarch tokenizer registered under `pg-python`, `lineNumbers`, `matchBrackets` |

Keyboard shortcuts:

| Keys | Action | Binding |
|---|---|---|
| Ctrl/Cmd+Enter | Run | `editor.addCommand(KeyMod.CtrlCmd \| KeyCode.Enter, onRun)` (overrides Monaco's "insert line below"), plus the workspace-level `keydown` listener (below) so it also works when focus is in the left panel or console |
| Ctrl/Cmd+' | Submit | `addCommand(KeyMod.CtrlCmd \| KeyCode.Quote, onSubmit)` + workspace listener (`e.key === "'"`) |
| Ctrl/Cmd+/ | toggle `# ` comment on the line/selection | Monaco built-in `editor.action.commentLine` (inserts `# `, uses `lineComment '#'`); also bound explicitly with `addCommand(KeyMod.CtrlCmd \| KeyCode.Slash, () => editor.trigger('kb','editor.action.commentLine'))` for non-US layouts |
| Ctrl/Cmd+S | save now (server save + toast), prevents the browser's Save dialog | `addCommand` + workspace listener |
| Tab / Shift+Tab / Backspace / Enter | indentation rules above | — |
| Ctrl+M | toggle Tab focus-trapping (Monaco built-in, accessibility) | — |

`KeyMod.CtrlCmd` maps to Cmd on macOS.

Workspace-level listener (one per drill page, removed by `PG.leave()`): `workspaceRoot.addEventListener('keydown', onWsKey)` in the **bubble** phase (no `capture` flag) on the `.pg-workspace` element, never on `document`/`window`. It begins with `if (e.defaultPrevented || e.target.closest('.monaco-editor')) return;`, so key presses inside the editor are handled only by the Monaco commands. It then matches `(e.ctrlKey || e.metaKey) && !e.altKey` with `e.key === 'Enter'` → Run, `e.key === "'"` → Submit, `e.key.toLowerCase() === 's'` → save, and calls `e.preventDefault()` on a match. Run/Submit also go through a single in-flight guard (`if (state.busy) return;`, the same flag that disables the buttons), so a double-fire can never send two requests.

Autosave (FR-6.6):
- On every model change, debounced 300 ms, the code is written to `localStorage["pg.code.<id>.<level>"] = {"code": ..., "saved_at": Date.now()}`.
- Server save (`/save`) happens on Run, on Submit (inside those endpoints), on level switch, on Prev/Next, on Ctrl+S, on `visibilitychange → hidden` (`fetch` with `keepalive: true`, JSON content type, same origin), and 5 s after the last edit.
- On open, for each level, the client picks the copy with the larger `saved_at` from `localStorage` and `work[level]`. If both are absent, it uses the level's starter.
- localStorage errors (quota or disabled) are caught, and the client continues with server saves only.
- Dirty tracking: `state.dirty` is a set of levels whose model changed since its last successful server save.
- `PG.leave()` (called by `route()` on every navigation, including header nav links and back/forward), in order:
  1. Flush the pending 300 ms debounce synchronously: write every dirty level's code to localStorage now.
  2. For each level in `state.dirty`, fire `fetch('/api/playground/drill/<id>/save', {method: 'POST', keepalive: true, headers: {'Content-Type': 'application/json'}, body})` without awaiting. `keepalive` lets the request finish after the page view changes. Bodies stay far below the 64 KB keepalive budget for typical drills; if a body exceeds 60 KB, the localStorage copy written in step 1 is the fallback.
  3. Cancel the 5 s idle timer, remove the workspace keydown listener, dispose the editor and all models, and clear `state`.

### 10.6 Editor verification

- `static/playground/selftest.html` loads `editor.js` and runs each AC19 behaviour programmatically on a hidden editor:
  - `editor.trigger('keyboard', 'type', {text: ...})` for Enter, typing, and closers.
  - `PGEditor.rules.tab` for Tab, checked at column 0, at column 2 (must give column 6, i.e. exactly 4 spaces added), and with a 3-line selection. The `'outdent'` command for Shift+Tab.
  - Backspace, in three layers. `PGEditor` exposes `handlers.backspace`, the exact function passed to `addCommand(KeyCode.Backspace, ...)`.
    1. `rules.backspace(editor)`: at column 8 in `"        "` returns `true` and the cursor is at column 4; between `()` returns `false` and changes nothing.
    2. `handlers.backspace()` called once: column 8 → column 4 (not 0); column 6 → column 4; after typing `(` (auto-closed to `()`), removes both characters; inside `x = 1|` deletes one character.
    3. Real key path: dispatch `new KeyboardEvent('keydown', {key: 'Backspace', code: 'Backspace', bubbles: true, cancelable: true})` with `keyCode`/`which` forced to 8 via `Object.defineProperty`, on the editor's hidden textarea, then assert column 8 → 4 (this is the double-delete guard). If the event produced no edit at all (the browser/Monaco ignored the synthetic event), the row shows "SKIP: synthetic keys not processed, use the README checklist" instead of failing. The README checklist has the same "Backspace at column 8 → column 4" item.
  - `editor.action.commentLine` for comments.
  - Language-config race guard: after the first model is created, wait 100 ms, then assert `model.getLanguageId() === 'pg-python'`, and assert that Enter at the end of `        return x` lands at column 4 and Enter at the end of `x = f()  # note:` keeps column 0. If Monaco's default Python configuration ever overrode ours, the first of these fails.
  - Two-editor isolation (reference viewer): create the main editor with counting `onRun`/`onSubmit` stubs, then a viewer with `PGEditor.createViewer(el2, "def f():\n    return 1\n")`. Assert: (a) with focus in the main editor, Ctrl+Enter (invoked through the main editor's keybinding path: `editor.trigger('keyboard', <run command id>)` plus the synthetic-key layer used for Backspace) calls `onRun` exactly once; (b) with focus in the viewer, a synthetic Tab keydown leaves the viewer's text unchanged and does not call `rules.tab` on the main editor (its text and cursor are unchanged); (c) Ctrl+Enter with focus in the viewer calls `onRun` at most once (the workspace listener path) and never twice. Synthetic-key sub-checks use the same SKIP rule as Backspace. The README checklist gets the same three items.
  - It checks the resulting text and cursor, and renders a pass/fail list.
- A manual checklist with the same items is added to the README (NFR-7).

---

## 11. Error handling and invariants summary

| Operation | Failure | Class | Caller receives | Logged |
|---|---|---|---|---|
| Catalog load | bad spec / dup id / dir mismatch | recoverable | drill omitted; `warnings[]` in catalog | stdout at startup |
| Catalog load | `groups.json` or `patterns.json` missing or invalid (wrapped in `CatalogError`, §8) | fatal for playground | `/api/playground/*` → 500 `{"error": "playground catalog unavailable: ..."}` via the `playground.api` decorator (§7.1; never the `FileNotFoundError → 404` path); rest of app works: server still starts (startup print is wrapped, §7.6), and `/api/stats` returns 200 with `"playground": null` (guarded, §6) so the Dashboard renders without the card | stderr `[playground] catalog unavailable: ...` at startup and per playground request, and `[playground] stats unavailable: ...` per stats request |
| Catalog load | `playground/drills/` missing | recoverable (not an error) | catalog 200 with `drills: []`, groups with `total: 0`, warning `"playground/drills/ not found"` | stdout at startup (warning list) |
| Output conversion | user returns a cyclic/shared-node list or tree, an over-cap structure, or an unserializable value | recoverable (user) | case `wrong_answer` with `got` = `{"__invalid_structure__"}` / `{"__unserializable__"}` marker and `reason` (§5.2) | no |
| Output conversion | the same on the reference | content bug | `internal_error`, `internal_stage: "reference"` | stderr line (§5.7) |
| Run, custom case | reference times out on a user-authored case | recoverable (user input) | `invalid_testcase` with explanatory `error` (§5.7) | no |
| POST | non-numeric `Content-Length` | recoverable | 400 `{"error": "invalid Content-Length"}` | no |
| API request | validation (§7.3/7.4) | recoverable | 400/403/404/413 `{"error"}` | no |
| API request | unknown `/api/*` path or malformed drill id | recoverable | 404 JSON `{"error"}` (never text/plain) | no |
| run/submit | semaphore timeout (server only) | recoverable | 503 `{"error"}` | no |
| run/submit | user faults (compile/runtime/timeout/WA), including `input()` → `EOFError` (stdin is `DEVNULL`, §5.1) | recoverable | 200 + status | no |
| run/submit | reference/gen/checker/driver failure | content bug | 200 `internal_error` + `internal_stage`; no progress recorded | stderr line (§5.7) |
| run/submit | temp dir creation / write fails (`OSError`) | fatal for request | 500 via existing handler | traceback |
| save (`/save` endpoint) | work dir write `OSError` | recoverable | 500 `{"error"}`; client keeps localStorage copy and toasts "Server save failed" | traceback |
| run/submit code save | work dir write `OSError` (happens after validation, before execution, §7.2) | recoverable, non-fatal | 200 with the normal result plus `"save_error": "<msg>"`; the run/submit still executes | stderr `[playground] save failed ...` |
| progress write (submit) | `OSError` | recoverable | submit returns result with `"progress": null, "progress_error": "<msg>"` | stderr |
| progress write (reference reveal) | `OSError` from `mark_reference_revealed` | recoverable | 200 with `code`, `"progress": null, "progress_error": "<msg>"` (§7.2) | stderr |
| progress read | corrupt JSON, unreadable file, or wrong shape (not a dict with a dict `drills`) | recoverable | treated as empty `{"version": 1, "drills": {}}` (§6); file is not overwritten until next successful write | stderr warning once per process |
| Monaco load | network/file error/timeout | recoverable | textarea fallback + banner | console.warn |

Invariants and who enforces them:
- **The reference is never sent before reveal**: `playground/api.py`. Only `api_reference` reads `reference.py`, and a unit test asserts that `api_drill` output contains no reference text.
- **Expected outputs are independent of user code**: `playground/driver.py` computes and freezes all expected outputs before importing user code, and passes deep copies to each side.
- **Determinism of cases**: `playground/seeding.py` is the single implementation, used by the driver and by validate. Generators' use of `rng` only is enforced by validate (`GEN_NONDET`, run as a subprocess job). Cross-process hash-order stability is enforced by `core.runner.run_subprocess`, which sets `PYTHONHASHSEED=0` for every child; it lives there because that is the single place every driver process is spawned.
- **Output conversion terminates**: `playground/driver.py` owns it, by using only the cycle-safe `OUT` table (§5.2). `core.structures` keeps its existing converters for problems.
- **Drill-id uniqueness and directory ownership**: the id prefix rule plus validate (`DUP_ID`, `DIR_MISMATCH`). The catalog skips duplicates (first in sorted path order wins) and reports them.
- **Progress changes only on a user-attributable Submit**: `playground/api.py`, `api_submit`.
- **Existing problem data is untouched**: drill progress is in a separate file (§6), and `api_stats` only adds a key and merges activity.
- **Cross-site execution is blocked**: `app.Handler._dispatch`, for all POSTs.
- **Content cannot be overwritten by bank generation**: directory separation (`problems/` vs `playground/drills/`).

---

## 12. Testing

Testing is stdlib `unittest`, run with `py -3 -m unittest` from the repo root. `tests/` is a package, and the tests use fixtures in `tests/fixtures/playground/`:
- `groups.json` with 2 Track A groups, `FXA` and `FXB`, both `{"track": "ds", "bucket": 1, "topic": "Fixture", "name": "...", "technique": "...", "pattern_ids": ["HASH"]}`. Track A groups carry their own topic, so no `patterns.json` entry is needed. It has 3 coverage ids: `fx.one` (owner FXA), `fx.two` (owner FXB), `fx.three` (owner FXB).
- Drills, under `tests/fixtures/playground/drills/ds/<fxa|fxb>/`, ids obeying the §2 prefix rule:
  - `fxa-func`: function drill, exact compare, with a variation; covers `fx.one`.
  - `fxa-class`: class drill (per-op compare, runtime error mid-sequence).
  - `fxa-inplace`: `output_from: "arg:nums"`.
  - `fxb-custom`: topological order with a custom checker, with a variation; covers `fx.two`.
  - `fxb-rng`: reservoir sampling with `rng_param` and a custom checker; covers `fx.three`.
  - `fxb-cycle`: `cycle_list` + `node_index`.
  - `fxb-rset`: RandomizedSet-style class drill with `rng_param` (constructor-injected) and a custom checker.
  - Each group therefore has 3–4 drills and ≥ 1 variation, so the clean fixture passes `COUNT`, `NO_VARIATION`, and `COVERAGE`.
- Each fixture has a correct reference, plus `bad/` code files: wrong-at-large-size, syntax error, raises, infinite loop, `os._exit(3)`, and returns a cyclic list (`fxb-cycle`). The shared-child tree case uses an inline spec with `return_type: "tree"` that `test_pg_driver` writes to a temp dir.
- An extra temp-dir fixture for hash-order: a function drill whose gen returns `{"xs": list({"a", "b", "c", "d", "e", "f", "g", "h"})}`.

Tests catalog:

| Test module | Unit or integration | Covers |
|---|---|---|
| `test_pg_seeding` | unit | `derive_seed` golden values (recomputed for the `JS_SAFE` mask), range; 1,000 `new_base_seed()` and `derive_seed()` values (including from base `2**63-1`) are all `<= 2**53-1` and survive `int(float(s)) == s`; `seed_out` returns int at `2**53-1` and str at `2**53`; `size_for` (first 8 sizes `lo..lo+7`, last == hi, monotone) |
| `test_pg_compare` | unit | each mode via `compare_case`, class per-op `op_index`, length mismatch, custom True/False/str/exception → internal |
| `test_pg_schema` | unit | valid example specs pass; each rule in §3 has a failing case, including every §3.2.1 cross-field rule, missing/mismatched `topic`, and `random_cases` rejected as an unknown key; class contract with `rng_param` is valid, and fails when `rng_param == entry` or `rng_param ∈ methods`; class contract with `max_size: 2001` fails |
| `test_pg_driver` | integration (subprocess) | run vs submit; accepted reference; WA at large size reproduces with the same seed (same index and input); compile_error; runtime_error; timeout with `timeout_case`; abrupt exit → runtime_error; broken reference → internal_error; reservoir verdict identical across 10 submits; topo custom accepts an alternate valid order and rejects an invalid one; mutation of input doesn't affect expected; user returns a cyclic list → `wrong_answer` with `got.__invalid_structure__ == "list has a cycle"` (not timeout); user returns a tree with a shared child → `wrong_answer` within 2 s; 15,000-node list output is compared in full (a bug at node 12,000 fails); class drill raising at op k → `runtime_error`, `op_index == k`, `got == out[:k]`; hash-order fixture: two separate submit subprocesses with the same seed report identical `input` for the first random case; Run with a custom case on which the reference loops → `invalid_testcase`; `fxb-rset` (class drill with `rng_param` + custom checker): the constructor receives a `random.Random` keyword arg, methods never do, and the verdict is identical across 10 submits; user code calling `input()` → `runtime_error` with `EOFError` well within the timeout (stdin is `DEVNULL`); AC24 round-trip: submit a wrong solution, take `base_seed` from the result, pass it through `json.loads(json.dumps(...))` and a JS-double simulation (`int(float(x))` for ints), resubmit → same `first_failure` index and identical failing `input`; a user seed `2**53 + 1` sent as the string `"9007199254740993"` is echoed as that string and reproduces the same failing case on resubmit |
| `test_pg_progress` | unit | `DRILL_FILE` patched to temp: attempts/passes/levels/history cap/reveal; `progress.json` untouched; files containing `[]`, `{"drills": []}`, `{"version": 1}`, and invalid JSON each make `load_drills()` return `{}` without raising, the warning prints once, and a later `record_drill_submit` succeeds |
| `test_pg_api` | integration (real `ThreadingHTTPServer` on port 0 in a thread, catalog/progress roots patched) | 404/400 matrix of §7.3; GET `/api/playground/drill/Foo_Bar` and GET `/api/nope` → 404 with JSON `{"error"}`; drill without variation has no `starters.variation` and `variation: null`; 403 for text/plain, foreign Origin, foreign Host, on both drill submit and `/api/problem/1/run`; 413; detail has no reference; reveal records progress; submit records, run doesn't; internal_error doesn't record; `Content-Length: abc` → 400 JSON; static `/%00x` → 404; with `GROUPS_FILE` patched to a missing path, `/api/stats` → 200 with `playground: null` and `/api/playground/catalog` and `/api/playground/drill/<id>` → 500 JSON (not 404); with `GROUPS_FILE` holding invalid JSON → 500 JSON; with `DRILLS_ROOT` patched to a missing dir, catalog → 200 with `drills: []` and the `"playground/drills/ not found"` warning; `seed`/`count`/`elapsed_s` with invalid values on run and save are ignored (200), on submit → 400; `seed` as `"123"` accepted on submit, `"12a"` and `"-1"` → 400; run/submit with the work dir made unwritable → 200 with `save_error` and a normal verdict; an invalid run request (bad `cases`) doesn't overwrite the saved work file; reveal with the drill-progress write failing → 200 with `code`, `progress: null`, `progress_error`; catalog drills carry `has_variation` and `levels_passed` as a list of passed levels |
| `test_pg_validate` | integration | `validate.main([...fixture...])`: clean fixture → exit 0 + "0 failures"; mutated copies (in a temp dir) for `pass` reference, global-random gen, starter == reference ("starter passes"), looping skeleton (`SKELETON_TIMEOUT`), checker that does `for u in got` (`CHECKER_FRAGILE`), unknown pattern id, removed coverage tag, group below 3, a `fxa-inplace` copy whose samples are all already in the target state (`STARTER_PASSES_SAMPLES`, also for a variation starter), a reference with a `time.sleep` padding its user phase over budget (`REF_SLOW`), a `# TODO` line in `starter.py` (`STARTER_TODO`), an exact-compare `rng_param` drill whose output is a shuffle (`RNG_COMPARE`), a class gen emitting 2,001 ops (`GEN_JSON`) → exit 1 with the right code; no `__pycache__` appears under the fixture drill dirs afterwards |
| `test_regression_problems` | integration | `core.runner.run_tests` with `reference.py` for problems 1, 146, 141 → all passed (141's folder path is > 260 chars here, so this also proves `lp()` in `problem_dir`); `app.has_tests(141) is True`; `run_subprocess` on a child that writes byte `0x92` to stdout returns a string with `\ufffd`, no exception |
| `test_pg_paths` | unit | `lp()` adds the prefix once, handles UNC, is idempotent, and is identity on non-Windows; static path containment rejects `..`, `%2e%2e`, absolute, backslash, drive, and NUL paths |
| `test_pg_structures` | unit | `to_list_safe`/`to_tree_list_safe`: normal values equal `to_list`/`to_tree_list`; cycle, shared node, over-cap (small `cap`), and non-node object return the right `__invalid_structure__` reason; existing `to_list`/`to_tree_list` unchanged |

Not unit-testable (manual or self-test): Monaco key behaviours (selftest page + README checklist), splitter drag and persistence, offline load (DevTools offline + cache cleared), and visual layout.

---

## 13. Implementation order and parallel branches

1. **Infra branch (single owner)**: this branch owns every file in §1 except `playground/drills/**`.
   - `groups.json` (all 88 groups and all coverage ids from §4), the `patterns.json` additions, `schema.py`, `seeding.py`, `driver.py`, `runner.py`, `catalog.py`, `api.py`, `validate.py`, the `app.py`/`core/*` changes, vendoring, the UI, the tests, and the README.
   - It writes nothing under `playground/drills/`. Its example drills live only in `tests/fixtures/playground/`.
2. **Content branches 1–9**, run in parallel with each other and with infra. They depend on §1.1 (long paths: create and read drill files with the agent's file-write/read tools or with Python via `lp()`, never with PowerShell cmdlets), §2–§4, and §5.3–§5.5 of this document (seeding and `rng_param`, `execute` semantics for function and class drills, per-op compare, the bool/int leniency, and the checker `"op <k>:"` convention), plus the checker totality rule in §3.4. Each writes only its bucket's `playground/drills/<track>/<group_dir>/` directories.
   - Before handing off, each branch runs `py -3 -m playground.validate --only "<group_dir>*"` for each owned group (for example `--only "ds_sll*"` or `--only "twoptr*"`; matching rules in §9) once the infra validate exists. If it doesn't exist yet, the branch runs its own references against samples.
   - Each branch must cover every coverage id it owns (§4.3/§4.4) and meet 3–6 drills per group with ≥ 1 variation per group.
3. **Integration**: the full `py -3 -m playground.validate` reaches `0 failures`, `py -3 -m unittest` passes, and the manual UI checklist is run.

---

## Decisions

1. **Drill layout** is `playground/drills/<track>/<group_dir>/<drill_id>/`, keyed by group, not by topic. Ownership is per group directory because some brief buckets split a topic (e.g. `SORTCUSTOM` vs the rest of Arrays & Hashing). The id prefix rule `<group_slug>-` guarantees global uniqueness without coordination.
2. **Variation is a sub-contract (`variation/` + `spec.variation`)**, not a separate drill. It keeps the 3–6 counts meaningful and satisfies "every drill has Skeleton + Template".
3. **Samples store hand-authored outputs.** Validate checks that the reference reproduces them, which catches broken references (AC4) beyond self-comparison. At runtime, the expected value always comes from the reference.
4. **New driver (`playground.driver`), not an extension of `core.harness`.** The harness reads static `tests.json` from a problem directory and has no reference, gen, seeds, or checkers. The driver reuses the subprocess path (`core.runner.run_subprocess`), `core.harness.compare`/`_norm`, and `core.structures` input converters (`CONVERT_IN`). For output it uses the new cycle-safe converters (Decision 23). The harness and problem flow stay unchanged, which avoids regression risk.
5. **The driver's result goes to a file and its progress to a JSONL file.** User prints can't corrupt the protocol, and TLE can name the running case.
6. **Expected outputs are computed before importing user code**, in the same subprocess. A reference failure is always `internal_error` and never blamed on the user. Using one process keeps Submit within the 5 s budget.
7. **Seeds**: per-case seed `sha256("pg:{base}:{i}")[:8] & (2^53-1)`, generated base seeds `secrets.randbits(53)`, with a quadratic size ramp that starts with sizes 0..7. Reproduction requires `(seed, count)`. Every emitted seed fits a JS number exactly; the API still accepts 0..2^63−1 (FR-10.2), as an int or decimal string, and echoes a user seed above 2^53−1 as a string. Restricting the API to 2^53−1 was rejected because it would deviate from FR-10.2.
8. **Module-level functions** for function drills, not `class Solution`.
9. **Drill progress in a separate file** `data/drill_progress.json`, through `core/progress.py`. It has zero impact on existing problem stats.
10. **The POST guard applies to all POST routes**: JSON content type, plus Host and Origin allow-lists, plus a 2 MB body cap.
11. **Monaco 0.52.2 vendored** (subset ≈ 4.9 MB, integrity-verified by a stdlib script). Guarded `addCommand` handlers implement Tab and Backspace (falling back to the built-in command when the custom rule doesn't apply), a content listener implements else/elif dedent, and `onEnterRules` implements Enter. A textarea fallback covers load failure. No CDN.
12. **Tab always inserts exactly 4 spaces**, the literal reading of FR-6.3 and AC19 ("Tab inserts 4 spaces"). Tab uses a custom `rules.tab` command, not Monaco's tab-stop insertion. Monaco's tab-stop insertion would add only 1–3 spaces at a column that isn't a multiple of 4. Multi-line selections still indent every line by 4. Backspace still deletes back to the previous multiple of 4, so after Tab at column 2 (→ 6), one Backspace goes to column 4.
13. **10 new pattern ids** (`MAJORITY`, `COORDCOMP`, `RANGEPREFIX`, `ORDEREDSET`, `SHORTPATH`, `SCC`, `DPTREE`, `DPDIGIT`, `MITM`, `NUMTHEORY`). Every other gap reuses the existing id whose name or technique names it.
14. **Bucket refinements**: `SORTCUSTOM` and `SWMONO` go to bucket 9; `INTERVAL` (and line sweep), `SEGTREE`, and `DIVCONQ` go to bucket 7.
15. **New compare-mode enum** `exact|unordered|unordered_deep|float|float_list|custom`. This keeps the harness names (FR-7.5), and "nested-unordered" from the brief is `unordered_deep`.
16. **New Run-only status `invalid_testcase`**, for when the reference rejects a user-authored custom case. It isn't the user's code and isn't a content bug either.
17. **All new filesystem access uses `core.paths.lp()`** (the `\\?\` extended-length prefix), and so do `problem_dir()` and static serving. The workspace root is 217 characters long and long paths are disabled, so plain paths fail for every drill file. This was verified with Python 3.13 and PowerShell 5.1 on this machine. The other option, a shorter layout such as hashing directory names, would still exceed 260 characters for vendored Monaco files and existing problem folders. It was rejected.

18. **Private Monaco language id `pg-python`** with the bundled Python tokens and `{...py.conf, autoClosingPairs, onEnterRules}`. Overriding `python` itself loses to Monaco's lazy default registration.
19. **Fixed Submit count**: `DEFAULT_COUNT = 100` in `playground/seeding.py`, overridable per request (1..200). No per-drill knob, so AC23 holds for every drill.
20. **Injectable run limiter**: the server caps concurrent runs at 4 via `_RUN_SLOTS`; validate passes `limiter=None`.
21. **Total checkers and fail-fast starters** are content rules enforced by validate (`CHECKER_FRAGILE`, `STARTER_TIMEOUT`/`SKELETON_TIMEOUT`, `*_INTERNAL`), so user bugs are never reported as content bugs and validate fits in 10 minutes.
22. **`/api/*` always answers JSON**, including malformed drill ids and unknown API paths.
23. **Cycle-safe output converters** `to_list_safe`/`to_tree_list_safe` (visited-id set, 1,000,000-node cap, `__invalid_structure__` marker) are added to `core/structures.py` and used for all playground output through the driver's private `OUT` table. The existing `to_list`/`to_tree_list` are left alone so problems behave exactly as before. A buggy user structure is a Wrong Answer with a reason, never a TLE or memory blow-up.
24. **`PYTHONHASHSEED=0` in `run_subprocess`**, so cases and reference outputs are identical across processes for the same seed. `GEN_NONDET`/`GEN_JSON` run as `gencheck` subprocess jobs in the validate pool for the same reason and to bound a hanging gen.
25. **The playground can't break existing pages**: `/api/stats` computes the playground section inside a try and returns `playground: null` on failure; `PG.dashboardCard(null)` renders nothing.
26. **`exact` keeps Python `==` semantics** (`True == 1`, `2.0 == 2`), the same as the harness. Content avoids drills that hinge on bool vs int.
27. **Class drills may take `rng_param`, injected into the constructor only** (keyword arg; methods never receive it). This keeps the op-sequence driver unchanged per method and pins one convention for RandomizedSet-style drills.
28. **Validate enforces the Submit time budget and Run-level starter failure** mechanically (`REF_SLOW`, `STARTER_PASSES_SAMPLES`, `STARTER_TODO`, `RNG_COMPARE`, class op cap in `GEN_JSON`), so nine parallel content branches can't drift from AC21/AC23 by hand-tuning.

## Open Questions / Assumptions

- A-1. Closed as a decision (Decision 12): Tab always inserts exactly 4 spaces, at any column. No open question remains.
- A-2. Track A drills tag existing pattern ids for Related Problems (for example `DS_DYNARRAY` → `DESIGN`, `DS_AVL` → `BST`, `DS_SPARSE` → `SEGTREE`). Some of these mappings are loose, but FR-1.1 requires ≥ 1 existing pattern id, and adding new ids just for Track A would leave their Related tabs empty.
- A-3. Company tags are authored per drill. The recommended rule: companies appearing in `data/index.json` problems with `pattern_code` in the drill's `pattern_ids`, trimmed to those that plausibly ask the technique. There is no automated check beyond "1..5 valid companies".
- A-4. Heap sort is covered by the Track A heap group (`heap.heapsort`), not duplicated in `SORTCUSTOM`, per FR-3.4. Manacher is optional and has no coverage id.
- A-5. Python 3.9 compatibility means no `match`, no PEP 604 `X | Y` annotations evaluated at runtime, and no 3.10+ stdlib APIs, in the playground package and in drill code.
- A-6. The existing problem page keeps CodeMirror from cdnjs. It still needs network for its editor, and that is out of scope here.
- A-7. Long paths: the user could instead enable `LongPathsEnabled` or move the repo to a short path. The design doesn't depend on either, because `lp()` works in both cases. It's worth noting in the README, because PowerShell 5.1 / Explorer users may not be able to open deep drill files in this location.

- A-8. `threading.stack_size(128 MiB)` was verified on Python 3.13 / Windows only. If 3.9 rejects it, the driver falls back to 64 MiB (also verified on 3.13) inside `try/except ValueError`.
- A-9. Not verified in a browser: whether Monaco 0.52.2 processes a synthetic `KeyboardEvent` dispatched on its textarea (the selftest reports SKIP instead of FAIL if it doesn't, and the README checklist covers it), the `data:` worker bootstrap, `onDidPaste` tab conversion, and `fetch(..., {keepalive: true})` completing after an in-page hash navigation. These are documented browser/Monaco APIs; the selftest page and manual checklist exercise them.
- A-10. The Backspace double-delete analysis (finding 1 of the revision-3 review) comes from reading Monaco's keybinding dispatch, not from a browser run. The chosen `addCommand` design is correct either way: a command bound to Backspace replaces the default keybinding for that context, and the handler explicitly falls back to `deleteLeft`.

## Review Responses (revision 2, against design-review.json)

| # | Sev | Response | Where |
|---|---|---|---|
| 1 | HIGH | Addressed. Private language id `pg-python` registered with `py.language` and `{...py.conf, autoClosingPairs, onEnterRules}`; every model uses it; `load()` resolves only after registration; selftest adds a 100 ms delayed race assertion. | §10.2 step 4, §10.5, §10.6, Decision 18 |
| 2 | MED | Addressed. Required `topic`, must equal the group's topic; inherited by `variation`. | §3.1, §3.3, §3.4 example |
| 3 | MED | Addressed. `random_cases` removed from the schema (unknown key); `DEFAULT_COUNT = 100`; API `count` 1..200 overrides; detail response returns the constant. | §3.2, §5.3, §7.2, §7.3, Decision 19 |
| 4 | MED | Addressed. New §3.2.1 cross-field rules (all six listed in the review, plus `entry ∉ methods`, `float_tol` only for float modes, custom ⇔ checker.py, sample shape). | §3.2, §3.2.1, §3.5 |
| 5 | MED | Addressed. Checker totality rule; `CHECKER_FRAGILE` static probe and phase-2 check on starter/skeleton `internal_error`. | §3.4, §5.5, §9 |
| 6 | MED | Addressed. Fail-fast rule for unmodified starters/skeletons; validate uses `min(5, timeout_s)` and `STARTER_TIMEOUT`/`SKELETON_TIMEOUT`. | §2.1, §5.1, §9 |
| 7 | MED | Addressed. `run_drill(..., limiter=_RUN_SLOTS)`; validate passes `limiter=None`. | §5.1, §9, Decision 20 |
| 8 | MED | Addressed. `DID = ([^/]+)` + `_drill_or_404`; unmatched `/api/*` returns JSON 404. | §7.1, §7.3, §11, §12 |
| 9 | MED | Addressed. `run_subprocess` pinned with `errors="replace"` and `PYTHONUTF8`/`PYTHONIOENCODING`. | §5.1, §12 |
| 10 | NIT | Closed as a decision, but not the reviewer's suggested tab-stop behaviour. FR-6.3 and AC19 literally say "Tab inserts 4 spaces", so strict 4 spaces at any column is kept (Decision 12). The earlier "user decision" wording was wrong (no such user message) and is corrected. | A-1, Decision 12 |
| 11 | NIT | Addressed. Colon rule is `/^(?!\s*#)[^#]*:\s*(?:#.*)?$/`; false negative documented; selftest checks `# note:`. | §10.5, §10.6 |
| 12 | NIT | Addressed. `sort.heap` dropped; `heap.heapsort` is the only id. | §4.3, §4.5, A-4 |
| 13 | NIT | Addressed. | §1 |
| 14 | NIT | Addressed. `run_drill` takes `level` and sets `level`/`wall_ms`. | §5.1, §5.6, §5.7 |
| 15 | NIT | Addressed. `playground.api` loads `data/index.json` lazily and never imports `app`. | §7.2 |
| 16 | NIT | Addressed. Canonical form and hash `7fcee77d...0c09` (recomputed in this workspace: identical). | §9 |
| 17 | NIT | Addressed. `sys.dont_write_bytecode = True` in driver and validate; test asserts no `__pycache__`. | §5.2, §9, §12 |
| 18 | NIT | Addressed. | §7.2 |
| 19 | NIT | Addressed. `load_drills()` returns the bare drills map. | §6 |
| 20 | NIT | Addressed. | §13 |
| 21 | NIT | Addressed. Documented; regression test asserts `has_tests(141) is True`. | §1.1, §12 |
| 22 | NIT | Addressed. Startup catalog print wrapped. | §7.6, §11 |

Additional fix found while revising (not in the review): `threading.stack_size(256 MiB)` raises `ValueError` on this machine (Python 3.13.1, Windows). The driver now uses 128 MiB (a 19,000-deep recursion verified) with a 64 MiB fallback (§5.2, A-8).

## Review Responses (revision 3, against the revision-3 design-review.json)

All 18 findings are addressed; none are backlogged or ignored.

| # | Sev | Response | Where |
|---|---|---|---|
| 1 | MED | Addressed as suggested. Backspace is a guarded `addCommand` that falls back to `deleteLeft` when `rules.backspace` doesn't apply; `onKeyDown` is not used. Selftest asserts col 8 → 4 (rule, bound handler, and real-key layers) and `(|)` removal. | §10.5 rules table, §10.6, Decision 11, A-10 |
| 2 | MED | Addressed. `to_list_safe`/`to_tree_list_safe` (visited set, 1e6 cap, `__invalid_structure__`), private `OUT` table for every output conversion, `to_json_value(x, who)` catches any exception (incl. RecursionError) → `__unserializable__` for user, `internal_error` for reference; marker in reference output → `internal_error`. | §1, §3.5, §5.2, §5.4, §11, §12, Decision 23 |
| 3 | MED | Addressed. `PYTHONHASHSEED=0` in `run_subprocess`; §5.3 documents it; `GEN_NONDET`/`GEN_JSON` moved into subprocess `gencheck` jobs; driver test compares inputs across two separate submit processes. | §1, §2.1, §5.1, §5.2, §5.3, §9, §11, §12, Decision 24 |
| 4 | MED | Addressed. `stats_section()` wrapped in try/except → `playground: null` + stderr; activity merge stays outside; `PG.dashboardCard(null)` → `''`; API test with missing `groups.json`. | §6, §11, §12, Decision 25 |
| 5 | NIT | Addressed. Fixture groups `FXA`/`FXB` (track ds, topic Fixture), ids `fxa-*`/`fxb-*`, 3 drills and ≥ 1 variation each, 3 coverage ids split across them. | §12 |
| 6 | NIT | Addressed. Bubble-phase listener on `.pg-workspace`, skips `defaultPrevented` and `.monaco-editor` targets; shared in-flight guard. | §10.5 shortcuts |
| 7 | NIT | Addressed. `PG.leave()` flushes the debounce to localStorage, sends keepalive `/save` for dirty levels, then disposes. | §10.5 Autosave |
| 8 | NIT | Addressed. `has_variation` added to catalog drills; `levels_passed` derivation defined. | §7.2 |
| 9 | NIT | Addressed. `got = out[:k]`, `op_index = k` (constructor 0), UI shows "—" for rows without `got`. | §5.2 step 6, §5.4, §10.3 |
| 10 | NIT | Addressed. Per-case reference progress lines; Run-mode custom case timeout in reference → `invalid_testcase`. | §5.2 step 4, §5.7, §11, §12 |
| 11 | NIT | Addressed. Probe set extended with `[[]]`, `[{}]`, both markers; `__truncated__` removed from §3.4 with the reason. | §3.4, §9 |
| 12 | NIT | Addressed by documenting the leniency (kept harness semantics). | §5.5, Decision 26 |
| 13 | NIT | Addressed. Global type-word rules (int excludes bool, number finite, identifier excludes keywords). | §3 intro |
| 14 | NIT | Addressed. `conv` = single-key dict with key in `CONVERT_IN` (`list`, `tree`, `graph`, `cycle_list`). | §5.4 |
| 15 | NIT | Addressed. `fnmatchcase` against drill id, group id, and lower-case group dir. | §9, §13 |
| 16 | NIT | Addressed. §13 lists §1.1 with the tool rule; §1.1 names the forbidden cmdlets. | §1.1, §13 |
| 17 | NIT | Addressed. Non-numeric/negative `Content-Length` → 400; NUL rejected in static paths; tests added. | §1.1, §7.4, §11, §12 |
| 18 | NIT | Addressed. Header "begins with", extra imports allowed, unchecked; Hints tab shows `variation.hints`; `related` catches `FileNotFoundError`; runtime estimate includes gencheck/phase 1 (and gencheck runs in the pool). | §2.1, §10.3, §7.2, §9 |

## Review Responses (revision 4)

All 12 findings of the revision-4 review are addressed with the reviewer's suggested fix; none are backlogged or ignored. This revision is FINAL.

| # | Sev | Change | Where |
|---|---|---|---|
| 1 | HIGH | Emitted seeds are ≤ 2^53−1 (`new_base_seed = secrets.randbits(53)`, `derive_seed` masks with `JS_SAFE`); API still accepts 0..2^63−1 as int or `^\d{1,19}$` string; user seeds > 2^53−1 are echoed as strings and resent verbatim; seeding and AC24 resubmit round-trip tests added. | Overview header, §5.3, §5.6, §7.3, §10.3, §12, Decision 7 |
| 2 | MED | `rng_param` allowed on class contracts, injected as a keyword arg to the constructor only (`!= entry`, `∉ methods`); RandomizedSet pinned as class + `rng_param` + custom checker; schema and driver tests (`fxb-rset`) added. | §2.1, §3.2, §3.2.1, §4.5, §5.4, §12, Decision 27 |
| 3 | MED | `CatalogError` wraps groups/patterns load failures; the `playground.api` decorator maps it to 500 JSON (never the 404 `FileNotFoundError` path); missing `DRILLS_ROOT` → empty catalog + warning; API tests added. | §7.1, §8, §11, §12 |
| 4 | MED | New `REF_SLOW` check: reference-as-user `runtime_ms` must be ≤ `2000 * count / 200`; documented in §2.1. | §2.1, §9, Decision 28 |
| 5 | MED | New samples-only Run of `starter.py` and `variation/starter.py`; accepted → `STARTER_PASSES_SAMPLES`; fixture test and runtime estimate updated. | §2.1, §9, §12 |
| 6 | NIT | `run_subprocess` passes `stdin=subprocess.DEVNULL`; `input()` → `EOFError` → `runtime_error`; driver test added. | §5.1, §11, §12 |
| 7 | NIT | Content rule: `rng_param` requires rng-independent output or `compare: "custom"`; enforced by new `RNG_COMPARE` via validate-only `user_rng_salt`. | §2.1, §3.2, §5.1, §5.3, §5.4, §9, §12 |
| 8 | NIT | Class contracts require `max_size <= 2000`; `GEN_JSON` fails `len(ops) > 2000`. | §2.1, §3.2, §3.2.1, §9, §12 |
| 9 | NIT | `seed`/`count`/`elapsed_s` read only by submit (ignored elsewhere); run/submit save happens after validation and before execution, non-fatal with `save_error`; reveal returns `progress: null` + `progress_error` on `OSError`. | §5.6, §7.2, §7.3, §11, §12 |
| 10 | NIT | One drill-count figure everywhere: ≈ 300–330 (bounds 264–528). | Overview, §4.4 |
| 11 | NIT | `_read_file` returns an empty wrapper unless the file is a dict with a dict `drills`; warns once per process; tests added. | §6, §11, §12 |
| 12 | NIT | New `STARTER_TODO` validate code; reference viewer created via `PGEditor.createViewer` with no `addCommand`; selftest row for Ctrl+Enter / Tab isolation. | §2.1, §9, §10.1, §10.3, §10.6, §12 |
