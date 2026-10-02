def gen(rng, size):
    hi = rng.choice([3, 100, 10**4])
    ops, args = ["MaxQueue"], [[]]
    n = 0
    for _ in range(size - 1):
        r = rng.random()
        if r < 0.5 or n == 0 and r < 0.8:
            ops.append("push")
            args.append([rng.randint(-hi, hi)])
            n += 1
        elif r < 0.75:
            ops.append("pop")
            args.append([])
            n = max(0, n - 1)
        else:
            ops.append("get_max")
            args.append([])
    return {"ops": ops, "args": args}
