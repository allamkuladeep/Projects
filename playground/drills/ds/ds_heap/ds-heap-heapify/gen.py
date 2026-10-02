def gen(rng, size):
    hi = rng.choice([3, 100, 10**6])
    nums = [rng.randint(-hi, hi) for _ in range(size)]
    shape = rng.random()
    if shape < 0.15:
        nums.sort()                     # already a heap
    elif shape < 0.3:
        nums.sort(reverse=True)         # worst case: every internal node moves
    return {"nums": nums}
