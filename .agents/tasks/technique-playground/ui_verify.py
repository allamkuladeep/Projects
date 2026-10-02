"""Headless browser verification of the Technique Playground UI (picker, workspace, editor keys, run/submit).

    py -3 -c "import runpy; from core.paths import lp; from pathlib import Path; runpy.run_path(str(lp(Path('.agents/tasks/technique-playground/ui_verify.py').absolute())), run_name='__main__')"
    (from the repo root; the plain path is over 260 characters, see core/paths.py)

Starts the app's Handler on 127.0.0.1:<free port> in-process, with drill progress / user work redirected to a
temp dir (the real data/ files are untouched). All non-127.0.0.1 requests are aborted (offline). Uses the
system Chrome/Edge through Playwright (the bundled Chromium download is blocked by TLS interception here).
Screenshots and ui-verify.json are written next to this file.
"""
import json
import shutil
import sys
import tempfile
import threading
import time
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path.cwd()                      # run from the repo root (this file's path is > 260 chars, see core/paths.py)
sys.path.insert(0, str(ROOT))
from core.paths import lp  # noqa: E402
HERE = lp(ROOT / ".agents" / "tasks" / "technique-playground")

from core import progress  # noqa: E402
import playground.api  # noqa: E402

TMP = Path(tempfile.mkdtemp(prefix="pg-ui-"))
progress.DRILL_FILE = TMP / "drill_progress.json"
progress.FILE = TMP / "progress.json"
shutil.copyfile(ROOT / "data" / "progress.json", progress.FILE) if (ROOT / "data" / "progress.json").exists() else None
playground.api.WORK_ROOT = TMP / "work"

import app  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

srv = ThreadingHTTPServer(("127.0.0.1", 0), app.Handler)
PORT = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{PORT}"

checks = []
console_errors = []


def check(name, ok, detail=""):
    checks.append({"name": name, "ok": bool(ok), "detail": str(detail)[:600]})
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""), flush=True)


def shot(page, name):
    page.screenshot(path=str(HERE / f"ui-{name}.png"))


# JS helpers against the main Monaco editor (the one inside .pg-main-editor)
ED = "(() => monaco.editor.getEditors().find(e => e.getDomNode().closest('.pg-main-editor')))()"


def cursor(page):
    return page.evaluate(f"(() => {{ const e = {ED}; const p = e.getPosition(); return [p.lineNumber, p.column - 1]; }})()")


def line(page, n):
    return page.evaluate(f"(n) => {ED}.getModel().getLineContent(n)", n)


def value(page):
    return page.evaluate(f"() => {ED}.getValue()")


def set_value(page, text):
    page.evaluate(f"(t) => {{ const e = {ED}; e.getModel().setValue(t); e.setPosition({{lineNumber: 1, column: 1}}); e.focus(); }}", text)


