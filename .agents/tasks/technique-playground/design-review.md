# Design Review: Technique Playground (revision 4 review)

Reviewed: `design.md` (revision 3, with both "Review Responses" tables) against `requirements.md`, and against the current source (`app.py`, `core/runner.py`, `core/harness.py`, `core/structures.py`, `core/progress.py`, `static/index.html`, `data/patterns.json`, `data/index.json`) and the Monaco 0.52.2 tarball.
Severity scale: HIGH / MEDIUM / NIT (NIT = LOW). Verdict rule: any HIGH or MEDIUM means CHANGES_REQUESTED.

**Verdict: CHANGES_REQUESTED** (1 HIGH, 4 MEDIUM, 7 NIT)

All 18 revision-3 findings are resolved in the text. The parallel-branch contract is solid:
- The buckets are disjoint by directory (checked by script).
- The schema is exhaustive.
- The layout and id-prefix rule are unambiguous.
- The Track A and Track B enumerations are complete.

The new HIGH is a JavaScript number-precision bug that breaks seed reproduction from the UI (AC24). The four MEDIUMs are one schema contradiction, one error-mapping conflict with the existing handler, and two acceptance criteria that the validation gate doesn't enforce.

---

## Findings

### 1. HIGH: 63-bit seeds lose precision in the browser, so "Resubmit with this seed" can't reproduce (§5.3 `new_base_seed`, §5.6 `base_seed`/case `seed`, §10.3 "Resubmit with this seed" / seed Copy button)

`new_base_seed()` returns `secrets.randbits(63)`, and `derive_seed` returns 63-bit values. Both are sent as JSON numbers. The UI reads them with `fetch(...).json()` (`api()` in `index.html`), so they become IEEE doubles, which are exact only up to 2^53. On this machine, `secrets.randbits(63)` gave `6097027597968738229`, and `int(float(s)) == s` is `False`.

The UI's "Resubmit with this seed" then sends `JSON.stringify(roundedDouble)`. That is a *different* integer, which Python parses exactly, so it produces different cases. AC24 ("Resubmitting with that base seed fails on the same case with the same input") fails for about 99.9% of submits. The seed shown by the Copy button is wrong in the same way, and per-case seeds are displayed wrong.

Fix (keeps the FR-10.2 API range intact):
```python
# playground/seeding.py
MAX_SEED = 2**63 - 1            # accepted from the API (FR-10.2)
JS_SAFE = 2**53 - 1             # every seed the server *emits* fits a JS number exactly
def new_base_seed() -> int: return secrets.randbits(53)
def derive_seed(base: int, tag) -> int:
    h = hashlib.sha256(f"pg:{base}:{tag}".encode()).digest()
    return int.from_bytes(h[:8], "big") & JS_SAFE
```
Then:
- State in §5.6 that `base_seed` and case `seed` are always ≤ 2^53−1.
- A user-supplied seed above 2^53−1 is still accepted, and it is echoed back in `base_seed` as a **string** (`"base_seed": "9007199254740993"`). The UI must resend it verbatim, and the API also accepts a decimal string matching `^\d{1,19}$` within 0..2^63−1. Alternatively, restrict the API to 0..2^53−1 and note the deviation from FR-10.2. Pick one.
- Add a `test_pg_seeding` assertion that 1,000 `new_base_seed()`/`derive_seed()` values are all ≤ 2^53−1.
- Update the `derive_seed` golden values.

### 2. MEDIUM: class drills can't take an injected rng, but §4.5 plans one (§3.2 `rng_param` row "class: must be absent", §3.2.1 class rules, §4.5 `DESIGN` row "RandomizedSet (rng param + custom checker)")

The schema forbids `rng_param` on class contracts. Yet §4.5 directs bucket 9's `DESIGN` group to author RandomizedSet "with rng param", and RandomizedSet is inherently a class/op-sequence drill (`insert`/`remove`/`getRandom`). The bucket-9 author has to pick between violating the schema and silently inventing a convention. Two ways this could go:
- A constructor-seed convention: deterministic, but unspecified, so `drill.md`/gen/checker would diverge across authors.
- Global `random`: the verdict stays stable only if the checker checks membership.

FR-7.6 needs this pinned down.

