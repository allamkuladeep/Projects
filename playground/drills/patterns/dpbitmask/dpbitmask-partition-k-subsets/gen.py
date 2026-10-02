def gen(rng, size):
    n = size
    k = rng.randint(1, min(n, 6))
    counts = [1] * k
    for _ in range(n - k):
        counts[rng.randrange(k)] += 1
    target = rng.randint(max(counts), 60)
    nums = []
    for c in counts:
        cuts = sorted(rng.sample(range(1, target), c - 1)) if c > 1 else []
        pts = [0] + cuts + [target]
        nums.extend(b - a for a, b in zip(pts, pts[1:]))
    rng.shuffle(nums)
    if rng.random() < 0.4:
        i = rng.randrange(n)
        nums[i] = max(1, min(100, nums[i] + rng.choice([-1, 1])))
    return {"nums": nums, "k": k}
