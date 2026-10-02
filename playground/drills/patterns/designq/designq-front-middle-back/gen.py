METHODS = ["push_front", "push_middle", "push_back", "pop_front", "pop_middle", "pop_back"]


def gen(rng, size):
    ops, args = ["FrontMiddleBackQueue"], [[]]
    for _ in range(max(0, size - 1)):
        if rng.random() < 0.55:
            op = rng.choice(METHODS[:3])
            ops.append(op)
            args.append([rng.randint(1, 10**9)])
        else:
            ops.append(rng.choice(METHODS[3:]))
            args.append([])
    return {"ops": ops, "args": args}
