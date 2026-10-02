def gen(rng, size):
    ops, args = ["MaxStack"], [[]]
    hi = rng.choice([3, 20, 10**5])
    n = 0
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.45 or (n == 0 and r < 0.9):
            ops.append("push")
            args.append([rng.randint(-hi, hi)])
            n += 1
        else:
            op = rng.choice(["pop", "top", "peek_max", "pop_max", "pop_max"])
            ops.append(op)
            args.append([])
            if op in ("pop", "pop_max") and n:
                n -= 1
    return {"ops": ops, "args": args}
