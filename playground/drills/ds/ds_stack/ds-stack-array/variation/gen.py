def gen(rng, size):
    cap = rng.choice([1, 3, rng.randint(1, 1000)])
    ops, args = ["CustomStack"], [[cap]]
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.45:
            ops.append("push"); args.append([rng.randint(1, 1000)])
        elif r < 0.75:
            ops.append("pop"); args.append([])
        else:
            ops.append("increment"); args.append([rng.randint(1, cap + 5), rng.randint(0, 100)])
    return {"ops": ops, "args": args}
