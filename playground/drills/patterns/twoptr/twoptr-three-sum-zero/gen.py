def gen(rng, size):
    bound = max(10, size * size // 4)
    nums = []
    for _ in range(size):
        if nums and rng.random() < 0.2:
            nums.append(rng.choice(nums))          # duplicates exercise the skip logic
        elif rng.random() < 0.05:
            nums.append(0)
        else:
            nums.append(rng.randint(-bound, bound))
    return {"nums": nums}
