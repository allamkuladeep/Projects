def gen(rng, size):
    ops, args = ["MyQueue"], [[]]
    p_push = rng.choice([0.3, 0.5, 0.7])
    for _ in range(max(0, size - 1)):
        if rng.random() < p_push:
            ops.append("push"); args.append([rng.randint(-10**9, 10**9)])
        else:
            ops.append(rng.choice(["pop", "pop", "peek", "empty", "size"])); args.append([])
    return {"ops": ops, "args": args}
