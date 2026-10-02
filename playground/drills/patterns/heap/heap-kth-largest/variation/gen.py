def gen(rng, size):
    k = rng.randint(1, 10)
    hi = rng.choice([5, 10**4])
    nums = [rng.randint(-hi, hi) for _ in range(rng.randint(0, min(50, size)))]
    ops, args = ["KthLargest"], [[k, nums]]
    for _ in range(max(0, size - 1)):
        ops.append("add")
        args.append([rng.randint(-hi, hi)])
    return {"ops": ops, "args": args}
