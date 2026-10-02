# Technique Playground: Final Summary

Verdict: validation gate PASS (0 failures). UI review APPROVED with 2 non-blocking findings. Playwright UI verification passed 88 of 88 checks.

## 1. Files added and changed

The project is not a git repository, so this list comes from the plan and the directory tree, not from a diff.

Added
- `playground/`: `__init__.py`, `api.py`, `catalog.py`, `driver.py`, `runner.py`, `schema.py`, `seeding.py`, `validate.py`, `vendor_editor.py`, and `groups.json` (9 buckets, 18 Track A groups, 70 Track B groups, and the coverage map).
- `playground/drills/ds/…` and `playground/drills/patterns/…`: 295 drill directories. Each one has a spec, a drill statement, starter levels (skeleton, template, and variation where present) and a reference.
- `core/paths.py`: the `lp()` long-path helper for Windows MAX_PATH.
- `static/playground/`: `editor.js` (Monaco setup with Python indent rules), `playground.js` (picker, workspace and session), `playground.css`, and `selftest.html`.
- `static/vendor/monaco-editor-0.52.2/` (`min/`, `LICENSE`, `ThirdPartyNotices.txt`) and `static/vendor/VERSIONS.json`.
- Tests: `tests/pg_helpers.py`, `test_pg_api.py`, `test_pg_compare.py`, `test_pg_driver.py`, `test_pg_paths.py`, `test_pg_progress.py`, `test_pg_schema.py`, `test_pg_seeding.py`, `test_pg_structures.py`, `test_pg_validate.py`, `test_regression_problems.py`.

Changed
- `core/runner.py`: new `run_subprocess(args, timeout)`. It uses `sys.executable`, `cwd=ROOT`, stdin set to DEVNULL, UTF-8 with `errors="replace"`, and `PYTHONHASHSEED=0`. `run_tests` now calls it, and its return values are unchanged.
- `core/structures.py`: added `to_linked_cycle` (`CONVERT_IN["cycle_list"]`), `SAFE_CAP`, and the iterative `to_list_safe` / `to_tree_list_safe`. These detect cycles, shared nodes, node lists over the cap, and non-node objects. The existing functions are untouched.
- `core/progress.py`: added drill progress in `data/drill_progress.json`, with `load_drills`, `record_drill_submit` and `mark_reference_revealed`. History is capped at 50, and writes are atomic (`.tmp` + `os.replace`) with a bounded retry on Windows `PermissionError`. The existing functions are unchanged.
- `app.py`: added 7 routes under `/api/playground/` (`catalog`, `drill/<id>`, `drill/<id>/reference|run|submit|save`, `progress`). A POST guard now applies to every POST, including the existing problem routes. It checks Content-Length (400 if invalid, 413 if too large), requires Content-Type `application/json` (403), and requires Host and Origin to be `127.0.0.1`/`localhost` on the server's port (403). The `/vendor/…` static files are served with an immutable cache header.
- `static/index.html`: added the Playground nav link, the `#/playground` and `#/drill/<id>` routes, a dashboard card, and the playground script and style includes.
- `data/patterns.json`: appended 10 new ids: `MAJORITY`, `COORDCOMP`, `RANGEPREFIX`, `ORDEREDSET`, `SHORTPATH`, `SCC`, `DPTREE`, `DPDIGIT`, `MITM`, `NUMTHEORY`. The total is now 70, and the hash check confirms the original 60 entries are unchanged.
- `data/index.json` is unchanged (393 entries).

## 2. Drill counts

The totals are 295 drills (107 with a variation) in 88 groups. Every group has 3 to 6 drills.

By track: Data Structures (`ds`) has 63 and Patterns (`patterns`) has 232.

| Topic | Drills |
|---|---|
| ds / Linear Structures | 18 |
| ds / Trees & Heaps | 21 |
| ds / Range Queries | 9 |
| ds / Caches | 6 |
| ds / Graphs & Sets | 6 |
| ds / Hashing | 3 |
| patterns / Arrays & Hashing | 38 |
| patterns / Dynamic Programming | 33 |
| patterns / Graphs | 28 |
| patterns / Trees | 18 |
| patterns / Two Pointers & Sliding Window | 15 |
| patterns / Stack & Queue | 15 |
| patterns / Bit Manipulation & Math | 15 |
| patterns / Design & Simulation | 13 |
| patterns / Binary Search | 12 |
| patterns / Linked List | 11 |
| patterns / Heap / Priority Queue | 9 |
| patterns / Advanced | 9 |
| patterns / Backtracking | 8 |
| patterns / Strings | 8 |

Groups by drill count (all other groups have 3):
- 6: `DS_SLL`, `SORTCUSTOM`, `GRAPHADV`
- 5: `DS_TRAVERSAL`, `DS_BST`, `BIT`, `STRMATCH`
- 4: `DS_HEAP`, `DS_TRIE`, `INTERVAL`, `GREEDY`, `STACK`, `MONOSTACK`, `DESIGNQ`, `LLBASIC`, `LLCYCLE`, `SHORTPATH`, `BACKTRACK`, `BTCONSTR`, `NUMTHEORY`, `DESIGN`

