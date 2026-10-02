def gen(rng, size):
    nums = []
    run = 0
    for _ in range(max(1, size)):
        if run >= 16 or rng.random() < 0.08:
            nums.append(0)
            run = 0
        else:
            nums.append(rng.choice([-3, -2, -1, 1, 2, 3]))
            run += 1
    return {"nums": nums}
