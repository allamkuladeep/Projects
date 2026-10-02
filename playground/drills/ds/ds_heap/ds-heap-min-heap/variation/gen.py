def gen(rng, size):
    hi = rng.choice([5, 1000, 10**6])
    push_rate = rng.choice([0.4, 0.55, 0.7])
    ops, args = ["MaxHeap"], [[]]
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < push_rate:
            ops.append("push")
            args.append([rng.randint(-hi, hi)])
        elif r < push_rate + (1 - push_rate) * 0.6:
            ops.append("pop")
            args.append([])
        elif r < push_rate + (1 - push_rate) * 0.85:
            ops.append("peek")
            args.append([])
        else:
            ops.append("size")
            args.append([])
    return {"ops": ops, "args": args}
