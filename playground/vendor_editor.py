"""One-time dev tool: download, verify and extract Monaco Editor into static/vendor (design §10.2).

    py -3 -m playground.vendor_editor

Needs network once; the vendored files are committed and the app never touches the network at runtime.
"""
import base64
import fnmatch
import hashlib
import json
import os
import shutil
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

from core.paths import lp

ROOT = Path(__file__).resolve().parent.parent
VERSION = "0.52.2"
URL = f"https://registry.npmjs.org/monaco-editor/-/monaco-editor-{VERSION}.tgz"
INTEGRITY = "sha512-GEQWEZmfkOGLdd3XK8ryrfWz3AIP8YymVXiPHEdewrUq7mh0qrKrfHLNCXcbB6sTnMLnOZ3ztSiKcciFUkIJwQ=="
SHA256_TGZ = "C280CDCF0B0C13D1A2BF01AF958D4387ED06D7F6C918401D00C4ADCAE1BC72B6"
VENDOR = ROOT / "static" / "vendor"
DEST = VENDOR / f"monaco-editor-{VERSION}"
EXCLUDED = ["min/vs/language/**", "min/vs/nls.messages.*.js"]


def _keep(rel: str) -> bool:
    if rel in ("LICENSE", "ThirdPartyNotices.txt"):
        return True
    if not rel.startswith("min/vs/"):
        return False
    if rel.startswith("min/vs/language/"):
        return False
    if fnmatch.fnmatchcase(rel, "min/vs/nls.messages.*.js"):
        return False
    return True


def _safe_rel(name: str):
    """'package/<rel>' -> rel, or None for anything absolute, escaping, or outside package/."""
    if name.startswith("/") or "\\" in name or ":" in name:
        return None
    parts = name.split("/")
    if not parts or parts[0] != "package" or any(p in ("", ".", "..") for p in parts[1:]):
        return None
    return "/".join(parts[1:])


def download(path):
    with urllib.request.urlopen(URL, timeout=120) as r, open(path, "wb") as fh:
        shutil.copyfileobj(r, fh)


def verify(path):
    data = open(path, "rb").read()
    got = "sha512-" + base64.b64encode(hashlib.sha512(data).digest()).decode()
    sha256 = hashlib.sha256(data).hexdigest().upper()
    return got == INTEGRITY, sha256, len(data)


def extract(path):
    if lp(DEST).exists():
        shutil.rmtree(lp(DEST))
    n = 0
    with tarfile.open(path, "r:gz") as tf:
        for m in tf.getmembers():
            if not m.isfile():
                continue
            rel = _safe_rel(m.name)
            if rel is None or not _keep(rel):
                continue
            out = lp(DEST / Path(*rel.split("/")))
            os.makedirs(out.parent, exist_ok=True)
            src = tf.extractfile(m)
            with open(out, "wb") as fh:
                shutil.copyfileobj(src, fh)
            n += 1
    return n


def main():
    tmp = tempfile.mkdtemp(prefix="pg_vendor_")
    tgz = os.path.join(tmp, f"monaco-editor-{VERSION}.tgz")
    try:
        last = None
        for attempt in (1, 2):
            try:
                download(tgz)
                break
            except OSError as e:
                last = e
                print(f"download attempt {attempt} failed: {e}", file=sys.stderr)
        else:
            print(f"could not download {URL}: {last}", file=sys.stderr)
            return 1
        ok, sha256, size = verify(tgz)
        if not ok:
            os.remove(tgz)
            print("integrity mismatch: download deleted", file=sys.stderr)
            return 1
        if sha256 != SHA256_TGZ:
            print(f"warning: tgz sha256 {sha256} differs from the recorded {SHA256_TGZ}", file=sys.stderr)
        n = extract(tgz)
        versions = {"monaco-editor": {
            "version": VERSION, "path": f"/vendor/monaco-editor-{VERSION}/min/vs", "source": URL,
            "integrity": INTEGRITY, "sha256_tgz": sha256, "license": "MIT", "excluded": EXCLUDED}}
        os.makedirs(lp(VENDOR), exist_ok=True)
        lp(VENDOR / "VERSIONS.json").write_text(json.dumps(versions, indent=1) + "\n", encoding="utf-8")
        print(f"vendored monaco-editor {VERSION}: {n} files ({size} byte tgz, integrity OK) -> static/vendor/")
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
