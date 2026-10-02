def gen(rng, size):
    ops, args = ["QueueStack"], [[]]
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.5:
            ops.append("push")
            args.append([rng.randint(-10**9, 10**9)])
        else:
            ops.append(rng.choice(["pop", "pop", "top", "empty"]))
            args.append([])
    return {"ops": ops, "args": args}
