"""Regenerate the problems/ folders from data/index.json + the bank files.

    python -m bank.generate            # safe: never overwrites my_solution.py or your own edits to tests

Each problem folder:
    NNNN_slug/
      meta.json      id, title, pattern, companies, entry, kind, arg_types, hints, wrapper...
      problem.md     statement (for stubs: pattern notes + link; write your own statement here)
      tests.json     list of {input, output, compare?, hidden?}   (stubs: absent until you add it)
      solution.py    the starter template you edit in the UI
      reference.py   a reference solution (fully-authored problems only)
      my_solution.py your saved work (created by the UI)
"""
import importlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / "problems"
INDEX = json.loads((ROOT / "data" / "index.json").read_text(encoding="utf-8"))

HEADER = "from typing import List, Optional\nfrom core.structures import ListNode, TreeNode, Node\n\n"
CLASS_TEMPLATE = HEADER + "class Solution:\n    def {entry}(self, {params}) -> {ret}:\n        pass\n"
STUB_TEMPLATE = HEADER + "class Solution:\n    # TODO: write the method signature for this problem, e.g.\n    # def {entry}(self, nums: List[int]) -> int:\n    def solve(self, *args):\n        pass\n"


def camel(title):
    words = re.sub(r"[^A-Za-z0-9 ]", " ", title).split()
    return words[0].lower() + "".join(w.capitalize() for w in words[1:]) if words else "solve"


def load_bank():
    bank = {}
    for f in sorted((ROOT / "bank").glob("bank_*.py")):
        mod = importlib.import_module(f"bank.{f.stem}")
        for p in mod.P:
            if p["id"] in bank:
                raise SystemExit(f"duplicate bank entry {p['id']}")
            bank[p["id"]] = p
    return bank


def write_if_changed(path: Path, text: str):
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return
    path.write_text(text, encoding="utf-8")


def main():
    bank = load_bank()
    PROBLEMS.mkdir(exist_ok=True)
    n_full = 0
    for p in INDEX:
        pid = p["id"]
        pdir = PROBLEMS / f"{pid:04d}_{p['slug']}"
        pdir.mkdir(exist_ok=True)
        b = bank.get(pid)
        meta = {k: p[k] for k in ("id", "title", "difficulty", "url", "topic", "pattern", "pattern_code", "technique", "companies", "tier", "note")}
        if b:
            n_full += 1
            meta.update({
                "entry": b.get("entry"), "kind": b.get("kind", "function"),
                "arg_types": b.get("arg_types", {}), "return_type": b.get("return_type"),
                "compare": b.get("compare", "exact"), "hints": b.get("hints", []),
                "complexity": b.get("complexity", ""), "wrapper": b.get("wrapper", ""),
            })
            template = HEADER + b["template"] if b.get("template") else CLASS_TEMPLATE.format(entry=b["entry"], params=b["params"], ret=b["ret"])
            statement = f"# {pid}. {p['title']}\n\n**{p['difficulty']}** · {p['topic']} → *{p['pattern']}*\n\n{b['statement'].strip()}\n"
            write_if_changed(pdir / "tests.json", json.dumps(b["tests"], indent=1))
            write_if_changed(pdir / "reference.py", HEADER + b["ref"].strip() + "\n")
        else:
            meta.update({"entry": camel(p["title"]), "kind": "function", "arg_types": {}, "return_type": None,
                         "compare": "exact", "hints": [], "complexity": "", "wrapper": ""})
            template = STUB_TEMPLATE.format(entry=camel(p["title"]))
            comps = ", ".join(f"{c.title()} {v:g}%" for c, v in sorted(p["companies"].items(), key=lambda kv: -kv[1])) or "pattern-coverage pick"
            statement = (f"# {pid}. {p['title']}\n\n**{p['difficulty']}** · {p['topic']} → *{p['pattern']}*\n\n"
                         f"> This problem is in the list for coverage but does not ship with a full statement/tests yet.\n>\n"
                         f"> **Read it on LeetCode:** {p['url']}\n>\n"
                         f"> **Pattern template:** {p['technique']}\n>\n"
                         f"> **Tagged by:** {comps}\n\n"
                         + (f"**2026 candidate reports:** {p['note']}\n\n" if p["note"] else "")
                         + "### Make it runnable\n"
                         "1. Edit `solution.py` in this folder with the real method signature.\n"
                         "2. Set `\"entry\"` (and `arg_types` / `return_type` for linked lists & trees) in `meta.json`.\n"
                         "3. Add `tests.json`: `[{\"input\": {\"nums\": [1,2]}, \"output\": 3}, ...]` "
                         "(optional per-test `\"compare\": \"unordered\" | \"unordered_deep\" | \"any_of\" | \"float\"`, `\"hidden\": true`).\n"
                         "4. Reload the page — the Run button becomes active.\n")
        write_if_changed(pdir / "meta.json", json.dumps(meta, indent=1))
        write_if_changed(pdir / "problem.md", statement)
        write_if_changed(pdir / "solution.py", template)
    print(f"{len(INDEX)} problem folders; {n_full} with statements, tests and reference solutions")


if __name__ == "__main__":
    main()
