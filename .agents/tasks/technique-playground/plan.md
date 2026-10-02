# Implementation Plan: Technique Playground

Source of truth: `design.md` revision 4 (FINAL). Section numbers (§) below refer to it. Acceptance criteria (AC1–AC36) refer to `requirements.md`. This plan sequences the design and doesn't re-decide it. Where this plan makes a choice the design leaves open, it says so under "Planner decisions".

## Ground rules (every phase)

- Project root (absolute, 217 chars): `c:\Users\P3193390\AppData\Local\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\Claude\local-agent-mode-sessions\64aeda97-016c-4267-b767-40545653776c\fbecf389-72f5-4cf4-8315-9b03035752ae\0d812930\outputs\dsa-practice`. Below it is written `<ROOT>`. Work directly in `<ROOT>`. There's no worktree, and the directory isn't a git repo, so there's nothing to commit. Leave all changes in place.
- Python is `py -3` (3.13.1). `python` is not on PATH, so every command below uses `py -3`, run with `cwd = <ROOT>`. Code must stay Python 3.9-compatible: no `match`, no runtime `X | Y` annotations, no 3.10+ stdlib APIs (A-5). Stdlib only (NFR-1).
- Tests: `py -3 -m unittest` from `<ROOT>`. `tests/` must be a package (`tests/__init__.py`). Don't name any fixture file `test*.py`.
- **Windows long paths (hard constraint, §1.1).** `LongPathsEnabled = 0` and the root is 217 chars, so every drill file (≈290–330 chars), vendored Monaco file (≈296 chars) and `problems/0141_linked-list-cycle/*` (262 chars) is unreachable with plain paths.
  - All new Python filesystem access goes through `core.paths.lp()`, which adds the `\\?\` prefix. That covers `open`/`read_text`/`write_text`, `os.makedirs`, `os.scandir`, `glob`/`rglob`, `importlib.util.spec_from_file_location`, `shutil.rmtree`, and subprocess path arguments.
  - Create and read drill and vendor files with the agent's file-write and file-read tools (verified to handle 321-char paths), or with Python via `lp()`.
  - **Never** use PowerShell 5.1 cmdlets (`Get-Content`, `Set-Content`, `New-Item`, `Out-File`, `Test-Path`, `Get-ChildItem`) on drill or vendor paths. They fail or silently return False.
  - Paths shown to users (tracebacks, validate output) have the `\\?\<ROOT>\` prefix stripped to a repo-relative form.
- Set `$env:PYTHONDONTWRITEBYTECODE = "1"` in every shell that runs validate or tests in parallel, so branches don't race on `playground/__pycache__`.
- Never start the server on port 5000, because a user instance may be running there. Smoke tests use `--port 5057 --no-browser`. Start the server in the background, stop it by its PID afterwards, and never kill other python processes.

## Planner decisions

1. **The exemplar group is `TWOPTR`** (bucket 4, `playground/drills/patterns/twoptr/`), which phase 1 authors. The design's normative function example (§3.4) is already a TWOPTR drill. Its three drills use three different contract shapes (`exact`, `arg:` in-place, `unordered_deep`), so content authors get a validated pattern for each. Class drills are shown by the `tests/fixtures/playground` fixtures (`fxa-class`, `fxb-rset`). Bucket 4 inherits `twoptr/` as already done. It may change those files only to fix a validate failure in them.
2. **Content branches self-check aggregates with a temp script.** `validate --only` skips the count and coverage checks (§9), so each content branch runs the small read-only bucket check script given in Phase 2 from `%TEMP%`. No new repo file is needed.
3. **The phase-3 "regenerate index" step means rebuilding the playground catalog.** The gate loads `playground.catalog.get_catalog()` fresh and requires 0 warnings and a drill count in 264..528. It also confirms `data/index.json` is untouched (393 entries). Nothing in this feature writes `data/index.json`.
4. **Validate concurrency in parallel branches is `--jobs 2`.** Nine branches with the default `--jobs 8` would oversubscribe the CPU and produce false `REF_SLOW` failures. The gate runs the authoritative full validate serially with `--jobs 8`. A `REF_SLOW` failure that appears only under branch contention is re-judged there.
5. **The UI verification is automated with headless Edge** (`C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`, present) plus `node --check` (Node v24 present, used only as a syntax checker, never as a runtime dependency). `selftest.html` renders a machine-readable summary element so the result can be checked.

---

## Phase 1: Framework (workflow step `framework`)

Satisfies the machinery for AC4–AC9, AC16, AC21–AC32, AC34, AC35, and parts of AC36. Items are in dependency order, and each leaves `py -3 -m unittest` green.

- [ ] 1. Create `core/paths.py` with `lp(p) -> Path`. It returns an absolute path with the `\\?\` prefix (UNC becomes `\\?\UNC\...`). It is idempotent (never double-prefixes) and is the identity on non-Windows. Add `strip_lp(p) -> str` to convert a path to repo-relative form for display. Create `tests/__init__.py` and `tests/test_pg_paths.py` covering prefix-once, UNC, idempotence, and the non-Windows identity (patch `os.name`).
      Files: `core/paths.py`, `tests/__init__.py`, `tests/test_pg_paths.py`
      Verify: `py -3 -m unittest tests.test_pg_paths` passes.

- [ ] 2. Refactor `core/runner.py`:
      - Add `run_subprocess(args, timeout)` exactly as in §5.1: `[sys.executable, *args]`, `cwd=ROOT`, `stdin=DEVNULL`, UTF-8 with `errors="replace"`, and env `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8`, `PYTHONHASHSEED=0`.
      - Rewrite `run_tests` to call it. Its return values must not change.
      - `problem_dir()` returns `lp(match)`; glob over `lp(PROBLEMS)`.
      - Add `tests/test_regression_problems.py`:
        - `run_tests` with each problem's `reference.py` passes all tests for problems 1, 141 and 146.
        - `app.has_tests(141) is True`.
        - `run_subprocess` on a child that writes byte `0x92` returns text containing `\ufffd` and raises nothing.
      Files: `core/runner.py`, `tests/test_regression_problems.py`
      Verify: `py -3 -m unittest tests.test_regression_problems` passes (AC34 regression core).

- [ ] 3. Extend `core/structures.py` without touching the existing functions (§3.5):
      - `to_linked_cycle({"values","pos"})`, registered as `CONVERT_IN["cycle_list"]`.
      - `SAFE_CAP = 1_000_000`.
      - Iterative `to_list_safe` and `to_tree_list_safe`, which return `{"__invalid_structure__": reason}` for a cycle, a shared node, more than `cap` nodes, or a non-node object.
      - Add `tests/test_pg_structures.py`: on normal inputs the safe converters equal the existing ones, and each of the four failure reasons is returned (use a small `cap`).
      Files: `core/structures.py`, `tests/test_pg_structures.py`
      Verify: `py -3 -m unittest tests.test_pg_structures tests.test_regression_problems` passes.

- [ ] 4. Append the 10 new pattern ids from the §4.2 table to `data/patterns.json` after `DIVCONQ`, with exact `topic`/`name`/`technique` strings: `MAJORITY`, `COORDCOMP`, `RANGEPREFIX`, `ORDEREDSET`, `SHORTPATH`, `SCC`, `DPTREE`, `DPDIGIT`, `MITM`, `NUMTHEORY`. Load the file with `json`, add the keys, and write it back with the file's existing formatting, so the original 60 entries are unchanged in content.
      Files: `data/patterns.json`
      Verify: `py -3 -c "import json,hashlib;p=json.load(open('data/patterns.json',encoding='utf-8'));N={'MAJORITY','COORDCOMP','RANGEPREFIX','ORDEREDSET','SHORTPATH','SCC','DPTREE','DPDIGIT','MITM','NUMTHEORY'};o={k:v for k,v in p.items() if k not in N};print(len(p),len(o),hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()).hexdigest())"` prints `70 60 7fcee77dd1ac56cf7f90b72a81b6ba0a2bf52a585d849054666b29cc33ad0c09` (AC8).

- [ ] 5. Create `playground/__init__.py` (empty) and `playground/seeding.py` exactly as in §5.3: `MAX_SEED`, `JS_SAFE`, `DEFAULT_COUNT=100`, `MAX_COUNT=200`, `new_base_seed`, `derive_seed`, `seed_out`, `size_for`. Add `tests/test_pg_seeding.py` with the §12 row: golden values, every emitted seed ≤ 2^53−1 and float-exact, `seed_out` boundary behaviour, and `size_for` edge sizes, last value equal to `hi`, and monotone.
      Files: `playground/__init__.py`, `playground/seeding.py`, `tests/test_pg_seeding.py`
      Verify: `py -3 -m unittest tests.test_pg_seeding` passes.

- [ ] 6. Author `playground/groups.json` in the §4.1 shape, the single source of truth:
      - `tracks`.
      - `buckets` 1–9 with the §4.1 names.
      - 18 Track A groups (§4.3), with `id`, `track: "ds"`, `bucket`, `topic`, `name`, `technique`, `pattern_ids`. Write a one-line `technique` per group.
      - 70 Track B groups (§4.4), each `{id, track: "patterns", bucket}`, listed in `data/patterns.json` order, with each new id placed after the last existing id of its topic (§7.2 ordering).
      - `coverage`: every coverage id from §4.3 (Track A column) and §4.4 (owned coverage column), each with a human `label` and `owner` = the group named in the table.
      Content branches never edit this file.
      Files: `playground/groups.json`
      Verify: `py -3 -c "import json;g=json.load(open('playground/groups.json',encoding='utf-8'));G=g['groups'];print(len(G),sum(x['track']=='ds' for x in G),len({x['id'] for x in G}),len(g['coverage']),len({c['id'] for c in g['coverage']}))"` prints `88 18 88 <C> <C>` (C = the number of coverage ids in §4.3 + §4.4, with no duplicates). A second check confirms every Track B id exists in `patterns.json`, every `owner` is a group id, and bucket membership matches §4.3/§4.4 exactly.

- [ ] 7. Create `playground/schema.py`. It is pure: `validate_spec(spec, *, groups, patterns, coverage_ids, contract_dir_has_checker=...) -> list[str]`. It implements every rule in §3 (the type words, §3.1, §3.2, the §3.2.1 cross-field rules, §3.3 variation, unknown keys including `random_cases`, the id prefix rule, `topic` mirroring, the `pattern_ids[0] == group` rule for patterns, and order uniqueness via a caller-supplied set). It returns plain strings. Add `tests/test_pg_schema.py` per §12: the §3.4 examples pass, and each rule has a failing case (class `rng_param` valid, `rng_param == entry` or `rng_param ∈ methods` fails, class `max_size: 2001` fails, missing or mismatched `topic` fails).
      Files: `playground/schema.py`, `tests/test_pg_schema.py`
      Verify: `py -3 -m unittest tests.test_pg_schema` passes.

- [ ] 8. Create the unit-test fixtures (§12) under `tests/fixtures/playground/`:
      - `groups.json`: groups `FXA` and `FXB` (track `ds`, topic `Fixture`, `pattern_ids ["HASH"]`) and coverage ids `fx.one`, `fx.two`, `fx.three`.
      - Drills `drills/ds/fxa/{fxa-func,fxa-class,fxa-inplace}` and `drills/ds/fxb/{fxb-custom,fxb-rng,fxb-cycle,fxb-rset}`, each a complete §2 drill (spec, drill.md with the six headings, starter, skeleton, reference, gen, checker when custom, variation where §12 says).
      - Each fixture's `bad/` code files: wrong at large size, syntax error, raises, infinite loop, `os._exit(3)`, and a cyclic list for `fxb-cycle`.
      The fixtures must themselves satisfy every content rule in §2.1, because the clean fixture must pass validate in item 13.
      Files: `tests/fixtures/playground/**`
      Verify: covered by items 9 and 13 (no standalone command).

- [ ] 9. Implement the execution engine:
      - `playground/driver.py`, run as `py -3 -m playground.driver <job.json>`. It covers the setup (dont_write_bytecode, recursion limit, 128 MiB worker-thread stack with a 64 MiB fallback), the steps of §5.2, the `execute` function and class semantics of §5.4 (rng injected into the constructor only), `compare_case` (§5.5), the private cycle-safe `OUT` table, `to_json_value` with markers, `node_index`, the output_from modes, `gencheck` mode, first-failure stop, and the result written to `result_file` in the §5.6 shape with truncation.
      - `playground/runner.py`: `run_drill(...)` and `Busy` (§5.1), `_RUN_SLOTS = BoundedSemaphore(4)`, the `limiter` parameter, temp dir under `%TEMP%` with `job.json` and `user.py`, `lp` strings in the job, the abnormal-exit and timeout table of §5.7 driven by `progress.jsonl`, setting `level` and `wall_ms`, the stderr log line format, and `rmtree` with one retry.
      - Add `tests/test_pg_compare.py` (unit, imports `compare_case` from the driver) and `tests/test_pg_driver.py` (integration through `run_drill` against the fixtures, every row in the §12 table: AC24 seed round-trip including the string seed `"9007199254740993"`, the 10-submit stability check for `fxb-rng` and `fxb-rset` (AC27), the cyclic list → `wrong_answer`, `input()` → `runtime_error` with EOFError, the hash-order cross-process check, and the reference loop on a custom case → `invalid_testcase`).
      Depends on items 2, 3, 5, 7, 8.
      Files: `playground/driver.py`, `playground/runner.py`, `tests/test_pg_compare.py`, `tests/test_pg_driver.py`
      Verify: `py -3 -m unittest tests.test_pg_compare tests.test_pg_driver` passes (AC23–AC29 engine behaviour).

- [ ] 10. Extend `core/progress.py` with the drill functions of §6, all sharing `_lock`:
      - `DRILL_FILE = data/drill_progress.json`.
      - `_read_file`/`_write_file` handle the `{"version":1,"drills":...}` wrapper, with tolerant reads and a warning printed once per process, and an atomic write via `.tmp` + `os.replace`.
      - `load_drills()`, `record_drill_submit(...)`, `mark_reference_revealed(...)`, with history capped at 50.
      The existing functions stay unchanged. Add `tests/test_pg_progress.py` per §12, patching `DRILL_FILE` to a temp path.
      Files: `core/progress.py`, `tests/test_pg_progress.py`
      Verify: `py -3 -m unittest tests.test_pg_progress` passes (AC32 mechanics).

- [ ] 11. Create `playground/catalog.py` (§8):
      - Module attributes `DRILLS_ROOT` and `GROUPS_FILE`, which tests can patch.
      - `CatalogError`.
      - A `Drill` dataclass with `contract(level)`.
      - `get_catalog()`, cached by the (spec count, max mtime) signature over `os.scandir` with `lp`.
      - Specs are validated with `schema.validate_spec`. Bad, duplicate and mismatched drills are skipped with warnings.
      - A missing `DRILLS_ROOT` produces the warning `"playground/drills/ not found"`.
      - Topic derivation, ordering per §7.2, and mastery plus `by_level` aggregation (A5).
      Files: `playground/catalog.py`
      Verify: `py -3 -c "import playground.catalog as c;c.DRILLS_ROOT=c.ROOT/'tests'/'fixtures'/'playground'/'drills';c.GROUPS_FILE=c.ROOT/'tests'/'fixtures'/'playground'/'groups.json';k=c.get_catalog();print(len(k.drills),k.warnings)"` prints `7 []`. Full coverage of the catalog comes from item 12's API tests.

- [ ] 12. Create `playground/api.py` and wire it into `app.py`.
      - `playground/api.py`:
        - `ApiError` and the `handler` decorator, which maps `ApiError` and `CatalogError` to JSON (§7.1).
        - `ID_RE` and `_drill_or_404`.
        - `api_catalog`, `api_drill` (never reads `reference.py`), `api_reference`, `api_run`, `api_submit`, `api_save`, `api_progress`, `stats_section()`.
        - Every validation rule of §7.3, including the endpoint-applicability rule.
        - Save ordering and `save_error` (§7.2).
        - The work dir `data/playground_work/<id>/<level>.py` via `lp`.
        - `related` from a lazily loaded `data/index.json` (never `import app`).
        - Progress recorded only on a non-internal submit.
      - `app.py`:
        - `import playground.api`.
        - Append the 7 routes of §7.1 with `DID = r"([^/]+)"`.
        - JSON 404 for any unmatched `/api/*`.
        - The POST guard in `_dispatch`, in the exact order of §7.4: Content-Length parse → 413 → Content-Type → Host → Origin → JSON parse. It applies to **all** POSTs, including `/api/problem/<id>/run` and `/save`.
        - `_static` rebuilt on `lp(STATIC)` with the `posixpath.normpath` containment check (§1.1). Reject `..`, absolute paths, `\`, `:` and NUL with 404.
        - `mimetypes.add_type` for `.js`, `.css`, `.ttf`, `.json`.
        - `_send(..., cache=None)`, with `/vendor/` responses served as immutable for 1 year.
        - `api_stats` gains the guarded `playground` section and the drill activity merge (§6).
        - The `main()` startup print of drill count and warnings, wrapped in try/except (§7.6).
      - Add `tests/test_pg_api.py`: a real `ThreadingHTTPServer` on port 0 in a thread, with the catalog and progress roots patched to the fixtures and temp dirs. Cover the full §12 matrix: 400/403/404/413, the guard on both drill submit and `/api/problem/1/run`, `Content-Length: abc`, `/%00x`, a missing or invalid `GROUPS_FILE` giving 500 JSON plus `playground: null` in stats, the reference never appearing in drill detail, run vs submit progress, `save_error`, and the reveal `progress_error`. Add the static-containment cases to `tests/test_pg_paths.py`.
      Depends on items 9–11.
      Files: `playground/api.py`, `app.py`, `tests/test_pg_api.py`, `tests/test_pg_paths.py`
      Verify: `py -3 -m unittest` passes in full. `py -3 app.py --port 5057 --no-browser` starts and prints the problem banner plus the playground line; stop it by PID (AC16, AC28 responsiveness, AC29, AC30, AC31).

- [ ] 13. Create `playground/validate.py` (§9):
      - CLI options `--jobs`, `--only` (fnmatchcase on drill id, group id and group dir), `--seed 20260101`, `--count 200`, `--root`, `--groups`.
      - Phase 1 static checks, with every listed code. `GEN_NONDET`/`GEN_JSON` run as `gencheck` jobs, and the `CHECKER_FRAGILE` probe set is part of this phase.
      - Phase 2 execution via `run_drill(..., limiter=None)` in a `ThreadPoolExecutor`: `REF_FAIL`, `TIMEOUT_REF`, `REF_SLOW` (budget `2000*count/200` ms), `RNG_COMPARE` with `user_rng_salt=1`, `STARTER_PASSES_SAMPLES` for main and variation starters, and the ordered starter/skeleton Submit checks with the exact message "starter passes".
      - Phase 3 aggregates: `COUNT`, `NO_VARIATION`, `COVERAGE`, `UNKNOWN_GROUP`, and `NEW_PATTERN` with `ORIG_SHA256`.
      - Output: `FAIL <id> <CODE>: <reason>` lines, the summary tables (per track, per topic, per group count and variations, coverage covered/total), and a final line exactly `<N> failures`. Exit codes are 0, 1, or 2 on a crash.
      - `sys.dont_write_bytecode = True`.
      - Add `tests/test_pg_validate.py`: the clean fixture gives exit 0 and "0 failures", and every mutation in the §12 row gives exit 1 with the right code. Assert that no `__pycache__` appears under the fixture drills.
      Files: `playground/validate.py`, `tests/test_pg_validate.py`
      Verify: `py -3 -m playground.validate --root tests/fixtures/playground/drills --groups tests/fixtures/playground/groups.json` ends with `0 failures`, exit 0. `py -3 -m unittest tests.test_pg_validate` passes (AC2–AC7 mechanics).

- [ ] 14. Create `playground/vendor_editor.py` (§10.2) and run it once (network needed):
      - Download `monaco-editor-0.52.2.tgz` with `urllib.request` and verify the sha512 integrity. On mismatch, delete the download and exit 1.
      - Extract with safe member names through `lp()`, keeping only `LICENSE`, `ThirdPartyNotices.txt` and `min/vs/**`, minus `min/vs/language/**` and `min/vs/nls.messages.*.js`.
      - Write `static/vendor/VERSIONS.json` in exactly the §10.2 shape.
      If the download fails twice, stop and report it with `send_message` severity `warning`. The design forbids a CDN fallback, and AC18 requires the vendored files.
      Files: `playground/vendor_editor.py`, `static/vendor/VERSIONS.json`, `static/vendor/monaco-editor-0.52.2/**`
      Verify: `py -3 -m playground.vendor_editor` exits 0. `py -3 -c "from core.paths import lp;from pathlib import Path;b=Path('static/vendor/monaco-editor-0.52.2');print(all(lp(b/p).is_file() for p in ['LICENSE','min/vs/loader.js','min/vs/editor/editor.main.js','min/vs/editor/editor.main.css','min/vs/base/worker/workerMain.js','min/vs/basic-languages/python/python.js','min/vs/base/browser/ui/codicons/codicon/codicon.ttf']), lp(b/'min/vs/language').exists())"` prints `True False`. With the server on 5057, `GET /vendor/monaco-editor-0.52.2/min/vs/loader.js` returns 200 with `text/javascript` and the immutable `Cache-Control` header.

- [ ] 15. Author the exemplar group `TWOPTR` (Planner decision 1) under `playground/drills/patterns/twoptr/`. It has 3 drills, all following §2/§2.1/§2.2 exactly, with `pattern_ids ["TWOPTR"]`, `topic` equal to `patterns.json["TWOPTR"].topic`, `covers []`, and companies taken from the `data/index.json` problems with `pattern_code == "TWOPTR"`.
      1. `twoptr-count-pairs-below-target`: the §3.4 spec verbatim, with variation `count_pairs_in_range`, plus all files.
      2. `twoptr-move-zeros-inplace`: function, `output_from: "arg:nums"`, `return_type` absent, compare `exact`. Samples must include a zero that isn't at the end, so the `pass` starter fails on Run.
      3. `twoptr-three-sum-zero`: function, compare `unordered_deep`, returns the unique triplets. Choose `max_size` (start at 400) so `REF_SLOW` passes and O(n³) brute force times out at max size.
      Skeletons follow the fail-fast rule (progress steps pre-filled, blanks as `raise NotImplementedError("TODO: ...")` inside loops). Write every file with the file-write tool.
      Files: `playground/drills/patterns/twoptr/**`
      Verify: `py -3 -m playground.validate --only twoptr --jobs 4` ends with `0 failures`.

- [ ] 16. Update `.gitignore` with `data/drill_progress.json` and `data/playground_work/`. Update `README.md`:
      - A Playground section (picker, levels, Run/Submit semantics, seeds).
      - `py -3 -m playground.validate` and its options.
      - The content layout and rules summary, with a pointer to `design.md` §2–§3.
      - The vendored Monaco version `0.52.2` plus `static/vendor/VERSIONS.json`.
      - The note that user code runs locally and unsandboxed.
      - The long-path note (A-7) and the `with_tests` changelog note from §1.1.
      - An updated Layout block.
      The editor manual checklist is added in Phase 4.
      Files: `.gitignore`, `README.md`
      Verify: `py -3 -m unittest` passes in full. `py -3 -m playground.validate --only twoptr` ends with `0 failures` (AC36 partial).

Phase 1 exit criteria: `py -3 -m unittest` passes, the fixture validate and the `--only twoptr` validate both print `0 failures`, and the server starts on 5057. Record a short hand-off note in the step output listing any deviations from the design.

---

## Phase 2: Content generation (workflow step `content-fan-out`, 9 parallel branches)

Satisfies AC1, AC2, AC3, AC9, AC17 (TRIE-tagged drills), AC23 (per-drill budget), AC26, AC27.

### Rules for every branch

- **Write only your bucket's group directories** (table below). Read-only for everything else, including `playground/groups.json`, `data/patterns.json`, all framework code, `tests/`, and other buckets' directories. If you find a framework bug or need a `groups.json` change, don't edit it. Report it in your final message, and phase 3 fixes it.
- Each drill is `playground/drills/<track>/<group_dir>/<drill_id>/` with the files of §2. Ids are `<group_slug>-<name>` (for example `ds-sll-reverse`, `dp1d-house-robber-line`), match `^[a-z0-9]+(?:-[a-z0-9]+)*$`, and are at most 48 chars. Each group has 3–6 drills (default 3, more where owned coverage needs it, per the §4.4 expected counts), with unique `order` values and at least one drill with a `variation`.
- Follow every content rule:
  - §2.1: the header, plain module-level functions, the rng fairness rule, no `TODO` in `starter.py`, a starter that fails at least one sample on Run, a fail-fast skeleton with at least one `# TODO:`, no TODO/TBD/FIXME in drill.md/reference/gen/checker, a gen that uses only `rng`, JSON-only outputs, the class op cap of 2,000, and the 2 s reference budget for 200 cases.
  - §2.2: the six drill.md headings, with the first sample shown in Examples.
  - §3: the exact schema; `topic` must equal the group's topic.
  - §3.4: checker totality (open with a shape guard).
  - §4.5: Track B drills must not duplicate Track A operations.
  - §5.4/§5.5: the class `conv` wrappers, per-op compare, and the `"op <k>:"` reason convention.
- Use `tests/fixtures/playground/drills/**` (class drills `fxa-class` and `fxb-rset`, custom checker `fxb-custom`, `cycle_list` + `node_index` in `fxb-cycle`) and `playground/drills/patterns/twoptr/**` as working patterns.
- Long paths: create every file with the agent's file-write tool. No PowerShell file cmdlets.
- `companies`: 1–5 of google/amazon/meta/apple/microsoft. Derive them from the `data/index.json` problems whose `pattern_code` is in the drill's `pattern_ids` (A-3).
- Track A `pattern_ids` use the group's recommended ids from §4.3. Track B `pattern_ids[0]` must equal the group id.

### Per-branch verification (run for each owned group as you finish it, then once at the end)

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
py -3 -m playground.validate --only "<group_dir>" --jobs 2      # exact group dir, no '*' (e.g. "design" must not also select "designq")
```

This must end with `0 failures` for every owned group. Then run the aggregate self-check (Planner decision 2). Write this script once to `$env:TEMP\pg_bucket_check.py` with the file-write tool, then run `py -3 $env:TEMP\pg_bucket_check.py <ROOT> <GROUP_ID> <GROUP_ID> ...` with your bucket's group ids. It must print `0 failures`.

```python
import json, sys
from pathlib import Path
root = Path(sys.argv[1]); sys.path.insert(0, str(root))
from core.paths import lp
mine = set(sys.argv[2:])
g = json.loads(lp(root / "playground" / "groups.json").read_text(encoding="utf-8"))
counts, varis, covered = {}, {}, set()
for sp in lp(root / "playground" / "drills").glob("*/*/*/spec.json"):
    s = json.loads(sp.read_text(encoding="utf-8"))
    if s.get("group") not in mine:
        continue
    counts[s["group"]] = counts.get(s["group"], 0) + 1
    varis[s["group"]] = varis.get(s["group"], 0) + ("variation" in s)
    covered.update(s.get("covers", [])); covered.update(s.get("variation", {}).get("covers", []))
bad = 0
for gid in sorted(mine):
    n, v = counts.get(gid, 0), varis.get(gid, 0)
    ok = 3 <= n <= 6 and v >= 1
    bad += not ok
    print(f"{gid}: {n} drills, {v} with variation  {'OK' if ok else 'FAIL'}")
for c in g["coverage"]:
    if c["owner"] in mine and c["id"] not in covered:
        print("UNCOVERED", c["id"]); bad += 1
print(f"{bad} failures")
```

A branch is done when both checks pass. Its final message lists drill ids per group, which drills have variations, and any framework issues it found.

### Bucket ownership (directories are disjoint; each path has exactly one owner)

| Bucket | Owned directories (only these may be written) | Groups and owned coverage ids | Notes |
|---|---|---|---|
| 1 DS-linear | `playground/drills/ds/{ds_dynarray,ds_sll,ds_dll,ds_stack,ds_queue}/` | `DS_DYNARRAY`, `DS_SLL` (5–6 drills), `DS_DLL`, `DS_STACK`, `DS_QUEUE`; all `dynarray.*`, `sll.*`, `dll.*`, `stack.*`, `queue.*` ids of §4.3 | Mostly class drills. Cycle drills use `cycle_list` + `node_index` (`sll.detect_cycle`, `sll.cycle_start`). Use a variation for paired ops (`sll.reverse_iter` main + `sll.reverse_rec` variation). |
| 2 DS-trees-heaps-tries | `playground/drills/ds/{ds_heap,ds_traversal,ds_bst,ds_avl,ds_trie}/` | `DS_HEAP` (4–5), `DS_TRAVERSAL` (4), `DS_BST` (4–6), `DS_AVL`, `DS_TRIE`; all `heap.*`, `trav.*`, `bst.*`, `avl.*`, `trie.*` ids | Tree I/O uses `arg_types {"root": "tree"}` and `return_type "tree"`. `DS_TRIE` tags `TRIE` (AC17). `trie.autocomplete` uses `unordered` or a fixed ordering defined in drill.md. |
| 3 DS-advanced | `playground/drills/ds/{ds_hashmap,ds_unionfind,ds_graph,ds_segtree,ds_fenwick,ds_sparse,ds_lru,ds_lfu}/` | those 8 groups; all `hashmap.*`, `uf.*`, `graph.adj_list…graph.degree`, `segtree.*`, `fenwick.*`, `sparse.*`, `lru.*`, `lfu.*` ids | Only 3 drills for `DS_SPARSE` and `DS_LRU`/`DS_LFU` (put a coverage id in a variation where needed). |
| 4 PAT-arrays | `playground/drills/patterns/{hash,prefix,kadane,cyclic,matrix,fastslow,swfixed,swvar,majority,coordcomp}/` (`twoptr/` is already authored in phase 1: fix only on a validate failure) | `HASH`, `PREFIX`, `KADANE`, `CYCLIC`, `MATRIX`, `TWOPTR` (done), `FASTSLOW`, `SWFIXED`, `SWVAR`, `MAJORITY`, `COORDCOMP`; `misc.boyer_moore`, `misc.coord_compression` | `FASTSLOW` must not duplicate `sll.middle`/`sll.detect_cycle` (§4.5). Use array/number forms (find duplicate, happy number). |
| 5 PAT-stack-bs-ll | `playground/drills/patterns/{stack,monostack,parse,designq,binsearch,bsanswer,bs2d,orderedset,llbasic,llcycle,llmerge}/` | those 11; `misc.bisect_ordered_set` (ORDEREDSET) | §4.5 limits for `DESIGNQ` and `LLBASIC`/`LLCYCLE`/`LLMERGE` apply. |
| 6 PAT-trees-graphs | `playground/drills/patterns/{treedfs,treebfs,treepath,treebuild,bst,trie,graphdfs,graphbfs,topo,unionfind,dijkstra,graphadv,shortpath,scc}/` | those 14; `tree.lca_binary_lifting`, `cycle.directed_colors`, `cycle.undirected_dsu`, `sp.bellman_ford`, `sp.negative_cycle`, `sp.floyd_warshall`, `sp.astar_grid`, `misc.bfs_01`, `graph.scc`, `graph.bipartite`, `mst.kruskal`, `mst.prim`, `graph.bridges`, `graph.articulation`, `graph.euler_hierholzer` | `GRAPHADV` has 6 drills and `SHORTPATH` 4. Topo order, MST edge set, Euler path and A* path use `compare: "custom"` with total checkers (AC26). Pattern `TRIE` drills tag `TRIE` (AC17). |
| 7 PAT-heap-bt-greedy | `playground/drills/patterns/{heap,twoheaps,kway,backtrack,btconstr,greedy,interval,segtree,divconq}/` | those 9; `sweep.events_active_set` (INTERVAL) | Backtracking outputs use `unordered`/`unordered_deep`. Keep `max_size` small enough for `REF_SLOW`. |
| 8 PAT-dp | `playground/drills/patterns/{dp1d,dpknap,dplis,dp2str,dpgrid,dpinterval,dpstate,dppalin,dpbitmask,dptree,dpdigit,mitm}/` | those 12; `dp.tree`, `dp.digit`, `mitm.meet_in_middle` | Pick `max_size` so the optimal DP passes `REF_SLOW` and exponential brute force times out. Bitmask and MITM sizes stay ≤ 20 and ≤ 40. |
| 9 PAT-math-misc | `playground/drills/patterns/{bit,math,numtheory,geom,string,strmatch,sortcustom,rangeprefix,swmono,design,iter,random,sim}/` | those 13; `bitm.*` (BIT, 5 drills), `math.fast_pow_mod`, `math.gcd_lcm`, `math.sieve`, `math.mod_inverse`, `math.ncr_mod_p` (NUMTHEORY, 4), `strm.kmp_prefix`, `strm.rabin_karp`, `strm.z_function` (STRMATCH, 4–5), `sort.merge`, `sort.quick`, `sort.counting`, `sort.radix`, `sort.quickselect` (SORTCUSTOM, 6), `range.diff_1d`, `range.prefix_2d`, `monoq.monotonic_queue`, `rand.reservoir` | Randomized drills: reservoir and RandomizedSet (`DESIGN`, class `rng_param` on the constructor) use `compare: "custom"`. 3-way quicksort and quickselect inject rng with a rng-independent output, so `exact` is fine (`RNG_COMPARE` proves it; AC27). No heap sort in `SORTCUSTOM` (A-4). `DESIGN` excludes LRU/LFU (§4.5). |

Bucket totals: 5 + 5 + 8 + 11 + 11 + 14 + 9 + 12 + 13 = 88 groups. Expected drills ≈ 300–330 in total (bounds 264–528).

---

## Phase 3: Fail-closed validation gate (workflow step `gate-loop`)

Satisfies AC1–AC9, AC23, AC33 (backend), AC34, AC35, plus the server-side parts of AC16, AC28, AC30, AC31. This phase runs serially after every content branch, so it may edit any file to fix failures. Content fixes must still respect each drill's §2–§4 rules, and changes to the original 60 `patterns.json` entries remain forbidden.

- [ ] 17. Rebuild the playground catalog (Planner decision 3):
      - `py -3 -c "import playground.catalog as c;k=c.get_catalog();print(len(k.drills),len(k.warnings));[print(w) for w in k.warnings]"` must report a drill count in 264..528 and 0 warnings.
      - Confirm `data/index.json` still has 393 entries.
      - Fix any warning at its source drill.
      Files: whichever drills the warnings name.
      Verify: the command prints `0` warnings.

- [ ] 18. Run the full validate until clean: `$env:PYTHONDONTWRITEBYTECODE="1"; py -3 -m playground.validate --jobs 8`, saving the output to `$env:TEMP\pg_validate.txt`. Fix every `FAIL` line, re-running with `--only "<group_dir>"` while iterating, then repeat the full run.
      - Re-run any `REF_SLOW` failure alone (`--only <id> --jobs 1`) before lowering `max_size`.
      - A failure in framework code is fixed in the framework, and the fix needs a unit test.
      Done when the final line is exactly `0 failures`, the exit code is 0, every group shows 3–6 drills with ≥ 1 variation, and coverage shows `covered == total`.
      Verify: `py -3 -m playground.validate --jobs 8; $LASTEXITCODE` → last output line `0 failures`, then `0` (AC1, AC2, AC3, AC9).

- [ ] 19. Run the unit tests and the existing-problem regression.
      - `py -3 -m unittest` must pass (AC35).
      - Hash every file under `playground/drills` (via Python with `lp()`), run `py -3 -m bank.generate`, and hash again. The hashes must be identical (AC34).
        - If `bank.generate` itself fails on a pre-existing long-path problem folder, record that in the report as pre-existing. Don't modify `bank/generate.py`; the design leaves it untouched. The hash check still applies.
      - `tests/test_regression_problems.py` covers problems 1, 141 and 146.
      Verify: `py -3 -m unittest` → `OK`, and the drill-tree hash is unchanged.

- [ ] 20. Run the server smoke test. Start `py -3 app.py --port 5057 --no-browser` in the background, then use `Invoke-WebRequest`/`Invoke-RestMethod`:
      - `GET /api/playground/catalog` → 200, with 88 groups and the drill count.
      - `GET /api/playground/drill/twoptr-count-pairs-below-target` → 200 and no reference text (compare against `reference.py` read with the file-read tool) (AC16).
      - `POST .../reference` (JSON) → code, plus progress `reference_revealed: true`.
      - `POST .../submit` with that reference code → `accepted`, `passed == total == samples + 100`, `wall_ms < 5000` (AC23).
      - `POST .../run` with the template starter → not accepted, with one case per sample (AC21).
      - `POST .../submit` with `Content-Type: text/plain` → 403; with `Origin: http://evil.example` → 403; with `Host: evil.example` → 403. The same three on `/api/problem/1/run` → 403 (AC30).
      - `POST /api/problem/1/run` with problem 1's reference → all passed (AC34).
      - Submit `while True: pass` → `timeout` within `timeout_s + 2` s, while a concurrent `GET /api/stats` answers (AC28).
      - Bad level / unknown id / code over 200 KB / 21 cases / seed `"x"` → 400/404 (AC31).
      - `GET /api/stats` → `total == 393` and `playground` non-null (AC33).
      - `GET /vendor/monaco-editor-0.52.2/min/vs/loader.js` → 200 `text/javascript`.
      Stop the server by PID. Restore `data/drill_progress.json` and `data/playground_work/` to their pre-smoke state, deleting them if they didn't exist before.
      Verify: every check above passes. Results are recorded in item 21.

- [ ] 21. Write `<ROOT>\.agents\tasks\technique-playground\validation-report.json` on **every** iteration, with this shape:
      ```json
      {"verdict": "PASS | FAIL", "passed": true, "failures": 0,
       "generated_at": "<iso>",
       "catalog": {"drills": 0, "warnings": []},
       "validate": {"command": "py -3 -m playground.validate --jobs 8", "exit_code": 0, "final_line": "0 failures",
                    "drills_total": 0, "variations_total": 0, "by_track": {}, "by_topic": {}, "groups_out_of_range": [],
                    "coverage": "<covered>/<total>", "duration_s": 0, "fail_lines": []},
       "unittest": {"command": "py -3 -m unittest", "ok": true, "ran": 0},
       "regression": {"problems_1_141_146": "passed", "bank_generate_playground_untouched": true, "index_total": 393, "notes": ""},
       "smoke": {"checks": [{"name": "...", "ok": true, "detail": "..."}]}}
      ```
      `verdict` is `"PASS"` only when validate exits 0 with `0 failures`, the unit tests pass, the regression passes, and every smoke check passes. Otherwise it is `"FAIL"`, with `failures` set to the validate failure count plus any other failed checks. `passed` mirrors the verdict. If the gate step's own prompt names a different field or value for the loop's stop condition, include that too.
      Files: `.agents/tasks/technique-playground/validation-report.json`
      Verify: `py -3 -c "import json;r=json.load(open(r'.agents/tasks/technique-playground/validation-report.json'));print(r['verdict'],r['failures'])"` prints `PASS 0`.

---

## Phase 4: LeetCode-clone UI + picker (workflow step `ui-loop`: implementer, then reviewer last)

Satisfies AC10–AC15, AC18–AC22, AC24 (UI part), AC25, AC33 (dashboard card), AC36 (UI note). It uses the existing page helpers `$`, `esc`, `api`, `md`, `toast` from `static/index.html` (lines 77–101) and its CSS variables. The existing problem page (CodeMirror) stays unchanged.

- [ ] 22. Create `static/playground/editor.js` (`window.PGEditor`, §10.2 and §10.5):
      - `load()`: memoized. It injects the CSS and `loader.js`, sets `require.config` and the `data:` worker `MonacoEnvironment`, loads `vs/editor/editor.main`, then `vs/basic-languages/python/python`, then calls `registerPgPython(py)`. Falls back after a 15 s timeout.
      - The private `pg-python` language with the exact `onEnterRules` and `autoClosingPairs`, and the `pg-dark` theme.
      - `create(el, {value, onRun, onSubmit, onChange})` with the exact options block. It creates one model per level (`setModel`), plus the guarded `addCommand` bindings: Tab via `rules.tab`, Backspace via `handlers.backspace` falling back to `deleteLeft`, Ctrl/Cmd+Enter, Ctrl/Cmd+', Ctrl/Cmd+/, and Ctrl/Cmd+S.
      - The else/elif/except/finally auto-dedent listener, and the `onDidPaste` tab→spaces conversion.
      - `createViewer(el, code)`: read-only, with no `addCommand` calls.
      - Exported `rules`, including `rules.languageId`, and `handlers`.
      - The `<textarea>` fallback, which uses the same `rules` and shows the "Editor failed to load from /vendor" banner.
      Files: `static/playground/editor.js`
      Verify: `node --check static/playground/editor.js` exits 0.

- [ ] 23. Create `static/playground/playground.css`: the `pg-wide` override, the workspace grid `var(--pg-left) 6px 1fr`, the right flex column, splitters with visible focus, tabs, the segmented level radiogroup, console, chips with text and icon, the class-op table, the picker tree with indeterminate checkboxes and mastery bars, and the dashboard card. Use only the existing CSS variables, at AA contrast (NFR-6, FR-5.2).
      Files: `static/playground/playground.css`
      Verify: loads with 200 `text/css` from the 5057 server (checked in item 27).

- [ ] 24. Create `static/playground/playground.js` (`window.PG = {renderPicker, renderDrill, leave, dashboardCard}`):
      - Picker (§10.4):
        - Track → Topic → Group tree with derived parent state and `indeterminate` (AC11).
        - Difficulty, level and company filters ANDed, and the `aria-live` "N drills match" count (AC12).
        - Shuffle, and Start session disabled at 0.
        - Group rows show the mastery bar `passed/total` and a per-level breakdown (AC14). Drill rows show status icon and text.
        - Persists `pg.picker`.
      - Session: `pg.session`, `pos+1 / N`, Prev/Next, level fallback, and `pg.level.<id>` (AC13).
      - Workspace (§10.3):
        - Drill bar with the unsandboxed ⓘ note.
        - Left tabs: Description, Hints (one at a time, `pg.hints.*`), Reference (`confirm()` then POST, viewer + Copy; AC16), Related (with empty state; AC17).
        - Toolbar: level switcher limited to `drill.levels`, and a Reset that asks to confirm and resets the current level only (AC20). Run and Submit are busy-guarded.
        - Splitters: pointer and keyboard, clamped, persisted in `pg.layout` (AC15).
      - Console:
        - Testcase tab: per-param JSON textareas (`ops`/`args` for class drills), +/×, a cap of 20, client-side JSON errors, Restore samples, and `pg.cases.*` (AC22).
        - Result tab: the headline mapping, meta line with seed and Copy, per-case chips with ✓/✗ text, and the detail panel. Class drills show the op table with `op_index` highlighted and "—" for missing rows (AC25).
        - After a failed Submit: "Use as testcase" (disabled when truncated or over 64 KB) and "Resubmit with this seed", which passes `base_seed` and `count` verbatim (AC24).
      - Autosave: a 300 ms localStorage debounce, plus server saves on level switch, Prev/Next, Ctrl+S, `visibilitychange` and 5 s idle. On open, the newer of the local and server copies wins. `PG.leave()` follows the flush → keepalive save → dispose order (FR-6.6, AC20).
      - The workspace keydown listener in the bubble phase on `.pg-workspace` (§10.5).
      - `dashboardCard(null)` returns `''`.
      Files: `static/playground/playground.js`
      Verify: `node --check static/playground/playground.js` exits 0.

- [ ] 25. Make the minimal `static/index.html` edits (§10.1):
      - The CSS `<link>` in `<head>`, and the `editor.js` + `playground.js` scripts after the main inline `<script>`.
      - Nav entry `<a href="#/playground" data-nav="playground">Playground</a>` after Patterns.
      - The first lines of `route()`: remove `pg-wide` and call `PG.leave()`. Add the `playground` and `drill` branches before `await loadAll()`, and mark the Playground nav active for `drill`.
      - `${window.PG ? PG.dashboardCard(s.playground) : ''}` after the 30-day card in `renderDashboard()`.
      The four existing nav entries stay as they are (AC10).
      Files: `static/index.html`
      Verify: the headless Edge dump of `http://127.0.0.1:5057/#/dashboard` contains `data-nav="playground"` and the playground card (item 27).

- [ ] 26. Create `static/playground/selftest.html` (§10.6). It runs every AC19 behaviour programmatically:
      - Enter after `def f(x):` → column 4; Enter keeps indentation; Enter after `        return x` → column 4; Enter after `x = f()  # note:` → column 0.
      - Tab at column 0, at column 2 (→ 6), and on a 3-line selection; Shift+Tab.
      - Three Backspace layers, with SKIP for synthetic keys that aren't processed; auto-close and overtype; Ctrl+/; Ctrl+Enter / Ctrl+'; no `\t` in the value.
      - The `pg-python` race guard after 100 ms, and the two-editor isolation checks.
      It renders a list plus `<div id="pg-selftest-summary" data-pass="P" data-fail="F" data-skip="S" data-done="1">`. Then add the matching manual editor checklist to `README.md` (NFR-7), and confirm the README states Monaco `0.52.2` (AC18).
      Files: `static/playground/selftest.html`, `README.md`
      Verify: item 27.

- [ ] 27. Run the UI verification, with the server on 5057 in the background. `$edge = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"` and a throwaway profile `--user-data-dir=$env:TEMP\pg_edge`.
      - `& $edge --headless=new --disable-gpu --no-first-run --user-data-dir=$env:TEMP\pg_edge --virtual-time-budget=30000 --dump-dom http://127.0.0.1:5057/playground/selftest.html` → the summary has `data-done="1"` and `data-fail="0"` (AC19). SKIP rows are allowed and must be listed for the reviewer.
      - The same dump for `http://127.0.0.1:5057/#/playground` → the picker tree has 2 tracks and 88 group rows, plus the match count element (AC10–AC12).
      - The same dump for `http://127.0.0.1:5057/#/drill/twoptr-count-pairs-below-target` → `.pg-workspace` with the four left tabs, the level radiogroup with 3 levels, Run/Submit, a Monaco `.monaco-editor` (not the fallback banner), the Testcase/Result tabs, and the unsandboxed note (AC15, AC18, AC36).
      - The same dump for `#/dashboard`, `#/problems`, `#/companies` and `#/patterns`, which must render (AC10, AC33, AC34 views).
      - Offline check: the vendored editor is served from `/vendor` only. `editor.js` contains no `http(s)://` URL other than `location.origin` usage (AC18).
      - `py -3 -m unittest` still passes.
      Stop the server by PID, then delete `$env:TEMP\pg_edge` and any smoke-created progress or work files.
      Verify: all dumps meet the conditions above.

- [ ] 28. Reviewer (last step of the loop). Review the whole UI diff against §10 and AC10–AC25 and AC33/AC36, plus the evidence from item 27. Write `<ROOT>\.agents\tasks\technique-playground\ui-review.json` on every iteration as `{"verdict": "APPROVED" | "CHANGES_REQUESTED", "findings": [{"severity": "HIGH|MED|NIT", "file": "...", "issue": "...", "fix": "..."}], "evidence": {...}}`. Verdict `APPROVED` requires no HIGH or MED findings and `data-fail="0"`. The loop stops when `verdict == "APPROVED"`.
      Files: `.agents/tasks/technique-playground/ui-review.json`
      Verify: the file parses and carries `verdict`.

---

## Acceptance-criteria map

| AC | Phase / item |
|---|---|
| AC1–AC3, AC9 | 13 (mechanics), Phase 2 (content), 18 (gate) |
| AC4–AC7 | 13 + `test_pg_validate`, 18 |
| AC8 | 4, 13 (`NEW_PATTERN`), 18 |
| AC10–AC15 | 24, 25, 27, 28 |
| AC16 | 12 (API test), 20 (smoke), 24 (UI) |
| AC17 | 12 (`related`), Phase 2 (TRIE tags), 24 |
| AC18 | 14, 22, 26, 27 |
| AC19 | 22, 26, 27 |
| AC20 | 24 |
| AC21–AC22 | 9, 13 (`STARTER_PASSES_SAMPLES`), 20, 24 |
| AC23 | 9, 13 (`REF_SLOW`), 18, 20 |
| AC24 | 9 (`test_pg_driver`), 24 |
| AC25–AC27 | 9, Phase 2 (buckets 6/9), 18, 24 |
| AC28–AC31 | 9, 12, 20 |
| AC32 | 10, 12 |
| AC33 | 12, 20, 24, 25 |
| AC34 | 2, 19, 20, 27 |
| AC35 | every phase; 19 |
| AC36 | 12 (bind 127.0.0.1 unchanged), 16, 24 (UI note), 26 |