Fix (a choice that keeps the driver small): allow `rng_param` on class contracts, injected into the constructor only.
- §3.2 row `rng_param`: "function: optional; class: optional. Injected as a keyword arg to the **constructor**, never to methods."
- §3.2.1 class rules: drop `rng_param` from the must-be-absent list. Add `rng_param != entry` and `rng_param ∉ methods`.
- §5.4 class step 2: `obj = cls(*conv(args[0]), **({rng_param: random.Random(rng_seed)} if rng_param else {}))`. Use the same `rng_seed` derivation as §5.3, with separate `Random` objects for the reference and the user.
- §2.1: "Class drills with `rng_param` take it as the last constructor parameter and store it."
- §4.5 `DESIGN`: "RandomizedSet: class drill with `rng_param`, `compare: custom` (the checker replays ops to know set membership)."
- Add a `test_pg_schema` case and a `test_pg_driver` case (10 identical verdicts).

### 3. MEDIUM: a missing catalog maps to 404, not the 500 that §11 and §12 assert; a missing `playground/drills/` is undefined (§11 row "groups.json missing or invalid", §12 `test_pg_api`, §8 signature via `os.scandir`)

`app.Handler._dispatch` (read in source) has `except FileNotFoundError as e: return self._send(404, {"error": str(e)})` before the generic 500 handler. When `GROUPS_FILE` is missing, opening it raises `FileNotFoundError`, and that exception propagates through `api_catalog`: the §7.1 decorator converts only `ApiError`. The response is **404**. §11 promises 500, and §12 asserts "`/api/playground/catalog` → 500 JSON", so the specified test fails against the specified code.

Separately, the infra branch "writes nothing under `playground/drills/`". So until content lands, the directory doesn't exist. `os.scandir(lp(DRILLS_ROOT))` for the §8 signature then raises `FileNotFoundError`, and every playground route returns 404 while the startup banner prints "catalog unavailable". The intended behaviour (an empty catalog or an error) isn't stated.

Fix:
- In `playground/api.py`, the decorator becomes:
  ```python
  def handler(fn):
      def wrap(*a, **k):
          try:
              return fn(*a, **k)
          except ApiError as e:
              return {"error": e.message}, e.status
          except CatalogError as e:          # raised by catalog.get_catalog() for any groups.json/patterns.json load failure
              return {"error": f"playground catalog unavailable: {e}"}, 500
      return wrap
  ```
- `catalog.get_catalog()` wraps `OSError`/`ValueError` from reading or validating `groups.json`/`patterns.json` in `CatalogError` (`from e`).
- A missing `DRILLS_ROOT` is **not** an error. The catalog has 0 drills plus the warning `"playground/drills/ not found"`, and the signature treats it as `(0, mtime(groups.json, patterns.json))`.
- §11's row then holds as written. Add a §12 test: with `DRILLS_ROOT` patched to a missing dir, the catalog returns 200 with `drills: []`.

### 4. MEDIUM: the validation gate doesn't enforce the Submit time budget (AC23, NFR-4) (§2.1 "Performance budget", §9 `REF_FAIL` timeout `2 × timeout_s`)

§2.1's budget ("the reference must finish samples + 200 random cases in ≤ 2 s total") is a content convention. Validate only fails a reference that exceeds `2 × timeout_s` (20 s by default) at count 200, where the reference runs twice. A reference that takes 14 s in validate therefore passes the gate. The user's 100-case Submit of that same reference takes about 7 s, which violates AC23 ("accepted … in ≤ 5 s") and NFR-4. A correct but constant-factor-slower user solution then times out. Nine parallel content branches will each be tuning `max_size` by hand, so this needs a mechanical check.

Fix: add `REF_SLOW` to §9 phase 2. After `REF_FAIL` passes, fail if the reference-as-user run's `runtime_ms` (the user-phase sum, which `--jobs` contention distorts less than `wall_ms`) exceeds `2000` at `--count 200`. That means about 1 s per 100 cases for each of the reference and user phases, so a 100-case Submit takes about 2–2.5 s, inside the 5 s AC with headroom for a slower machine. The reason text is `REF_SLOW: reference user-phase <ms> ms for <count> cases (budget 2000 ms); lower max_size`. Also make §2.1 say "validate enforces this (`REF_SLOW`)". Scale the threshold linearly when `--count` differs: `2000 * count / 200`.

### 5. MEDIUM: AC21 (Run on an unmodified Template starter is non-accepted) isn't guaranteed by validate (§9 phase 2 starter checks, AC21, §2.1 starter rules)

Validate checks only that the starter fails a **Submit** (samples + 200 random). AC21 is about **Run**, which executes only the samples. A drill can pass Validate yet show "Accepted" on Run with the untouched starter. Examples:
- An `output_from: "arg:nums"` in-place drill whose samples are all already in the target state (`[]`, or a sorted array).
- A `node_index` drill whose samples all expect `-1` (the starter returns `None`, which maps to `-1`).
- A class drill whose sample ops all return `None`.

