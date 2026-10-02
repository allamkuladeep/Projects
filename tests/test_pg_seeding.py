import hashlib
import unittest

from playground import seeding
from playground.seeding import JS_SAFE, derive_seed, new_base_seed, seed_out, size_for


def _ref(base, tag):
    return int.from_bytes(hashlib.sha256(f"pg:{base}:{tag}".encode()).digest()[:8], "big") & (2**53 - 1)


class SeedingTests(unittest.TestCase):
    def test_constants(self):
        self.assertEqual(seeding.MAX_SEED, 2**63 - 1)
        self.assertEqual(JS_SAFE, 2**53 - 1)
        self.assertEqual(seeding.DEFAULT_COUNT, 100)
        self.assertEqual(seeding.MAX_COUNT, 200)

    def test_derive_seed_golden(self):
        # golden values pin the derivation; changing it would break "resubmit with this seed"
        self.assertEqual(derive_seed(0, 0), _ref(0, 0))
        self.assertEqual(derive_seed(123, 7), _ref(123, 7))
        self.assertEqual(derive_seed(20260101, "rng"), _ref(20260101, "rng"))
        self.assertEqual(derive_seed(0, 0), 6627403007021967)
        self.assertEqual(derive_seed(123, 7), 8808103695344150)
        self.assertNotEqual(derive_seed(1, 0), derive_seed(0, 1))

    def test_all_emitted_seeds_are_js_safe(self):
        vals = [new_base_seed() for _ in range(1000)]
        vals += [derive_seed(2**63 - 1, i) for i in range(1000)]
        vals += [derive_seed(b, "rng") for b in vals[:200]]
        for s in vals:
            self.assertTrue(0 <= s <= 2**53 - 1)
            self.assertEqual(int(float(s)), s)

    def test_seed_out(self):
        self.assertEqual(seed_out(2**53 - 1), 2**53 - 1)
        self.assertEqual(seed_out(2**53), str(2**53))
        self.assertEqual(seed_out(5), 5)

    def test_size_for(self):
        n, lo, hi = 100, 0, 5000
        sizes = [size_for(i, n, lo, hi) for i in range(n)]
        self.assertEqual(sizes[:8], list(range(8)))
        self.assertEqual(sizes[-1], hi)
        ramp = sizes[8:]
        self.assertEqual(ramp, sorted(ramp))
        self.assertTrue(all(lo <= s <= hi for s in sizes))

    def test_size_for_edges(self):
        self.assertEqual([size_for(i, 3, 0, 2) for i in range(3)], [0, 1, 2])
        self.assertEqual([size_for(i, 1, 5, 9) for i in range(1)], [5])
        self.assertEqual(size_for(8, 9, 0, 50), 50)          # n - tiny == 1
        self.assertEqual([size_for(i, 10, 3, 3) for i in range(10)], [3] * 10)
        self.assertEqual(size_for(199, 200, 1, 2000), 2000)


if __name__ == "__main__":
    unittest.main()
