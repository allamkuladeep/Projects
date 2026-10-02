# Technique Playground browser UI: picker, LeetCode-style workspace, vendored Monaco editor (pass 2)

This pass re-reviews the Playground UI after the fixes for the four findings from pass 1. It covers the "Playground" nav entry and the Track → Topic → Group picker with its filters and Start-session gating, the split-pane drill workspace, and Monaco 0.52.2 vendored under `static/vendor/` with custom Python indentation and shortcut actions in `static/playground/editor.js`. All four pass-1 findings are fixed in code, and each fix has its own regression check in `ui-verify.json` (88/88 Playwright checks, external requests blocked, no console errors, in-browser selftest included). Eleven screenshots in the task directory show the dark LeetCode-style picker and workspace.

Watch for: nothing blocking. Two minor nits: opening a drill inside a session overwrites that drill's standalone level preference (confirmed), and a raw string ending in a backslash defeats Enter-after-colon (confirmed).

**Verdict**: APPROVED

## High-level view

The `else:`/`elif` auto-dedent now treats a matching opener at the keyword's own indent as a match and leaves the keyword where it is. A correctly placed `else:` after `if …: return` inside a loop stays attached to its `if` and no longer becomes for/else. The over-indented case still dedents to the `if`. The colon-detection regex now skips over complete `'…'`/`"…"` literals, so `if ch == '#':` indents. It still reads a literal like `r'\'` as unterminated, though, so a colon line containing one gets no indent.

A level switch inside a session is now saved as a per-drill override in `session.levels`. Other drills in the queue keep the session's level, and the override survives Prev/Next and a reload. The picker dropped the `role="tree"` markup and the redundant `aria-checked`. It now uses nested lists with native checkboxes, `indeterminate`, and `aria-expanded` on the expand/collapse buttons. The workspace tabs and splitters handle arrow keys.

<details>
<summary>Issues (2)</summary>

1. **Session level overwrites standalone level preference (non-blocking)**: `renderDrill` always writes `pg.level.<id>` with the level it resolved, so opening a drill in a session records the session's level as that drill's standalone preference. Write `pg.level.<id>` only when there is no active session (`switchLevel` already persists explicit switches).
2. **Raw string ending in a backslash defeats Enter-after-colon (non-blocking)**: `INDENT_RE` treats `\'` as an escape even in `r'…'` literals, so a line such as `if c == r'\':` gets no +4 indent. Handle an `r`/`R` prefix in the literal alternatives, or accept this as a documented edge case.

</details>

<details><summary>Details</summary>

### Session level leaking into the standalone preference

`renderDrill` resolves the level as `session.levels[id]`, then `session.level`, and outside a session uses `pg.level.<id>`. It then writes the resolved level back to `pg.level.<id>` unconditionally (around line 300 of `playground.js`). A drill last used at Skeleton on its own, then visited in a Template session, reopens at Template from its URL afterwards (**confirmed**). Each level's code is stored separately, so the user loses no work, only the remembered view.

</details>

<details>
<summary>File map</summary>

- `static/index.html`: Playground nav link after the four existing entries, `#/playground` and `#/drill/<id>` routes, `PG.leave()` on route change, playground CSS/JS includes.
- `static/playground/playground.js`: picker tree and filters, session queue with per-drill level overrides, split-pane workspace and splitters, left tabs, Testcase/Result console, reference reveal, autosave, dashboard card.
- `static/playground/editor.js`: vendored Monaco loader, `pg-python` language config, Tab/Backspace/Run/Submit/Save/Comment actions scoped by `addAction`, string-aware `INDENT_RE`, fixed `dedentTarget`, textarea fallback, read-only viewer.
- `static/playground/playground.css`: dark workspace and picker styling, focus outlines.
- `static/playground/selftest.html`: in-browser editor checks, including the new else/elif and `#`-in-string cases.
- `static/vendor/VERSIONS.json`, `static/vendor/monaco-editor-0.52.2/`: pinned Monaco with integrity hash.
- Evidence: `ui-verify.json` (88/88), `ui_verify.py`, `ui-01…ui-11*.png`.

The project isn't a git repository, so the files above were reviewed directly instead of through a diff.

</details>
