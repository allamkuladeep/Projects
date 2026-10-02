def gen(rng, size):
    n = max(1, size)
    hi = rng.choice([3, 100, 10**4])
    n1 = rng.randint(1, n)
    n2 = rng.randint(1, n)
    nums1 = sorted(rng.randint(-hi, hi) for _ in range(n1))
    nums2 = sorted(rng.randint(-hi, hi) for _ in range(n2))
    return {"nums1": nums1, "nums2": nums2, "k": rng.randint(1, min(2000, n1 * n2))}
