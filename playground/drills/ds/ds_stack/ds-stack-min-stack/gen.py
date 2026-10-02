def gen(rng, size):
    ops, args = ["MinStack"], [[]]
    hi = rng.choice([5, 10**9])
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.45:
            ops.append("push"); args.append([rng.randint(-hi, hi)])
        else:
            ops.append(rng.choice(["pop", "pop", "top", "get_min", "get_min", "size"])); args.append([])
    return {"ops": ops, "args": args}
