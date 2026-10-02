def gen(rng, size):
    nums = [rng.randint(1, 100) for _ in range(size)]
    total = sum(nums)
    if rng.random() < 0.15:
        target = total + rng.randint(1, 100)            # unreachable
    else:
        target = rng.randint(1, max(1, total // rng.choice([1, 4, 50, 1000])))
    return {"target": target, "nums": nums}