`validation-report.json` → `drill_counts.by_group` has the full per-group breakdown, including how many drills in each group have a variation.

## 3. How to run

```
python app.py          # or: py -3 app.py   (optional: --port 8080, --no-browser)
```

Open `http://127.0.0.1:5000/#/playground` (the Playground link in the nav). The playground is a hash route on the existing single-page app, not a separate `/playground` path. Steps:
1. Pick tracks, topics or groups and optional difficulty and company filters, then start a session. Drills are randomized.
2. In each drill, choose a level (skeleton, template or variation) and write your code.
3. Ctrl+Enter runs the sample cases. Ctrl+' submits, which runs the samples plus 100 seeded random cases.

Other commands:
- `py -3 -m unittest` runs the tests.
- `py -3 -m playground.validate --jobs 8` validates every drill.

## 4. Editor version

The Monaco editor is pinned to 0.52.2 and vendored locally at `static/vendor/monaco-editor-0.52.2/min/vs`. `static/vendor/VERSIONS.json` records its version, source tarball URL, sha512 integrity hash, sha256 of the tarball, MIT license, and excluded paths (`min/vs/language/**` and the nls message bundles). The playground does not use a CDN fallback.

The existing Problems page still loads CodeMirror 5.65.16 from cdnjs, which is unchanged. It needs network access.

## 5. What was and was not verified

Verified
- Unit tests: `py -3 -m unittest` ran 137 tests, all OK.
- Drill validation: `playground.validate --jobs 8` reported 0 failures. It checked 295 of 295 drills, coverage 152/152, with no groups out of range.
  - Earlier runs failed because of timeouts under 8-way load. The fix was to shrink `max_size` for `twoptr-count-pairs-below-target` and `twoptr-move-zeros-inplace`.
- Catalog: 295 drills, 0 warnings.
- Regression:
  - The reference solutions for problems 1, 141 and 146 still pass through `core/runner`.
  - `data/index.json` and the playground tree are byte-identical before and after `bank.generate`.
  - `bank.generate` itself exits 1 because of a MAX_PATH error that was already there before this work (`problems/0121_…`). It was left untouched.
- Server smoke test on 127.0.0.1 (27 checks, all pass):
  - The catalog and all 295 drill details load, and drill details do not leak the reference.
  - Run and submit produce the expected results, and resubmitting with the same seed reproduces the same failure.
  - The POST guard returns 403 for a wrong Content-Type, Origin or Host, on both playground and existing problem routes.
  - Bad input returns 400 or 404 as expected.
  - A 10 s timeout ends the run while the server stays responsive.
  - The vendored loader.js is served.
- Editor behaviour, checked with Playwright in Chromium against the live server (88/88 checks; screenshots `ui-01` to `ui-11`), with external network blocked:
  - Monaco loads from `/vendor` with highlighting and line numbers.
  - Enter after `:` indents by 4, and an indented non-colon line keeps its indent.
  - Enter after `return`, `pass`, `break`, `continue` or `raise` dedents.
  - Tab inserts 4 spaces and never `\t`. Shift+Tab outdents, and Backspace removes 4 spaces of indentation at a time.
  - Brackets and quotes auto-close and step over.
  - Ctrl+/ toggles comments.
  - `else:` and `elif` auto-dedent to the matching block.
  - `#` inside a string is not treated as a comment.
  - Ctrl+Enter runs and Ctrl+' submits.
  - The reference viewer is read-only and isolated from the main editor.
  - The picker's tri-state checkboxes and filter counts are correct, and sessions keep their position, level and code across reloads.
  - Splitter positions persist, and the Related Problems links work.
  - No console errors.

Not verified
- Only Chromium was tested. Firefox, Safari and macOS Cmd-key bindings were not.
- No manual testing with screen readers or other assistive technology. The ARIA roles were only checked by script.
- Behaviour with network access was not tested. The CodeMirror CDN requests on the Problems page were blocked during the Playwright run.
- Two known non-blocking issues from the UI review are still open:
  - Visiting a drill inside a session overwrites that drill's own saved level preference.
  - Enter after a colon does not indent when the line contains a raw string ending in a backslash (for example `r'\'`).

## 6. Security note

User code runs locally with no sandbox. Each Run or Submit starts a Python subprocess limited only by a timeout. There is no filesystem, network or process isolation, so drill code runs with your user account's full permissions. Only run code you trust.

The server binds to `127.0.0.1` only, and every POST must pass the guard: JSON Content-Type, a Host of `127.0.0.1` or `localhost` on the server's port, and either no Origin or an Origin from that same host and port. This blocks cross-site and DNS-rebinding requests from browser pages. It does not protect against other processes on the same machine. The API has no authentication.