Fix: add a samples-only Run of the main `starter.py` in phase 2: `run_drill(..., mode="run", cases=None)`. A status of `accepted` fails with `STARTER_PASSES_SAMPLES` ("unmodified starter passes all samples on Run; add a sample it fails"). Apply the same check to `variation/starter.py`, since the AC applies to every level a user can open. This adds about 430 short subprocesses, about 1 min across 8 workers; add that to the §9 runtime estimate. Add a mutated-fixture case to `test_pg_validate`.

### 6. NIT: user code inherits the server's stdin (§5.1 `run_subprocess`)

`subprocess.run` is called without `stdin=`, so a user's `input()` (common in pasted competitive-programming code) blocks on the server console until TLE, and can consume a line typed into the server window. Fix: add `stdin=subprocess.DEVNULL` to `run_subprocess`. `input()` then raises `EOFError`, which gives `runtime_error` with a clear traceback. The harness never reads stdin, so this has no effect on `run_tests`.

### 7. NIT: `rng_param` with a non-custom compare forces users to copy the reference's exact rng consumption (§3.2 `rng_param`, §5.3)

With `compare: "exact"`, a shuffle- or sample-producing drill only passes if the user calls `rng` in exactly the reference's order. That isn't a fair technique check. Fix (a content rule in §2.1, plus a validate check): "If `rng_param` is set, either the output must be rng-independent (for example randomized quickselect returns the k-th value) or `compare` must be `custom`." To enforce it, add a validate check `RNG_COMPARE`: when `rng_param` is set and compare ≠ custom, rerun the reference on the samples with a different rng seed, and fail if any output changes.

### 8. NIT: the class-drill op cap isn't schema-enforced (§2.1 "class drills cap at ≤ 2,000 ops per case", §3.2 `max_size` 1..200000, §7.3 custom case `len(ops) <= 2000`)

Fix: in §3.2.1 class rules, add "`max_size <= 2000`, and `gen` must emit `len(ops) <= 2000`". Make `GEN_JSON` check `len(ops) <= 2000` so generated cases stay within what a user can paste back as a custom testcase.

### 9. NIT: request-handling details left open (§7.2, §7.3, §11)

- `seed`/`count`/`elapsed_s` are listed in §7.3 without saying which endpoints accept them. State: "`seed`, `count`, and `elapsed_s` are read only by submit; on other endpoints they are ignored (not validated)." Or reject them with 400; pick one.
- Run/submit "save code to the work dir": specify that it happens **after** §7.3 validation and **before** execution, and that a save `OSError` is logged to stderr and does not fail the run/submit (the result gets `"save_error": "<msg>"`).
- Reference reveal: a progress-write `OSError` returns 200 with `"progress": null, "progress_error": "<msg>"`, the same as the submit row in §11, and the code is still returned.

### 10. NIT: the drill-count estimate is inconsistent (Overview "about 300–400 drills" vs §4.4 "about 300–330")

Fix: use one figure. 88 groups at a 3–6 minimum gives 264–528 bounds and about 300–330 expected; say "≈ 300–330 (bounds 264–528)" in both places.

### 11. NIT: `load_drills()` doesn't handle a wrong-shape file (§6)

"Never raises (missing/corrupt → `{}`)" covers `JSONDecodeError`. A valid JSON file of the wrong shape (a list, or `drills` not a dict) would raise in callers. Fix: `_read_file` returns `{"version": 1, "drills": {}}` unless `type(d) is dict and type(d.get("drills")) is dict`, and it logs the stderr warning once.

### 12. NIT: two content rules aren't enforced by validate (§2.1 "`starter.py` … Contains no `TODO`"; Monaco `addCommand` with two editors)

- Add a `STARTER_TODO` code: `\bTODO\b` in `starter.py` or `variation/starter.py` fails. This keeps Template distinct from Skeleton, as §2.1 intends.
- Monaco: the reference viewer is a second editor instance. Commands bound with `editor.addCommand` are known to be dispatched through the shared standalone keybinding service. Create the viewer with plain `monaco.editor.create(el, {readOnly: true, ...})` and no `addCommand` calls. Add a selftest row: after creating a read-only viewer, Ctrl+Enter in the main editor still calls `onRun` exactly once, and Tab in the viewer does nothing.

---

## Verified Assumptions

- **Monaco 0.52.2 pin:**
  - npm registry metadata: `dist.integrity` = `sha512-GEQWEZmf…IJwQ==`, `shasum` = `53c75a6f…2205`, license MIT.
  - Downloaded tgz SHA-256 = `C280CDCF…72B6`, matching §10.2 and `VERSIONS.json`.
