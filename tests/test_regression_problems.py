import sys
import unittest

from core.paths import lp
from core.runner import problem_dir, run_subprocess, run_tests


class ExistingProblemRegression(unittest.TestCase):
    def _reference_passes(self, pid):
        ref = lp(problem_dir(pid) / "reference.py").read_text(encoding="utf-8")
        res = run_tests(pid, ref)
        self.assertEqual(res.get("status"), "ok", res)
        self.assertGreater(res["total"], 0)
        self.assertEqual(res["passed"], res["total"], [r for r in res["results"] if not r["passed"]][:1])

    def test_problem_1_function_unordered(self):
        self._reference_passes(1)

    def test_problem_146_class(self):
        self._reference_passes(146)

    def test_problem_141_linked_list_long_path(self):
        self._reference_passes(141)

    def test_has_tests_141(self):
        import app
        self.assertIs(app.has_tests(141), True)

    def test_run_subprocess_never_raises_on_bad_bytes(self):
        code = "import sys; sys.stdout.buffer.write(b'ok \\x92 done'); sys.stdout.flush()"
        proc = run_subprocess(["-c", code], 30)
        self.assertIn("\ufffd", proc.stdout)
        self.assertTrue(proc.stdout.startswith("ok "))

    def test_run_subprocess_stdin_is_devnull_and_hashseed_fixed(self):
        proc = run_subprocess(["-c", "import os,sys; print(os.environ['PYTHONHASHSEED']); print(sys.stdin.read() == '')"], 30)
        self.assertEqual(proc.stdout.split(), ["0", "True"])


if __name__ == "__main__":
    unittest.main()
