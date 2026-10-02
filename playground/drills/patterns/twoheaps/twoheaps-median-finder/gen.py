def gen(rng, size):
    hi = rng.choice([3, 100, 10**5])
    ops, args = ["MedianFinder"], [[]]
    for _ in range(max(0, size - 1)):
        if rng.random() < 0.6:
            ops.append("add_num")
            args.append([rng.randint(-hi, hi)])
        else:
            ops.append("find_median")
            args.append([])
    return {"ops": ops, "args": args}
