def gen(rng, size):
    span = rng.choice([5, 1000, 10**9])
    nums = [rng.randint(-span, span) for _ in range(size)]
    mode = rng.random()
    if mode < 0.1:
        nums.sort()
    elif mode < 0.2:
        nums.sort(reverse=True)
    return {"nums": nums}
