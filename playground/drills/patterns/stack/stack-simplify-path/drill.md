# Simplify a Unix path

**Medium** · Stack (matching / simulation) — a stack of directory names; '..' pops

## Goal
Turn an absolute Unix-style path into its canonical form.
Practise using a stack for path segments: push names, pop on `..`, ignore `.` and empty segments.

## Contract
`simplify_path(path: str) -> str`

- `path` starts with `/` and contains letters, digits, `_`, `.` and `/`.
- `.` is the current directory, `..` the parent, and repeated slashes count as one.
- Any other segment, including `...`, is a directory name.
- The result starts with a single `/`, has no trailing `/` (unless it is the root) and no `.`/`..` segments.

## Edge cases
- `"/"` and paths that collapse to nothing return `"/"`.
- `..` at the root stays at the root.
- Trailing slashes and runs of slashes are dropped.
- `...` and names that contain dots are ordinary names.

## Examples
`path = "/home//foo/"` → `"/home/foo"`.

`path = "/a/./b/../../c/"` → `"/c"`: `b` and `a` are popped by the two `..`.

## Constraints
- `1 <= len(path) <= 40000`, at most 5000 segments
- `path[0] == "/"`

## Target complexity
Time O(n), space O(n).
