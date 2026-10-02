"""Windows extended-length path helper.

This repo can live under a deep directory (the workspace root alone may be > 200 chars) on machines where
`LongPathsEnabled = 0`, so any path over 260 chars fails with plain Win32 paths.  Prefixing an absolute path
with `\\\\?\\` (or `\\\\?\\UNC\\` for network shares) lifts that limit for open/scandir/makedirs/rmtree/import.

    lp(p)        -> absolute Path with the prefix on Windows; plain Path elsewhere (identity)
    strip_lp(p)  -> display form: prefix removed, repo-relative when under the repo root
    clean_text(s)-> same, applied to every occurrence inside free text (tracebacks, messages)
"""
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

_PREFIX = "\\\\?\\"
_UNC_PREFIX = "\\\\?\\UNC\\"


def _windows() -> bool:
    return os.name == "nt"


def lp(p) -> Path:
    """Absolute path with the Windows extended-length prefix (\\\\?\\ or \\\\?\\UNC\\); identity on non-Windows."""
    if not _windows():
        return p if isinstance(p, Path) else Path(p)
    s = os.fspath(p)
    if s.startswith(_PREFIX):
        return Path(s)
    s = os.path.abspath(s)          # normalises '/', '.', '..' before the prefix disables that
    if s.startswith("\\\\"):        # UNC share \\server\share\...
        return Path(_UNC_PREFIX + s[2:])
    return Path(_PREFIX + s)


def _unprefix(s: str) -> str:
    if s.startswith(_UNC_PREFIX):
        return "\\\\" + s[len(_UNC_PREFIX):]
    if s.startswith(_PREFIX):
        return s[len(_PREFIX):]
    return s


def strip_lp(p) -> str:
    """Path for display: no extended-length prefix, relative to the repo root when inside it."""
    s = _unprefix(os.fspath(p))
    root = str(ROOT)
    if s.lower().startswith(root.lower() + os.sep):
        s = s[len(root) + 1:]
    elif s.lower() == root.lower():
        s = "."
    return s


_ROOT_RX = re.compile(r"(?:\\\\\?\\)?" + re.escape(str(ROOT)) + r"[\\/]", re.IGNORECASE)


def clean_text(text: str) -> str:
    """Replace every '<\\\\?\\><ROOT>\\' occurrence in free text with '' (repo-relative paths)."""
    if not text:
        return text
    return _ROOT_RX.sub("", text)