- **Monaco nls exclusion is safe:** `min/vs/nls.messages.*.js` holds only `de, es, fr, it, ja, ko, ru, zh-cn, zh-tw`. `editor.main.js`'s `vs/nls.messages-loader` requests a locale file only when `require.config({'vs/nls': {availableLanguages: {'*': …}}})` is set. The design doesn't set it, so English loads with no request.
- **`editor.main.js` reassigns the global `define` (with `define.amd = true`):** CodeMirror loads earlier in `<head>`, so it isn't affected (§10.1).
- **Long paths:**
  - `problems/0141_…/tests.json` is 260 chars. `os.path.exists` is `False` plain and `True` with the `\\?\` prefix.
  - `app.has_tests(141)` is currently `False`, and `with_tests` is currently 48, so the §1.1 side effect is real.
  - Problems 1, 141, and 146 all have `tests.json` and `reference.py`; 146 is `kind: class`.
- **Patterns:**
  - `data/patterns.json` has 60 ids.
  - `ORIG_SHA256 = 7fcee77d…0c09` reproduces with the §9 canonical form.
  - Every topic used by the 10 new ids (`Arrays & Hashing`, `Binary Search`, `Graphs`, `Dynamic Programming`, `Advanced`, `Bit Manipulation & Math`) already exists.
  - `TWOPTR`'s topic is exactly `Two Pointers & Sliding Window`, matching the §3.4 example.
- **Groups and buckets:** the §4.4 lists hold 70 unique ids, equal to the 60 existing plus the 10 new. The 88 group dirs (18 Track A + 70 Track B) are unique lower-cased. No group slug is a `-`-prefix of another, so the `<group_slug>-` id rule can't collide across groups.
- **Coverage:** every FR-2 operation and every FR-3.2/3.3 technique maps to a coverage id with an owner. Manacher is optional, and heap sort is covered by `heap.heapsort`.
- **Harness reuse:**
  - `core.harness.compare(got, exp, mode, tol)` and `_norm` exist as used.
  - `compare` is total: float modes catch exceptions, and `_norm` sorts sets with `key=repr`.
  - `run_class`'s `conv` converts single-key dicts whose key is in `CONVERT_IN`.
  - `CONVERT_OUT` has no `cycle_list`.
  - `to_tree_list` has no visited set, and `to_list` truncates at 10,000, so the safe converters are justified.
  - `graph_to_adj` keeps `seen`.
- **Runner and progress:** `core.runner.run_tests` uses `subprocess.run(..., text=True)` with no encoding, so the extraction is needed. `core.progress` has `_lock`, `_now`, and a 50-entry history cap. `load()` swallows only `JSONDecodeError`.
- **`app.py`:**
  - The `Content-Length` parse is unguarded.
  - POST bodies are parsed regardless of `Content-Type`.
  - Unmatched GETs fall to `_static`, which returns `text/plain`.
  - `FileNotFoundError` → 404 (finding 3).
  - `api_stats` activity reads `h["at"]` and `h["ok"]`, which the drill history entries provide.
- **Front end:**
  - `api()` sends `Content-Type: application/json` same-origin.
  - `$`, `esc`, `api`, `md`, and `toast` are top-level in a classic script.
  - `route()` splits `#/<view>/<arg>` and `await`s `loadAll()` before non-problem views, so the design's early returns for `playground`/`drill` fit.
- **AC17:** `data/index.json` has 393 entries with `pattern_code`, `tier`, `score`, `title`, and `difficulty`. Four have `pattern_code == "TRIE"`, and every `pattern_code` is a `patterns.json` id.

## Unverified / Wrong Assumptions

- **Wrong:** seeds in 0..2^63−1 round-trip through the browser. They don't above 2^53 (finding 1).
- **Wrong:** "`/api/playground/*` → 500 when `groups.json` is missing". The existing handler returns 404 for `FileNotFoundError` (finding 3).
- **Contradictory:** §4.5 "RandomizedSet (rng param …)" vs §3.2 "class: must be absent" (finding 2).
- **Unenforced:** the §2.1 performance budget (finding 4), and "starter fails on Run" for AC21 (finding 5).
- **Unverified (browser):**
  - The `data:` worker bootstrap and `onDidPaste` tab conversion.
  - Synthetic `KeyboardEvent` handling.
  - Whether `addCommand` bindings are isolated per editor instance (finding 12).
  - `keepalive` fetch completing after hash navigation.
  
  These are documented APIs. The selftest page and README checklist are the right verification, but I didn't run them.
- **Unverified:** `threading.stack_size(128 MiB)` on Python 3.9; the A-8 fallback covers it.
