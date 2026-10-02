def gen(rng, size):
    cap = rng.choice([1, 2, 5, rng.randint(1, 50)])
    ops, args = ["ArrayStack"], [[cap]]
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.45:
            ops.append("push"); args.append([rng.randint(-10**9, 10**9)])
        else:
            ops.append(rng.choice(["pop", "pop", "peek", "is_empty", "is_full", "size"])); args.append([])
    return {"ops": ops, "args": args}