def main():
    with sync_playwright() as pw:
        browser = None
        for ch in ("chrome", "msedge"):
            try:
                browser = pw.chromium.launch(channel=ch, headless=True)
                print("browser:", ch, browser.version)
                break
            except Exception as e:  # try the next installed browser
                print("launch failed", ch, e)
        if browser is None:
            raise SystemExit("no browser")
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        blocked = []

        def route(r):
            u = r.request.url
            if u.startswith(BASE) or u.startswith("data:") or u.startswith("blob:"):
                return r.continue_()
            blocked.append(u)
            return r.abort()
        ctx.route("**/*", route)
        page = ctx.new_page()
        def on_console(m):
            if m.type != "error":
                return
            url = (m.location or {}).get("url", "")
            if "ERR_FAILED" in m.text and not url.startswith(BASE):
                return                          # a blocked external request (offline mode), listed in blocked_external_requests
            console_errors.append(f"console: {m.text} @ {url} (after check {len(checks)})")
        page.on("console", on_console)
        page.on("pageerror", lambda e: console_errors.append(f"pageerror: {e} (after check {len(checks)}) {getattr(e, 'stack', '')[:400]}"))
        page.on("dialog", lambda d: d.accept())

        # ---------------------------------------------------------------- dashboard + nav
        page.goto(BASE + "/#/dashboard")
        page.wait_for_selector("text=Last 30 days")
        navs = page.eval_on_selector_all("header nav a", "as => as.map(a => a.textContent)")
        check("Nav has Dashboard, Problems, Companies, Patterns, Playground", navs == ["Dashboard", "Problems", "Companies", "Patterns", "Playground"], navs)
        check("Dashboard shows the Playground card", page.locator("h3:has-text('Playground')").count() == 1)
        shot(page, "01-dashboard")
        for v, sel in (("problems", "table th"), ("companies", "text=Top 25 by"), ("patterns", ".pill")):
            page.click(f"header nav a[data-nav={v}]")
            page.wait_for_selector(f"#app >> {sel}")
        check("Problems / Companies / Patterns views still render", True)

        # ---------------------------------------------------------------- picker
        page.click("header nav a[data-nav=playground]")
        page.wait_for_selector("#pg-tree input")
        aria = page.evaluate("""() => { const t = document.getElementById('pg-tree');
            return [t.querySelectorAll('[role=tree],[role=treeitem],[role=group]').length + (t.getAttribute('role') ? 1 : 0),
                    t.querySelectorAll('input[aria-checked]').length,
                    [...t.querySelectorAll('[data-tw]')].every(b => ['true', 'false'].includes(b.getAttribute('aria-expanded')))]; }""")
        check("Picker: no tree/treeitem/group roles, no aria-checked on native checkboxes, twisties expose aria-expanded",
              aria == [0, 0, True], aria)
        page.click("#pg-clear")
        check("Start session disabled with 0 matches", page.is_disabled("#pg-start"), page.inner_text("#pg-count"))
        topic = page.locator("[data-key='p:ds:Linear Structures']")
        topic.check()
        st = page.evaluate("""() => { const g = ['DS_DYNARRAY','DS_SLL','DS_DLL','DS_STACK','DS_QUEUE'];
            return g.map(id => document.getElementById('cb-' + id).checked); }""")
        check("Checking a topic checks all its groups (AC11)", all(st), st)
        page.uncheck("#cb-DS_SLL")
        ind = page.evaluate("() => { const t = document.querySelector(\"[data-key='p:ds:Linear Structures']\"); return [t.checked, t.indeterminate]; }")
        check("Unchecking one group shows the topic indeterminate (AC11)", ind == [False, True], ind)
        trk = page.evaluate("() => document.querySelector(\"[data-key='t:ds']\").indeterminate")
        check("Track checkbox is indeterminate too", trk)
        # AC12: Hard + apple count
        page.click("[data-key='t:ds']")  # indeterminate -> checked (all ds)
        page.check("#cb-HASH")
        page.check("input[data-f=difficulty][value=Hard]")
        page.check("input[data-f=companies][value=apple]")
        shown = int(page.inner_text("#pg-count").split()[0])
        cat = json.loads(page.evaluate("() => fetch('/api/playground/catalog').then(r => r.text())"))
        sel = set(json.loads(page.evaluate("() => localStorage.getItem('pg.picker')"))["groups"])
        want = sum(1 for d in cat["drills"] if d["group"] in sel and d["difficulty"] == "Hard" and "apple" in d["companies"])
        check("Hard + apple shows exactly the matching drill count (AC12)", shown == want, f"shown {shown}, expected {want}")
        shot(page, "02-picker-filters")
        page.uncheck("input[data-f=difficulty][value=Hard]")
        page.uncheck("input[data-f=companies][value=apple]")
        page.click("#pg-clear")
        page.check("#cb-DS_TRIE")
        page.check("#cb-HASH")
        page.click("[data-tw='g:DS_TRIE']")
        n = int(page.inner_text("#pg-count").split()[0])
        check("Selecting DS_TRIE + HASH gives a non-zero count", n > 0 and not page.is_disabled("#pg-start"), n)
        shot(page, "03-picker-selected")
        page.click("#pg-start")
        page.wait_for_selector(".pg-ws")
        pos = page.inner_text(".pg-bar .pos")
        check("Start session opens drill 1 showing '1 / N' (AC13)", pos == f"1 / {n}", pos)
        page.wait_for_selector(".pg-main-editor .monaco-editor", timeout=20000)
        page.wait_for_timeout(400)
        check("Monaco editor loaded from /vendor with no network", page.locator(".pg-ed-banner").count() == 0)
        tabs = page.eval_on_selector_all("#pg-ltabs [role=tab]", "x => x.map(t => t.textContent)")
        check("Left tabs Description/Hints/Reference/Related Problems", tabs == ["Description", "Hints", "Reference", "Related Problems"], tabs)
        ctabs = page.eval_on_selector_all("#pg-ctabs [role=tab]", "x => x.map(t => t.textContent)")
        check("Console tabs Testcase/Result", ctabs == ["Testcase", "Result"], ctabs)
        lv = page.eval_on_selector_all("#pg-levels [role=radio]", "x => x.map(t => t.textContent)")
        check("Level switcher shows the drill's levels", len(lv) >= 2, lv)
        check("Highlighting + line numbers render", page.locator(".pg-main-editor .line-numbers").count() > 0 and page.locator(".pg-main-editor .mtk1, .pg-main-editor [class*=mtk]").count() > 0)
        shot(page, "04-workspace")
        drill1 = page.evaluate("() => location.hash")

        # ---------------------------------------------------------------- editor keys (real keyboard)
        set_value(page, "")
        page.click(".pg-main-editor .view-lines")
        page.keyboard.press("Control+A"); page.keyboard.press("Delete")
        page.keyboard.type("def f(x):")
        check("Typing `def f(x):` with auto-close yields `def f(x):`", line(page, 1) == "def f(x):", repr(line(page, 1)))
        page.keyboard.press("Enter")
        c = cursor(page)
        check("Enter after `def f(x):` → cursor at 4-space indent (AC19)", c == [2, 4] and line(page, 2) == "    ", f"{c} {line(page, 2)!r}")
        page.keyboard.press("Tab")
        c = cursor(page)
        check("Tab inserts exactly 4 spaces (col 8, no \\t)", c == [2, 8] and line(page, 2) == " " * 8 and "\t" not in value(page), f"{c} {line(page, 2)!r}")
        page.keyboard.press("Backspace")
        c = cursor(page)
        check("Backspace at col 8 removes exactly 4 spaces → col 4 (AC19)", c == [2, 4] and line(page, 2) == "    ", f"{c} {line(page, 2)!r}")
        page.keyboard.press("Backspace")
        c = cursor(page)
        check("Backspace at col 4 removes exactly 4 spaces → col 0", c == [2, 0] and line(page, 2) == "", f"{c} {line(page, 2)!r}")
        page.keyboard.type("    y = x")
        page.keyboard.press("Enter")
        check("Enter on an indented non-colon line keeps the indent", cursor(page) == [3, 4], cursor(page))
        page.keyboard.type("if y:"); page.keyboard.press("Enter"); page.keyboard.type("return y"); page.keyboard.press("Enter")
        check("Enter after `        return y` → col 4", cursor(page) == [5, 4] and line(page, 4) == "        return y", f"{cursor(page)} {line(page, 4)!r}")
        page.keyboard.type("z = (")
        check("`(` auto-closes to `()` with cursor between", line(page, 5) == "    z = ()" and cursor(page) == [5, 9], f"{line(page, 5)!r} {cursor(page)}")
        page.keyboard.type("1)")
        check("Typing `)` steps over the auto-closer", line(page, 5) == "    z = (1)" and cursor(page) == [5, 11], f"{line(page, 5)!r} {cursor(page)}")
        page.keyboard.press("Shift+Tab")
        check("Shift+Tab dedents by 4", line(page, 5) == "z = (1)", repr(line(page, 5)))
        page.keyboard.press("Control+A"); page.keyboard.press("Control+/")
        lines = value(page).split("\n")
        check("Ctrl+/ toggles `# ` on all selected lines", all(l.lstrip().startswith("# ") for l in lines if l.strip()), lines)
        page.keyboard.press("Control+/")
        check("Ctrl+/ again removes the comments", not any(l.lstrip().startswith("#") for l in value(page).split("\n")))
        set_value(page, "if a:\n    b = 1\n    ")
        page.evaluate(f"() => {ED}.setPosition({{lineNumber: 3, column: 5}})")
        page.keyboard.type("else:")
        page.wait_for_timeout(50)
        check("Typing `else:` over-indented auto-dedents (should-have)", line(page, 3) == "else:", repr(line(page, 3)))
        set_value(page, "")
        for t in ("def f(nums):", "for x in nums:", "if x > 0:", "return x"):
            page.keyboard.type(t); page.keyboard.press("Enter")
        page.keyboard.type("else:")
        page.wait_for_timeout(50)
        check("def → for → if → return → `else:` stays at col 8 (if/else, not for/else)", line(page, 5) == "        else:", repr(line(page, 5)))
        set_value(page, "")
        for t in ("if a:", "if b:", "return 1"):
            page.keyboard.type(t); page.keyboard.press("Enter")
        page.keyboard.type("elif c:")
        page.wait_for_timeout(50)
        check("if → if → return → `elif c:` stays at col 4", line(page, 4) == "    elif c:", repr(line(page, 4)))
        set_value(page, "")
        page.keyboard.type("for ch in s:"); page.keyboard.press("Enter")
        page.keyboard.type("if ch == '#':"); page.keyboard.press("Enter")
        check("Enter after `if ch == '#':` indents +4 (`#` inside a string is not a comment)",
              line(page, 2) == "    if ch == '#':" and cursor(page) == [3, 8], f"{line(page, 2)!r} {cursor(page)}")
        set_value(page, "def f(x):\n    if x:\n        return x\n    else:\n        return 0\n")
        page.evaluate(f"() => {ED}.setPosition({{lineNumber: 1, column: 1}})")
        shot(page, "05-editor-keys")

        # ---------------------------------------------------------------- run on starter (Ctrl+Enter)
        page.click("#pg-reset")             # confirm() auto-accepted
        page.wait_for_timeout(100)
        prog_before = page.evaluate("() => fetch('/api/playground/progress').then(r => r.json())")
        page.click(".pg-main-editor .view-lines")
        page.keyboard.press("Control+Enter")
        page.wait_for_selector(".pg-headline", timeout=30000)
        head = page.inner_text(".pg-headline")
        chips = page.eval_on_selector_all(".pg-chipbtn", "x => x.map(c => c.textContent)")
        check("Ctrl+Enter runs; starter is not accepted, one chip per sample (AC21)", head != "Accepted" and len(chips) >= 2 and all(c[0] in "✓✗" for c in chips), f"{head} {chips}")
        prog_after = page.evaluate("() => fetch('/api/playground/progress').then(r => r.json())")
        check("Run does not change progress", prog_before == prog_after)
        shot(page, "06-run-result")

        # custom testcase (AC22)
        page.click("#ct-testcase")
        page.click("#pg-add")
        page.wait_for_selector("#pg-con textarea")
        check("+ adds a testcase", page.locator("[data-case]").count() >= 3)
        page.click("#ct-result")

        # ---------------------------------------------------------------- reference + submit (Ctrl+')
        did = drill1.split("/")[-1]
        page.click("#lt-reference")
        r = page.evaluate("(id) => fetch('/api/playground/drill/' + id).then(r => r.text())", did)
        check("Drill API has no reference code before reveal (AC16)", "reference" not in json.loads(r).get("starters", {}) and "def " in r)
        page.click("#pg-reveal")
        page.wait_for_selector("#pg-refbox .monaco-editor")
        ref = page.evaluate("() => monaco.editor.getEditors().find(e => e.getDomNode().closest('#pg-refbox')).getValue()")
        check("Reference shown read-only in a viewer after confirm", len(ref) > 20 and page.evaluate(
            "() => monaco.editor.getEditors().find(e => e.getDomNode().closest('#pg-refbox')).getOption(monaco.editor.EditorOption.readOnly)"))
        shot(page, "07-reference")
        # Tab inside the viewer changes nothing anywhere
        main_before = value(page)
        page.click("#pg-refbox .view-lines")
        page.keyboard.press("Tab")
        ref_after = page.evaluate("() => monaco.editor.getEditors().find(e => e.getDomNode().closest('#pg-refbox')).getValue()")
        check("Tab in the reference viewer changes neither editor", ref_after == ref and value(page) == main_before)
        set_value(page, ref)
        page.click(".pg-main-editor .view-lines")
        t0 = time.time()
        page.keyboard.press("Control+'")
        page.wait_for_selector(".pg-headline:not(:has-text('Submitting'))", timeout=60000)
        page.wait_for_function("() => !document.querySelector('#pg-submit').disabled", timeout=60000)
        head = page.inner_text(".pg-headline")
        meta = page.inner_text(".pg-rmeta")
        check("Ctrl+' submits the reference → Accepted with samples + 100 random", head == "Accepted" and "cases passed" in meta, f"{head} | {meta} | {time.time() - t0:.1f}s")
        st = page.inner_text("#pg-status")
        check("Drill status becomes passed after Accepted submit", "passed" in st, st)
        shot(page, "08-submit-accepted")

        # failing submit -> Use as testcase / Resubmit with seed
        dj = json.loads(r)
        if dj["kind"] == "class":       # wrong answers only after 40 calls -> samples pass, a random case fails
            m0 = dj["methods"][0]
            bad = ref + (f"\n\n_orig = {dj['entry']}.{m0}\n_n = [0]\n\ndef _bug(self, *a):\n    _n[0] += 1\n"
                         f"    r = _orig(self, *a)\n    return 'bug' if _n[0] > 40 else r\n\n{dj['entry']}.{m0} = _bug\n")
        else:
            fn = dj["entry"]
            bad = ref + (f"\n\n_orig = {fn}\n_n = [0]\n\ndef {fn}(*a, **k):\n    _n[0] += 1\n"
                         f"    r = _orig(*a, **k)\n    return 'bug' if _n[0] > 6 else r\n")
        set_value(page, bad)
        page.click("#pg-submit")
        page.wait_for_function("() => !document.querySelector('#pg-submit').disabled", timeout=60000)
        head = page.inner_text(".pg-headline")
        check("A buggy submit is not accepted", head != "Accepted", head)
        has_use = page.locator("#pg-usecase").count() == 1 and page.locator("#pg-reseed").count() == 1
        check("Failed submit offers 'Use as testcase' and 'Resubmit with this seed'", has_use)
        shot(page, "09-submit-failed")
        if has_use and not page.is_disabled("#pg-usecase"):
            page.click("#pg-usecase")
            check("'Use as testcase' switches to Testcase with a new case", page.get_attribute("#ct-testcase", "aria-selected") == "true")
        page.click("#pg-reset"); page.wait_for_timeout(100)

        # ---------------------------------------------------------------- splitters + reload persistence
        sv = page.locator("#pg-sv").bounding_box()
        page.mouse.move(sv["x"] + 4, sv["y"] + sv["height"] / 2)
        page.mouse.down(); page.mouse.move(sv["x"] - 200, sv["y"] + sv["height"] / 2, steps=8); page.mouse.up()
        sh = page.locator("#pg-sh").bounding_box()
        page.mouse.move(sh["x"] + sh["width"] / 2, sh["y"] + 4)
        page.mouse.down(); page.mouse.move(sh["x"] + sh["width"] / 2, sh["y"] - 120, steps=8); page.mouse.up()
        lay = json.loads(page.evaluate("() => localStorage.getItem('pg.layout')"))
        check("Both splitters drag and persist to pg.layout", lay and lay["left_pct"] < 40 and lay["console_px"] > 300, lay)
        # skeleton level code survives level switch + reload (AC20)
        page.click("#pg-levels [data-lv=skeleton]")
        page.wait_for_timeout(100)
        set_value(page, "# my skeleton work\n")
        page.click("#pg-levels [data-lv=template]")
        tmpl = value(page)
        page.click("#pg-levels [data-lv=skeleton]")
        check("Level switch keeps separate code per level", value(page) == "# my skeleton work\n" and tmpl != value(page))
        page.wait_for_timeout(400)
        # Next -> 2 / N, reload keeps position
        page.click("#pg-next")
        page.wait_for_function(f"() => document.querySelector('.pg-bar .pos') && document.querySelector('.pg-bar .pos').textContent === '2 / {n}'")
        page.reload()
        page.wait_for_selector(".pg-bar .pos")
        check("Next moves to 2 / N and a reload keeps the position (AC13)", page.inner_text(".pg-bar .pos") == f"2 / {n}")
        sess_lv = json.loads(page.evaluate("() => localStorage.getItem('pg.session')"))["level"]
        lv2 = page.get_attribute("#pg-levels [aria-checked=true]", "data-lv")
        check("Drill 2 opens at the session's level (drill 1's switch does not leak)", lv2 == sess_lv, f"{lv2} vs session {sess_lv}")
        lay2 = page.evaluate("() => [getComputedStyle(document.getElementById('pg-grid')).getPropertyValue('--pg-left'), getComputedStyle(document.getElementById('pg-console')).getPropertyValue('--pg-console')]")
        check("Splitter positions restored after reload (AC15)", lay2[0].strip() == f"{lay['left_pct']}%" and lay2[1].strip() == f"{lay['console_px']}px", lay2)
        page.click("#pg-prev")
        page.wait_for_selector(".pg-main-editor .monaco-editor", timeout=20000)
        lv1 = page.get_attribute("#pg-levels [aria-checked=true]", "data-lv")
        check("Prev reopens drill 1 at the level switched to in-session (Skeleton)", lv1 == "skeleton", lv1)
        page.reload()
        page.wait_for_selector(".pg-main-editor .monaco-editor", timeout=20000)
        lv1 = page.get_attribute("#pg-levels [aria-checked=true]", "data-lv")
        check("Reload keeps the in-session level override for drill 1", lv1 == "skeleton" and page.inner_text(".pg-bar .pos") == f"1 / {n}", lv1)
        page.click("#pg-levels [data-lv=skeleton]")
        check("Skeleton code back unchanged after Next/Prev + reload (AC20)", value(page) == "# my skeleton work\n", repr(value(page)[:60]))
        # related problems
        page.click("#lt-related")
        rel_rows = page.locator("#pg-left tbody tr").count()
        check("Related Problems tab lists problems or the empty state", rel_rows > 0 or "No problems" in page.inner_text("#pg-left"), rel_rows)
        shot(page, "10-related")
        if rel_rows:
            page.click("#pg-left tbody tr a >> nth=0")
            page.wait_for_selector("#statement")
            check("Clicking a related problem opens the existing problem page", page.evaluate("() => location.hash").startswith("#/problem/"))

        # ---------------------------------------------------------------- self-test page
        st_page = ctx.new_page()
        st_page.on("pageerror", lambda e: console_errors.append(f"selftest pageerror: {e}"))
        st_page.goto(BASE + "/playground/selftest.html")
        st_page.wait_for_selector("body[data-done]", timeout=30000)
        rows = st_page.eval_on_selector_all("#rows tr", "rs => rs.map(r => [r.children[1].textContent, r.dataset.status, r.children[3].textContent])")
        for name, status, detail in rows:
            check(f"selftest: {name}", status in ("PASS",), f"{status} {detail}")
        st_page.screenshot(path=str(HERE / "ui-11-selftest.png"), full_page=True)

        check("No console errors / page errors", not console_errors, console_errors[:10])
        browser.close()
    srv.shutdown()
    out = {"base": BASE, "checks": checks, "console_errors": console_errors, "blocked_external_requests": sorted(set(blocked))[:20],
           "passed": sum(c["ok"] for c in checks), "failed": sum(not c["ok"] for c in checks)}
    (HERE / "ui-verify.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"\n{out['passed']} passed, {out['failed']} failed")
    shutil.rmtree(TMP, ignore_errors=True)
    return 1 if out["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
