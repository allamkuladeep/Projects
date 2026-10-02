def gen(rng, size):
    n = rng.randint(0, 50)
    hi = rng.choice([2, 100])
    nums = [rng.randint(-hi, hi) for _ in range(n)]
    ops, args = ["Shuffler"], [[nums]]
    for _ in range(size - 1):
        ops.append(rng.choice(["shuffle", "shuffle", "reset"]))
        args.append([])
    return {"ops": ops, "args": args}
