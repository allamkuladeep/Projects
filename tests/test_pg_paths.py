import os
import unittest
from pathlib import Path
from unittest import mock

from core import paths
from core.paths import lp, strip_lp, clean_text


@unittest.skipUnless(os.name == "nt", "Windows extended-length paths")
class LongPathWindowsTests(unittest.TestCase):
    def test_prefix_added_once(self):
        p = lp(r"C:\some\dir\file.txt")
        self.assertEqual(str(p), "\\\\?\\C:\\some\\dir\\file.txt")

    def test_idempotent(self):
        once = lp(r"C:\some\dir")
        self.assertEqual(lp(once), once)
        self.assertEqual(str(lp(str(once))), str(once))

    def test_unc(self):
        self.assertEqual(str(lp(r"\\server\share\x")), "\\\\?\\UNC\\server\\share\\x")

    def test_relative_made_absolute_and_normalised(self):
        p = lp("a/../b/c.txt")
        self.assertTrue(str(p).startswith("\\\\?\\"))
        self.assertTrue(str(p).endswith("\\b\\c.txt"))
        self.assertNotIn("..", str(p))

    def test_long_problem_folder_is_reachable(self):
        f = paths.ROOT / "problems" / "0141_linked-list-cycle" / "reference.py"
        self.assertTrue(lp(f).is_file())

    def test_strip_and_clean(self):
        f = lp(paths.ROOT / "playground" / "x.py")
        self.assertEqual(strip_lp(f), os.path.join("playground", "x.py"))
        self.assertEqual(clean_text(f"File \"{f}\", line 1"), f"File \"{os.path.join('playground', 'x.py')}\", line 1")


class LongPathPortableTests(unittest.TestCase):
    def test_identity_on_non_windows(self):
        with mock.patch.object(paths.os, "name", "posix"):
            self.assertEqual(paths.lp("/tmp/x"), Path("/tmp/x"))
            p = Path("rel/y")
            self.assertIs(paths.lp(p), p)


class StaticContainmentTests(unittest.TestCase):
    def setUp(self):
        import app
        self.rel = app.static_rel

    def test_rejects_escapes(self):
        for bad in ["/../app.py", "/%2e%2e/app.py", "/a/../../app.py", "/C:/Windows/win.ini", "/..\\app.py",
                    "/x\\y", "/%00x", "/c:x", "/%5c..%5capp.py"]:
            with self.subTest(bad=bad):
                self.assertIsNone(self.rel(bad))

    def test_accepts_normal(self):
        self.assertEqual(self.rel("/"), "index.html")
        self.assertEqual(self.rel("/vendor/monaco-editor-0.52.2/min/vs/loader.js"),
                         "vendor/monaco-editor-0.52.2/min/vs/loader.js")
        self.assertEqual(self.rel("/a/./b/../c.js"), "a/c.js")


if __name__ == "__main__":
    unittest.main()
